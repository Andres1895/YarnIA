# WhatsApp Inventory Bot - Setup Guide

This bot automatically processes photos of fabric and yarn sent via WhatsApp, identifies them, extracts quantities, and stores the information in Notion.

## Features
- 📸 Receives photos via WhatsApp
- 🤖 AI-powered image analysis (fabric vs yarn identification)
- 📏 Automatic quantity extraction (meters for fabric, balls/skeins for yarn)
- 📊 Direct integration with Notion database
- 🎨 Extracts color, brand, and material information

## Prerequisites
1. Python 3.8 or higher
2. A Twilio account (for WhatsApp)
3. An Anthropic API account (for Claude AI)
4. A Notion account with API access

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up Twilio WhatsApp

1. Sign up at https://www.twilio.com/
2. Go to the Twilio Console
3. Navigate to "Messaging" → "Try it out" → "Send a WhatsApp message"
4. Follow the instructions to activate the Twilio Sandbox for WhatsApp
5. Note down your Account SID and Auth Token

**Important:** For production use, you'll need to apply for WhatsApp Business API access through Twilio.

## Step 3: Get Anthropic API Key

1. Sign up at https://console.anthropic.com/
2. Go to "API Keys" section
3. Create a new API key
4. Copy the key (you won't be able to see it again)

## Step 4: Set Up Notion Database

1. Go to https://www.notion.so/
2. Create a new page and add a database (table view works best)
3. Add the following properties to your database:

   - **Name** (Title) - Auto-generated name
   - **Type** (Select) - Options: "Fabric", "Yarn"
   - **Quantity** (Number) - The quantity value
   - **Unit** (Select) - Options: "meters", "balls"
   - **Color** (Text) - Color description
   - **Brand** (Text) - Brand name
   - **Material** (Text) - Material type
   - **Date Added** (Date) - When item was added
   - **Notes** (Text) - Additional notes

4. Create a Notion Integration:
   - Go to https://www.notion.so/my-integrations
   - Click "+ New integration"
   - Give it a name (e.g., "WhatsApp Inventory Bot")
   - Copy the "Internal Integration Token"

5. Connect the integration to your database:
   - Open your database in Notion
   - Click the "..." menu in the top right
   - Select "Add connections"
   - Find and select your integration

6. Get your Database ID:
   - Open your database as a full page
   - Copy the URL - it looks like:
     `https://www.notion.so/username/DATABASE_ID?v=...`
   - The DATABASE_ID is the 32-character string between the last slash and the question mark

## Step 5: Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` and fill in your credentials:
```
TWILIO_ACCOUNT_SID=your_actual_sid
TWILIO_AUTH_TOKEN=your_actual_token
ANTHROPIC_API_KEY=your_actual_api_key
NOTION_API_KEY=your_actual_notion_token
NOTION_DATABASE_ID=your_actual_database_id
```

## Step 6: Deploy the Bot

### Option A: Local Testing with ngrok

1. Install ngrok: https://ngrok.com/download
2. Start your Flask app:
```bash
python whatsapp_inventory_bot.py
```

3. In a new terminal, start ngrok:
```bash
ngrok http 5000
```

4. Copy the HTTPS URL that ngrok provides (e.g., https://abc123.ngrok.io)

5. Configure Twilio webhook:
   - Go to Twilio Console → WhatsApp Sandbox Settings
   - Set "When a message comes in" to: `https://your-ngrok-url.ngrok.io/webhook`
   - Save

### Option B: Deploy to Production

**Heroku Deployment:**

1. Create a `Procfile`:
```
web: gunicorn whatsapp_inventory_bot:app
```

2. Initialize git and deploy:
```bash
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
heroku config:set TWILIO_ACCOUNT_SID=your_sid
heroku config:set TWILIO_AUTH_TOKEN=your_token
heroku config:set ANTHROPIC_API_KEY=your_key
heroku config:set NOTION_API_KEY=your_notion_token
heroku config:set NOTION_DATABASE_ID=your_database_id
git push heroku main
```

3. Update Twilio webhook URL to your Heroku app URL

**Other hosting options:**
- Railway: https://railway.app/
- Render: https://render.com/
- DigitalOcean App Platform
- AWS Lambda with API Gateway

## Step 7: Use Your Bot!

1. Join the Twilio WhatsApp Sandbox:
   - Send the join code to your Twilio WhatsApp number (found in Twilio Console)
   - Example: "join <your-sandbox-code>"

2. Send a photo of fabric or yarn to the WhatsApp number

3. The bot will:
   - Analyze the image
   - Identify if it's fabric or yarn
   - Extract quantity information
   - Add it to your Notion database
   - Send you a confirmation message

## Usage Examples

**Fabric:**
- Take a photo of a fabric roll with visible measurements
- Send it to the bot
- Bot identifies: "Fabric, 5 meters, Blue cotton"

**Yarn:**
- Take a photo of yarn balls/skeins
- Send it to the bot
- Bot identifies: "Yarn, 3 balls, Red wool"

## Troubleshooting

### Bot not responding
- Check that your Flask app is running
- Verify ngrok is forwarding to port 5000
- Check Twilio webhook URL is correct
- Look at console logs for errors

### Image analysis fails
- Ensure the photo is clear and well-lit
- Make sure quantity labels are visible
- Try taking the photo from a different angle
- Check Anthropic API key is valid

### Notion integration fails
- Verify your Notion integration token is correct
- Ensure the integration is connected to your database
- Check that all required properties exist in your database
- Verify database ID is correct

### Twilio issues
- Make sure you've joined the WhatsApp Sandbox
- Check Account SID and Auth Token are correct
- Verify webhook URL is accessible from the internet

## Cost Estimates

- **Twilio:** Sandbox is free for testing. Production WhatsApp costs vary by usage
- **Anthropic:** Claude API costs ~$3 per 1000 image analyses (as of 2024)
- **Notion:** Free for personal use
- **Hosting:** Free tiers available on most platforms for low-volume usage

## Security Notes

- Never commit your `.env` file to git (it's in `.gitignore`)
- Keep your API keys secure
- Use environment variables for all credentials
- Consider implementing user authentication for production use
- Rate limit requests to prevent abuse

## Future Enhancements

- Add barcode scanning for automatic product lookup
- Support for bulk photo uploads
- Inventory deduction when items are used
- Monthly inventory reports
- Multi-language support
- Custom categories and tags
- Photo storage in Notion or cloud storage

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review console logs for error messages
3. Verify all API keys and configurations
4. Test each component individually (Twilio, Claude, Notion)

## License

This project is open source and available for personal and commercial use.
