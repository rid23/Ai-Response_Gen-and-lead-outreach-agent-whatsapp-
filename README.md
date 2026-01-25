# 🤖 AI Business Outreach Agent

<div align="center">

![AI Agent Logo](https://img.shields.io/badge/AI-Outreach-Agent-4285F4?style=for-the-badge&logo=artificial-intelligence&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.2.0+-FF6B35?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZmlsbC1ydWxlPSJldmVub2RkIiBjbGlwLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMlM2LjQ4IDIyIDEyIDIyUzIyIDE3LjUyIDIyIDEyUzE3LjUyIDIgMTIgMlptMCAzYzMuODYgMCA3IDMuMTQgNyA3cy0zLjE0IDctNyA3LTctMy4xNC03LTcgMy4xNC03IDctN3ptMCAzYzIuMjEgMCA0IDEuNzkgNCA0cy0xLjc5IDQtNCA0LTQtMS43OS00LTQgMS43OS00IDQtNHoiIGZpbGw9IndoaXRlIi8+Cjwvc3ZnPgo=)
![Playwright](https://img.shields.io/badge/Playwright-1.57.0+-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)

*Intelligent B2B outreach automation powered by AI*

</div>

---

## 📋 Overview

The AI Business Outreach Agent is an intelligent automation tool that analyzes business websites and generates personalized outreach messages sent via WhatsApp. Using advanced AI models and web scraping technologies, this agent helps businesses streamline their lead generation and outreach efforts.

## 🚀 What It Does

1. **Website Analysis**: Scrapes and analyzes business websites to extract key information
2. **Business Intelligence**: Identifies business details, services, contact information, and industry specifics
3. **Personalized Messaging**: Generates tailored outreach messages based on business context and industry
4. **WhatsApp Integration**: Automatically sends messages through WhatsApp Web using Playwright
5. **Multi-Industry Support**: Adapts messaging tone and content for different business sectors

## 🛠️ Technology Stack

- **AI Framework**: LangChain with Google Gemini 3 Pro & 2.5 Flash models
- **Web Automation**: Playwright for browser automation and WhatsApp interaction
- **Data Processing**: Pandas for structured data handling
- **Environment**: Python 3.14+ with UV package manager

## 📦 Installation & Setup

### Prerequisites
- Python 3.14+
- UV package manager
- Google Generative AI API key
- WhatsApp Web account

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/rid23/Ai-Response_Gen-and-lead-outreach-agent-whatsapp-.git
   cd Ai-Response_Gen-and-lead-outreach-agent-whatsapp-
   ```

2. **Install dependencies using UV**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

4. **Install Playwright browsers**
   ```bash
   uv run playwright install
   ```

## 🎯 Usage

### Basic Usage

Run the agent with a target website URL:

```bash
uv run python main.py https://example-business.com
```

### How It Works

1. **Input**: Provide a website URL as a command-line argument
2. **Analysis**: The agent scrapes the website content and analyzes:
   - Business name and industry
   - Services offered
   - Contact information (email, phone)
   - WhatsApp availability
   - Business gaps and opportunities
3. **Message Generation**: Creates personalized outreach messages with:
   - Industry-specific tone and language
   - Business-relevant content
   - Professional and engaging copy
4. **WhatsApp Delivery**: Automatically sends the message if contact details are available

### Example Workflow

```bash
$ uv run python main.py https://plumbersupply.com

🔍 STEP 1: Analyzing website...
{
    "business_name": "Plumber Supply Co.",
    "business_industry": "plumbing",
    "website_url": "https://plumbersupply.com",
    "services": ["residential plumbing", "commercial plumbing", "emergency services"],
    "target_customers": "homeowners and property managers",
    "email": "info@plumbersupply.com",
    "phone": "5551234567",
    "has_whatsapp": true,
    "confidence_score": 0.85
}

Generating personalized message...
Hi there, I noticed your plumbing business offers emergency services. Many potential customers who call after hours get frustrated when they can't reach you immediately. Our automation system ensures every call gets an instant response, helping you capture more emergency jobs. Interested in learning how this could increase your after-hours bookings by 40%?

============================================================
sending the outreach message to 5551234567
============================================================
Message sent to 5551234567
```

## 🏢 Industry Support

The agent includes specialized messaging templates for:

- **Digital Marketing**: Focus on lead generation and conversion optimization
- **Healthcare**: Professional, compliance-aware communication
- **Real Estate**: Direct, results-oriented messaging
- **Education**: Supportive, structured approach
- **General Business**: Professional and adaptable messaging

## 📁 Project Structure

```
langchain_basics/
├── main.py              # Main agent orchestration and tool definitions
├── open_site.py         # Website scraping utilities
├── tools.py             # LangChain tool wrappers
├── whatsapp/
│   ├── __init__.py
│   └── send_message.py  # WhatsApp automation logic
├── pyproject.toml       # UV package configuration
├── requirements.txt     # Legacy requirements file
└── README.md           # This documentation
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google Generative AI API key | ✅ |

### Agent Behavior

The agent follows these rules:
- Always analyzes websites first before taking action
- Uses only extracted data, never invents information
- Requires valid phone numbers before sending messages
- Adapts messaging tone based on industry detection

## 🔧 Key Features

### Intelligent Web Scraping
- Extracts business intelligence from website content
- Identifies contact information and communication channels
- Analyzes industry-specific needs and opportunities

### Personalized Message Generation
- Industry-aware messaging templates
- Context-aware content based on business analysis
- Professional and engaging copy within 120-150 words

### WhatsApp Automation
- Persistent browser context for session management
- Human-like typing simulation for natural interaction
- QR code handling for WhatsApp Web authentication

## 🚨 Important Notes

**⚠️ THIS IS A BETA/PILOT PROJECT AND IS YET TO BE FIXED TO WORK PROPERLY UNDER ALL CONDITIONS.**

### Current Limitations
- May fail on websites with complex JavaScript or anti-bot measures
- WhatsApp Web QR code authentication requires manual intervention
- Phone number format detection may not work for all international formats
- Message delivery depends on WhatsApp Web availability and policies

### Best Practices
- Test with known working websites first
- Ensure WhatsApp Web is accessible in your region
- Monitor usage to avoid triggering anti-spam measures
- Validate extracted data before large-scale deployment

## 🤝 Contributing

This is an experimental project designed for learning and demonstration purposes. Contributions and feedback are welcome to improve reliability and expand functionality.



---

<div align="center">

**⚡ Built with cutting-edge AI automation technology**

*For demonstration and educational purposes only*

</div>