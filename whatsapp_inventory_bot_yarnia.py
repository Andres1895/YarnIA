"""
WhatsApp Inventory Bot
Processes fabric and yarn images, extracts quantity info, and stores in Notion
"""

from flask import Flask, request
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
import anthropic
import requests
import os
import base64
from datetime import datetime

app = Flask(__name__)

# Configuration - Set these as environment variables
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY')
NOTION_API_KEY = os.environ.get('NOTION_API_KEY')
NOTION_DATABASE_ID = os.environ.get('NOTION_DATABASE_ID')

# Initialize clients
twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
anthropic_client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def download_image(media_url, auth):
    """Download image from Twilio"""
    response = requests.get(
        media_url,
        auth=auth
    )
    return response.content


def analyze_image_with_claude(image_data, media_type):
    """Use Claude to analyze the image and extract inventory information"""
    
    # Convert image to base64
    image_base64 = base64.b64encode(image_data).decode('utf-8')
    
    # Create the prompt for Claude
    prompt = """Analyze this image and determine:

1. Item Type: Is this FABRIC or YARN/STAMEN (also called yarn balls, skeins, or yarn)?
2. Quantity: 
   - For FABRIC: Extract the quantity in METERS (look for labels, measurements, or estimate)
   - For YARN/STAMEN: Count the number of BALLS or SKEINS
3. Additional Details: Color, brand, material type if visible

Please respond in the following JSON format:
{
    "item_type": "fabric" or "yarn",
    "quantity": <number>,
    "unit": "meters" or "balls",
    "color": "<color description>",
    "brand": "<brand if visible>",
    "material": "<material type if visible>",
    "notes": "<any additional observations>"
}

If you cannot determine something, use null for that field."""

    try:
        message = anthropic_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type,
                                "data": image_base64
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ]
        )
        
        # Extract the response text
        response_text = message.content[0].text
        
        # Parse JSON from response (handle markdown code blocks if present)
        import json
        import re
        
        response_text = response_text.strip()
        
        # Try to find JSON in the response
        # Remove markdown code blocks if present
        if '```json' in response_text:
            # Extract content between ```json and ```
            match = re.search(r'```json\s*(.*?)\s*```', response_text, re.DOTALL)
            if match:
                response_text = match.group(1)
        elif '```' in response_text:
            # Remove generic code blocks
            response_text = re.sub(r'```.*?\n', '', response_text)
            response_text = re.sub(r'\n```', '', response_text)
        
        # Try to find JSON object in the text
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            response_text = json_match.group(0)
        
        response_text = response_text.strip()
        
        try:
            analysis = json.loads(response_text)
            return analysis
        except json.JSONDecodeError as e:
            print(f"JSON parsing error: {e}")
            print(f"Response text: {response_text[:500]}")  # Print first 500 chars for debugging
            # Return a default structure if parsing fails
            return {
                "item_type": "unknown",
                "quantity": 0,
                "unit": "unknown",
                "color": "Unable to determine",
                "brand": None,
                "material": None,
                "notes": f"Error parsing AI response: {str(e)}"
            }
        
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return None


def parse_text_entry(text):
    """Parse text-based inventory entry from user message"""
    import re
    
    # Initialize default values
    entry = {
        "item_type": None,
        "quantity": None,
        "unit": None,
        "color": None,
        "brand": None,
        "material": None,
        "notes": None
    }
    
    text_lower = text.lower()
    
    # Parse Type
    type_match = re.search(r'type:\s*(.+?)(?:\n|$)', text, re.IGNORECASE)
    if type_match:
        item_type = type_match.group(1).strip().lower()
        if 'fabric' in item_type:
            entry["item_type"] = "fabric"
        elif 'yarn' in item_type or 'estambre' in item_type:
            entry["item_type"] = "yarn"
    
    # Parse Quantity - look for patterns like "5 meters", "3 balls", "2.5 meters"
    quantity_match = re.search(r'quantity:\s*(\d+\.?\d*)\s*(meters?|balls?|skeins?|mts?)', text, re.IGNORECASE)
    if quantity_match:
        entry["quantity"] = float(quantity_match.group(1))
        unit = quantity_match.group(2).lower()
        if 'meter' in unit or 'mt' in unit:
            entry["unit"] = "meters"
        elif 'ball' in unit or 'skein' in unit:
            entry["unit"] = "balls"
    
    # Parse Color
    color_match = re.search(r'color:\s*(.+?)(?:\n|$)', text, re.IGNORECASE)
    if color_match:
        entry["color"] = color_match.group(1).strip()
    
    # Parse Brand
    brand_match = re.search(r'brand:\s*(.+?)(?:\n|$)', text, re.IGNORECASE)
    if brand_match:
        entry["brand"] = brand_match.group(1).strip()
    
    # Parse Material
    material_match = re.search(r'material:\s*(.+?)(?:\n|$)', text, re.IGNORECASE)
    if material_match:
        entry["material"] = material_match.group(1).strip()
    
    # Parse Notes
    notes_match = re.search(r'notes?:\s*(.+?)$', text, re.IGNORECASE | re.DOTALL)
    if notes_match:
        entry["notes"] = notes_match.group(1).strip()
    
    # Check if we have minimum required fields
    if entry["item_type"] and entry["quantity"] and entry["color"]:
        return entry
    else:
        return None


def add_to_notion(analysis_data, image_url=None):
    """Add the analyzed data to Notion database"""
    
    url = "https://api.notion.com/v1/pages"
    
    headers = {
        "Authorization": f"Bearer {NOTION_API_KEY}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # Prepare the data for Notion - handle null values
    # Helper function to safely get string values
    def safe_str(value, default='N/A'):
        if value is None or value == 'null':
            return default
        return str(value)
    
    properties = {
        "Name": {
            "title": [
                {
                    "text": {
                        "content": f"{safe_str(analysis_data.get('item_type', 'Unknown')).title()} - {safe_str(analysis_data.get('color', 'Unknown color'))}"
                    }
                }
            ]
        },
        "Type": {
            "select": {
                "name": safe_str(analysis_data.get('item_type', 'unknown')).title()
            }
        },
        "Quantity": {
            "number": float(analysis_data.get('quantity', 0)) if analysis_data.get('quantity') else 0
        },
        "Unit": {
            "select": {
                "name": safe_str(analysis_data.get('unit', 'unknown'))
            }
        },
        "Color": {
            "rich_text": [
                {
                    "text": {
                        "content": safe_str(analysis_data.get('color'))
                    }
                }
            ]
        },
        "Brand": {
            "rich_text": [
                {
                    "text": {
                        "content": safe_str(analysis_data.get('brand'))
                    }
                }
            ]
        },
        "Material": {
            "rich_text": [
                {
                    "text": {
                        "content": safe_str(analysis_data.get('material'))
                    }
                }
            ]
        },
        "Date Added": {
            "date": {
                "start": datetime.now().isoformat()
            }
        },
        "Notes": {
            "rich_text": [
                {
                    "text": {
                        "content": safe_str(analysis_data.get('notes'))
                    }
                }
            ]
        }
    }
    
    # Add Image URL property if image was provided
    if image_url:
        properties["Image"] = {
            "url": image_url
        }
    
    data = {
        "parent": {"database_id": NOTION_DATABASE_ID},
        "properties": properties
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"Error adding to Notion: {e}")
        print(f"Response: {response.text if 'response' in locals() else 'No response'}")
        return False


@app.route("/webhook", methods=['POST'])
def webhook():
    """Handle incoming WhatsApp messages"""
    
    # Get the message details
    num_media = int(request.values.get('NumMedia', 0))
    from_number = request.values.get('From', '')
    message_body = request.values.get('Body', '').strip()
    
    # Create response object
    resp = MessagingResponse()
    msg = resp.message()
    
    if num_media > 0:
        # Process images
        for i in range(num_media):
            media_url = request.values.get(f'MediaUrl{i}')
            media_type = request.values.get(f'MediaContentType{i}')
            
            # Only process images
            if media_type and media_type.startswith('image/'):
                try:
                    # Download the image
                    auth = (TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
                    image_data = download_image(media_url, auth)
                    
                    # Analyze with Claude
                    analysis = analyze_image_with_claude(image_data, media_type)
                    
                    if analysis:
                        # Add to Notion with image URL
                        success = add_to_notion(analysis, image_url=media_url)
                        
                        if success:
                            # Send confirmation
                            item_type = analysis.get('item_type', 'Unknown').title()
                            quantity = analysis.get('quantity', 0)
                            unit = analysis.get('unit', 'units')
                            color = analysis.get('color', 'Unknown color')
                            
                            confirmation = f"""✨ Got it! Added to your stash!

📦 What: {item_type}
📏 How much: {quantity} {unit}
🎨 Color: {color}
"""
                            if analysis.get('brand') and analysis.get('brand') != 'N/A':
                                confirmation += f"🏷️ Brand: {analysis.get('brand')}\n"
                            if analysis.get('material') and analysis.get('material') != 'N/A':
                                confirmation += f"🧵 Material: {analysis.get('material')}\n"
                            
                            msg.body(confirmation)
                        else:
                            msg.body("😅 Oops! Had trouble saving that. Mind trying again?")
                    else:
                        msg.body("🤔 Hmm, couldn't quite make that out. Can you snap a clearer pic?")
                        
                except Exception as e:
                    print(f"Error processing image: {e}")
                    msg.body(f"😬 Whoops! Something went wrong: {str(e)}")
            else:
                msg.body("📸 Hey! Send me an image so I can help you out.")
    
    elif message_body:
        # Check if this is a text-based entry
        if any(keyword in message_body.lower() for keyword in ['type:', 'quantity:', 'color:']):
            try:
                # Parse the text entry
                entry = parse_text_entry(message_body)
                
                if entry:
                    # Add to Notion
                    success = add_to_notion(entry)
                    
                    if success:
                        # Send confirmation
                        item_type = entry.get('item_type', 'Unknown').title()
                        quantity = entry.get('quantity', 0)
                        unit = entry.get('unit', 'units')
                        color = entry.get('color', 'Unknown color')
                        
                        confirmation = f"""✨ Got it! Added to your stash!

📦 What: {item_type}
📏 How much: {quantity} {unit}
🎨 Color: {color}
"""
                        if entry.get('brand') and entry.get('brand') != 'N/A':
                            confirmation += f"🏷️ Brand: {entry.get('brand')}\n"
                        if entry.get('material') and entry.get('material') != 'N/A':
                            confirmation += f"🧵 Material: {entry.get('material')}\n"
                        
                        msg.body(confirmation)
                    else:
                        msg.body("😅 Oops! Had trouble saving that. Mind trying again?")
                else:
                    msg.body("""❌ Missing required info! Please include:
• Type: Fabric or Yarn
• Quantity: [number] meters or balls  
• Color: [color]

Example:
Type: Fabric
Quantity: 5 meters
Color: Blue
Brand: Cotton Co.""")
                    
            except Exception as e:
                print(f"Error processing text entry: {e}")
                msg.body(f"😬 Whoops! Something went wrong: {str(e)}")
        else:
            # Regular message - show welcome
            msg.body("""👋 Hey there! I'm YarnIA, your crafty inventory buddy! 🧶✨

Two ways to add items:

📸 **Send a photo** - I'll analyze it automatically!

✍️ **Send text** in this format:
Type: Fabric or Yarn
Quantity: [number] meters or balls
Color: [color]
Brand: [brand name]
Material: [optional]
Notes: [optional]

Example:
Type: Fabric
Quantity: 5 meters
Color: Blue
Brand: Cotton Co.
Material: Cotton blend
Notes: For summer dress""")
    
    else:
        msg.body("""👋 Hey there! I'm YarnIA, your crafty inventory buddy! 🧶✨

Two ways to add items:

📸 **Send a photo** - I'll analyze it automatically!

✍️ **Send text** in this format:
Type: Fabric or Yarn
Quantity: [number] meters or balls
Color: [color]
Brand: [brand name]
Material: [optional]
Notes: [optional]

Example:
Type: Fabric
Quantity: 5 meters
Color: Blue
Brand: Cotton Co.
Material: Cotton blend
Notes: For summer dress""")
    
    return str(resp)


@app.route("/", methods=['GET'])
def home():
    """Health check endpoint"""
    return "WhatsApp Inventory Bot is running! 🤖"


if __name__ == "__main__":
    # Run the Flask app
    app.run(host='0.0.0.0', port=5001, debug=True)