# YarnIA Customization Guide 🎨

This guide shows you how to customize YarnIA's personality, messages, and behavior to match your style!

## 🤖 Bot Name & Personality

YarnIA is configured with a casual, friendly personality. The bot:
- Uses casual language ("Hey there!", "Let me check that out for ya")
- Includes emoji for warmth and visual appeal
- Has a crafty, enthusiastic vibe
- Refers to inventory as "stash" (crafter slang)

## 📝 Customizing Messages

All bot messages are in `whatsapp_inventory_bot.py`. Here's where to find each type:

### Welcome Message (Line ~160)
Current message:
```python
"👋 Hey there! I'm YarnIA, your crafty inventory buddy! 🧶✨\n\n
Just snap a pic of your fabric or yarn and send it my way. 
I'll figure out what it is and add it to your stash!"
```

**Customization ideas:**
- More formal: "Hello! I'm YarnIA, your inventory assistant..."
- More playful: "Heyyy! YarnIA here! Ready to catalog some goodies? 🎉"
- Minimalist: "Hi! Send photos and I'll track your inventory."

### Processing Message (Line ~130)
Current: `"🔍 Let me check that out for ya..."`

**Alternatives:**
- `"🔍 Analyzing your photo..."`
- `"👀 Ooh, what do we have here?"`
- `"🤖 Processing..."`
- `"✨ On it! Give me a sec..."`

### Success Message (Line ~135-147)
Current structure:
```python
f"""✨ Got it! Added to your stash!

📦 What: {item_type}
📏 How much: {quantity} {unit}
🎨 Color: {color}
"""
```

**Customization options:**

**Professional:**
```python
f"""✅ Successfully added to inventory

Type: {item_type}
Quantity: {quantity} {unit}
Color: {color}
"""
```

**Super Casual:**
```python
f"""🎉 Yay! Just added this beauty!

Got: {quantity} {unit} of {color} {item_type}
"""
```

**Minimal:**
```python
f"""✓ Added: {quantity} {unit} {color} {item_type}"""
```

### Error Messages (Line ~149-156)

Current messages:
- Save error: `"😅 Oops! Had trouble saving that. Mind trying again?"`
- Analysis error: `"🤔 Hmm, couldn't quite make that out. Can you snap a clearer pic?"`
- Wrong file type: `"📸 Hey! Send me an image so I can help you out."`

**Professional alternatives:**
- `"Error: Unable to save. Please retry."`
- `"Image analysis failed. Please send a clearer photo."`
- `"Please send an image file."`

**More casual alternatives:**
- `"Uh oh! Something broke 😅 Try again?"`
- `"That pic's a bit blurry! Got a clearer one?"`
- `"I need a photo! Send me a pic 📸"`

## 🎭 Personality Presets

### Preset 1: Professional Assistant
```python
# Welcome
"Hello, I'm YarnIA. Send photos of fabric or yarn for automatic inventory tracking."

# Processing
"Processing image..."

# Success
"✓ Added to inventory: {quantity} {unit} {item_type}"

# Error
"Unable to process. Please try again."
```

### Preset 2: Enthusiastic Crafter (Current)
```python
# Welcome
"👋 Hey there! I'm YarnIA, your crafty inventory buddy! 🧶✨"

# Processing
"🔍 Let me check that out for ya..."

# Success
"✨ Got it! Added to your stash!"

# Error
"😅 Oops! Had trouble saving that. Mind trying again?"
```

### Preset 3: Minimalist
```python
# Welcome
"YarnIA. Send photos to track inventory."

# Processing
"..."

# Success
"✓ {quantity} {unit} added"

# Error
"Error. Retry."
```

### Preset 4: Fun & Quirky
```python
# Welcome
"🎉 Heyyy! YarnIA here! Let's organize that beautiful stash of yours! 🧶💕"

# Processing
"👀 Ooh what's this treasure?!"

# Success
"🎊 YESSSS! Just logged this beauty into your collection!"

# Error
"😭 Nooo! That didn't work. Can we try that again?"
```

## 🌍 Language Customization

### Spanish Example
```python
# Welcome
"👋 ¡Hola! Soy YarnIA, tu asistente de inventario crafty!"

# Processing
"🔍 Déjame ver eso..."

# Success
"✨ ¡Listo! Agregado a tu inventario!"

# Error
"😅 ¡Ups! Hubo un problema. ¿Intentamos de nuevo?"
```

### French Example
```python
# Welcome
"👋 Salut! Je suis YarnIA, ton assistant d'inventaire créatif!"

# Processing
"🔍 Laisse-moi regarder ça..."

# Success
"✨ C'est fait! Ajouté à ton inventaire!"

# Error
"😅 Oups! Problème de sauvegarde. On réessaie?"
```

## 🎨 Emoji Customization

Current emoji usage:
- 👋 Welcome/greeting
- 🧶 Yarn/crafts theme
- ✨ Success/magic
- 🔍 Processing/analyzing
- 📦 Package/item
- 📏 Measurement
- 🎨 Color
- 🏷️ Brand
- 🧵 Material
- 😅 Friendly error
- 🤔 Confusion
- 📸 Photo request

**To reduce emojis:** Delete them from message strings
**To add more:** Pick from [Emojipedia](https://emojipedia.org/)
**To remove all:** Replace with text equivalents

## 🔧 Technical Customization

### Change Bot Name in Code

The bot name appears in:
1. Comments/documentation (cosmetic only)
2. Welcome message (affects user experience)
3. Health check endpoint (optional)

To change from "YarnIA" to another name, search and replace `"YarnIA"` with your preferred name.

### Custom Vocabulary

Replace craft-specific terms:
- "stash" → "inventory" / "collection" / "supplies"
- "snap a pic" → "take a photo" / "send an image"
- "crafty" → "inventory" / "storage" / "organizational"

### Response Format

You can change the structure of success messages:

**Compact:**
```python
confirmation = f"✓ {quantity}{unit} {color} {item_type}"
```

**Detailed:**
```python
confirmation = f"""
Item successfully catalogued!
━━━━━━━━━━━━━━━━━━━━
Type: {item_type}
Quantity: {quantity}
Unit: {unit}
Color: {color}
Brand: {brand}
Material: {material}
Date: {datetime.now().strftime('%Y-%m-%d')}
━━━━━━━━━━━━━━━━━━━━
"""
```

## 🎯 Quick Customization Steps

1. **Open** `whatsapp_inventory_bot.py`
2. **Find** the message you want to change (use Ctrl+F)
3. **Edit** the text between the quotes
4. **Save** the file
5. **Restart** the bot

## 💡 Tips

- Keep messages short for better WhatsApp readability
- Test emoji rendering on different phones
- Consider your audience (formal vs casual)
- Use consistent tone throughout all messages
- Add personality but maintain clarity
- Consider accessibility (emojis aren't screen-reader friendly)

## 📱 Twilio Profile Name

Note: The name that appears at the top of WhatsApp conversations comes from your Twilio settings, not the bot code.

**To change the display name:**
1. Go to Twilio Console
2. Navigate to Messaging → Senders → WhatsApp senders
3. Update the sender name (this requires WhatsApp Business API approval)
4. For sandbox testing, the name will be "Twilio Sandbox"

**For production:** You can set a custom business name when you apply for WhatsApp Business API approval.

## 🚀 Advanced: Dynamic Responses

You can make YarnIA respond differently based on context:

```python
# Example: Different greetings based on time
from datetime import datetime

hour = datetime.now().hour
if hour < 12:
    greeting = "Good morning! ☀️"
elif hour < 18:
    greeting = "Good afternoon! 👋"
else:
    greeting = "Good evening! 🌙"

msg.body(f"{greeting} I'm YarnIA! Send me your fabric or yarn pics!")
```

```python
# Example: Random fun messages
import random

success_messages = [
    "✨ Boom! Added to your stash!",
    "🎉 Nice! That's in the system!",
    "✅ Got it! Inventory updated!",
    "🎊 Perfect! All logged!"
]

msg.body(random.choice(success_messages))
```

## 🎭 Ready-to-Use Personality Templates

Copy these directly into your bot file!

### Template: "Chill Friend"
```python
# Replace lines ~160, 130, 135-147, 149-156
msg.body("Hey! It's YarnIA 👋 Send me pics of your yarn/fabric and I'll keep track of everything for ya!")
msg.body("Cool, lemme look at this real quick...")
msg.body(f"Nice! Added {quantity} {unit} of {color} {item_type} ✓")
msg.body("Hmm, couldn't read that one. Different angle maybe?")
```

### Template: "Excited Helper"
```python
msg.body("OMG HI!!! 🎉 I'm YarnIA and I'm SO excited to help organize your craft supplies! Send me ALL the photos! 📸✨")
msg.body("Ooooh examining this treasure! 👀✨")
msg.body(f"YESSS!! Added {quantity} {unit} of gorgeous {color} {item_type}! 🎊")
msg.body("Oh no! 😢 That photo didn't work. Can you try again? Pretty please? 🙏")
```

### Template: "Butler Bot"
```python
msg.body("Good day. YarnIA at your service. I shall catalog your fabric and yarn inventory. Please provide photographic documentation.")
msg.body("Examining item...")
msg.body(f"Item logged: {quantity} {unit}, {color} {item_type}. Will that be all?")
msg.body("I apologize, but I was unable to process that image. Might we attempt this again?")
```

Enjoy customizing YarnIA! 🎨✨
