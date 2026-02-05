# WhatsApp Inventory Bot for Fabric & Yarn

An intelligent WhatsApp bot that automatically processes photos of fabric and yarn, identifies them using AI, extracts quantities, and stores everything in your Notion database.

## 🎯 What It Does

1. **Receives Photos** - You send photos via WhatsApp
2. **AI Analysis** - Claude AI identifies whether it's fabric or yarn
3. **Extracts Data** - Automatically reads quantity (meters for fabric, balls for yarn)
4. **Stores in Notion** - Creates organized entries with color, brand, and material info

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

You'll need:
- **Twilio** credentials (for WhatsApp)
- **Anthropic API** key (for AI image analysis)
- **Notion** integration token and database ID

### 3. Set Up Your Notion Database

Create a Notion database with these properties:
- Name (Title)
- Type (Select: "Fabric" or "Yarn")
- Quantity (Number)
- Unit (Select: "meters" or "balls")
- Color (Text)
- Brand (Text)
- Material (Text)
- Date Added (Date)
- Notes (Text)

### 4. Test Your Setup
```bash
python test_notion.py
```

### 5. Run the Bot
```bash
python whatsapp_inventory_bot.py
```

### 6. Expose with ngrok (for testing)
```bash
ngrok http 5000
```

Configure the ngrok URL in your Twilio WhatsApp sandbox settings.

## 📖 Full Documentation

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed step-by-step instructions including:
- How to get API keys
- Notion database setup
- Deployment options (Heroku, Railway, etc.)
- Troubleshooting tips

## 💡 Usage

1. Join your Twilio WhatsApp sandbox
2. Send a photo of fabric or yarn
3. Receive automatic confirmation with extracted details
4. Check your Notion database for the new entry!

## 🔧 How It Works

```
Photo → WhatsApp → Bot receives → Claude analyzes → Notion stores
```

The bot uses Claude's vision capabilities to:
- Distinguish between fabric and yarn/stamen
- Count yarn balls or read fabric measurements
- Identify colors, brands, and materials
- Extract any visible text or labels

## 💰 Costs

- **Twilio**: Free sandbox for testing, paid for production
- **Anthropic**: ~$3 per 1000 images analyzed
- **Notion**: Free for personal use
- **Hosting**: Free tiers available on most platforms

## 🛠️ Tech Stack

- **Python 3.8+**
- **Flask** - Web framework
- **Twilio** - WhatsApp integration
- **Anthropic Claude** - AI image analysis
- **Notion API** - Database storage

## 📝 Example Output

When you send a fabric photo:
```
✅ Item added to inventory!

📦 Type: Fabric
📏 Quantity: 3.5 meters
🎨 Color: Navy blue
🏷️ Brand: Textile Co.
🧵 Material: Cotton blend
```

## 🔐 Security

- All credentials stored in environment variables
- `.env` file excluded from git
- HTTPS required for webhooks
- API keys never exposed in code

## 📄 License

Open source - use freely for personal or commercial projects.

## 🤝 Contributing

Issues and pull requests welcome!

## ⚠️ Note

This bot uses Twilio's WhatsApp Business API. For production use, you'll need to apply for WhatsApp Business API approval through Twilio.
