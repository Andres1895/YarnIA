"""
Test script to verify Notion integration
Run this to test if your Notion database is configured correctly
"""

import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

NOTION_API_KEY = os.environ.get('NOTION_API_KEY')
NOTION_DATABASE_ID = os.environ.get('NOTION_DATABASE_ID')


def test_notion_connection():
    """Test if we can connect to Notion"""
    print("🔍 Testing Notion connection...")
    
    if not NOTION_API_KEY:
        print("❌ NOTION_API_KEY not found in environment variables")
        return False
    
    if not NOTION_DATABASE_ID:
        print("❌ NOTION_DATABASE_ID not found in environment variables")
        return False
    
    # Test database access
    url = f"https://api.notion.com/v1/databases/{NOTION_DATABASE_ID}"
    headers = {
        "Authorization": f"Bearer {NOTION_API_KEY}",
        "Notion-Version": "2022-06-28"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        print("✅ Successfully connected to Notion!")
        print(f"📊 Database title: {response.json().get('title', [{}])[0].get('plain_text', 'Untitled')}")
        return True
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        print(f"Response: {response.text}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_add_sample_item():
    """Add a sample item to test the full workflow"""
    print("\n📝 Adding sample test item...")
    
    url = "https://api.notion.com/v1/pages"
    headers = {
        "Authorization": f"Bearer {NOTION_API_KEY}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    data = {
        "parent": {"database_id": NOTION_DATABASE_ID},
        "properties": {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": "TEST - Red Cotton Fabric"
                        }
                    }
                ]
            },
            "Type": {
                "select": {
                    "name": "Fabric"
                }
            },
            "Quantity": {
                "number": 5.5
            },
            "Unit": {
                "select": {
                    "name": "meters"
                }
            },
            "Color": {
                "rich_text": [
                    {
                        "text": {
                            "content": "Red"
                        }
                    }
                ]
            },
            "Brand": {
                "rich_text": [
                    {
                        "text": {
                            "content": "Test Brand"
                        }
                    }
                ]
            },
            "Material": {
                "rich_text": [
                    {
                        "text": {
                            "content": "Cotton"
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
                            "content": "This is a test entry from the setup script"
                        }
                    }
                ]
            }
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        
        print("✅ Successfully added test item to Notion!")
        print("🔗 You should see a new entry in your database with 'TEST - Red Cotton Fabric'")
        print("\n⚠️  You can delete this test entry from your Notion database")
        return True
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        print(f"Response: {response.text}")
        print("\n💡 Common issues:")
        print("   - Make sure your database has all required properties")
        print("   - Check that the integration is connected to your database")
        print("   - Verify property names match exactly (case-sensitive)")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("WhatsApp Inventory Bot - Notion Integration Test")
    print("=" * 60)
    
    # Test connection
    if test_notion_connection():
        # Try to add a sample item
        test_add_sample_item()
    else:
        print("\n❌ Please fix the connection issues before proceeding")
    
    print("\n" + "=" * 60)
    print("Test complete!")
    print("=" * 60)
