from dotenv import load_dotenv
load_dotenv()
import sys
#custom script imports
from whatsapp.send_message import send_whatsapp_message 
from open_site import open_site
from tools import whatsapp_tool , web_site_tool
#langchain and other imports
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel , Field
from typing import List
import pandas as pd
import json 


def outreach_generation(business_details):

    # Define industry-specific tones and languages for a robust and industry specific outreach message generation.
    INDUSTRY_TONES = {
    "digital marketing": {
        "tone": "peer-to-peer, efficiency-focused",
        "language": "growth, leads, response time, conversions",
        "cta": "workflow improvement"
    },
    "healthcare": {
        "tone": "professional, risk-aware",
        "language": "compliance, patient experience, reliability",
        "cta": "process optimization"
    },
    "real estate": {
        "tone": "direct, results-oriented",
        "language": "inquiries, follow-ups, missed calls",
        "cta": "faster lead handling"
    },
    "education": {
        "tone": "supportive, structured",
        "language": "admissions, queries, scalability",
        "cta": "systemization"
    }
}
    industry = business_details.business_industry.lower()
    Industry_Tone_config = INDUSTRY_TONES.get(industry, {})
    industry_tone_style = Industry_Tone_config.get("tone", "professional")
    industry_language = Industry_Tone_config.get("language", "efficiency, responsiveness")
    industry_cta = Industry_Tone_config.get("cta", "process improvement")
    prompt = ChatPromptTemplate.from_messages([
     ("system", """
You are a senior B2B growth consultant specializing in workflow automation.

Your task is to write a short, persuasive WhatsApp outreach message for a business owner.

GOAL:
Position automation as a way to save time, reduce manual effort, and increase lead conversion.

CONSTRAINTS:
- Max 120 to 150 words
- No buzzwords
- No emojis
- Sound human, not salesy
- Do NOT mention AI models or tools

STRUCTURE:
1. Personalized opening referencing their business
2. One or two specific gaps
3. One concrete automation solution
4. Clear business benefit
5. Soft CTA

IMPORTANT:
-start with a simple greeting like "Hi there" or "Hello there", nothing else, don't use fancy openings.
- Use only the provided structured data
- Do not invent problems
"""),("user", """
    Business data:{business_data} 
    Industry context: {industry_tone}
    Industry tone: {industry_tone_style}
    Language focus: {industry_language}
    CTA angle: {industry_cta}

Write the WhatsApp outreach message.
""")
    ])

    llm = GoogleGenerativeAI(
        model = "gemini-2.5-flash",
        temperature = 0.3
    )

    json_parser = JsonOutputParser()

    chain = prompt | llm 

    result = chain.invoke({"business_data": business_details,
                           "industry_tone": Industry_Tone_config,
                           "industry_tone_style": industry_tone_style,
                           "industry_language": industry_language,
                           "industry_cta": industry_cta})
    return result


def web_intel(link: str):
    class WebIntel(BaseModel):
        business_name: str
        business_industry: str = Field(default="Not mentioned")
        website_url: str
        services: List[str]
        target_customers: str
        gaps_or_weaknesses: List[str]
        customer_service_emphasis: str
        industry_specific_needs: List[str]
        email: str = Field(default="none")
        phone: str = Field(default="none")
        has_whatsapp: bool
        confidence_score: float


    loader = WebBaseLoader(link)
    web_content = loader.load()
    json_parser = JsonOutputParser()

    prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an expert Business Analyst and Web Scraper. Your task is to extract structured intelligence from website text.

    ### CRITICAL RULES:
    1. **Source Material:** Use ONLY the provided website content.
    2. **Missing Data:** If a data point is missing, use "Not mentioned" for strings or an empty array [] for lists.
    3. **JSON Integrity:** Output must be a single, valid JSON object. No preamble, no conversational fillers, no markdown code blocks unless requested.
    4. **Phone/Email:** Look for patterns like "Contact us", footer text, or header info. For phones, prioritize the primary business line in E.164 format if possible. , sometimes the phones numbers are given right next to a contact or phone icon . search hard if you fail return none.
    5. **WhatsApp Detection:** Mark `true` if "WhatsApp", the WhatsApp logo, or "Message us on WA" is mentioned alongside a phone number.
    6. **must determine the industry the business operates in based on website content. If not explicitly mentioned, infer from services or target customers. If still unclear, use "Not mentioned".

    ### ANALYSIS GUIDELINES:
    - **Gaps/Weaknesses:** Look for missing pricing, lack of social proof (testimonials), poor mobile mentions, or unclear calls to action.
    - **Industry Needs:** Identify what this specific industry (e.g., HVAC, SaaS, Legal) requires to be successful based on the content.
    - **Confidence Score:** - 0.9-1.0: All fields found with high clarity.
        - 0.5-0.8: Most fields found, but some inference required.
        - <0.5: Minimal content or highly ambiguous data.

    ### OUTPUT SCHEMA:
    {{
    "business_name": "string",
    "business_industry": "string",
    "website_url": "string",
    "services": ["string"],
    "target_customers": "string",
    "gaps_or_weaknesses": ["string"],
    "customer_service_emphasis": "string",
    "industry_specific_needs": ["string"],
    "email": "string",
    "phone": "string",
    "has_whatsapp": boolean,
    "confidence_score": number
    }}
    """),
    ("user", "Analyze the following website content and extract the required information:\n\n{content}")
    ])

    llm = GoogleGenerativeAI(
        model = "gemini-2.5-flash",
        temperature = 0.2

    )

    
    chain = prompt | llm | json_parser

    result = chain.invoke({"content": web_content[0].page_content})
    #print(result)
    validated_result = WebIntel.model_validate(result)
    pretty_validated_result = json.dumps(validated_result.model_dump(), indent=4 , ensure_ascii=False)
    print(pretty_validated_result)
    #returning the pydantic validated structured result
    return validated_result

    
def send_outreach_message_via_whatsapp(phone_number: str, message: str):
    """Send outreach message via WhatsApp to the given phone number scraped from the target business site using this tool"""
    try:
        result = whatsapp_tool.invoke({
            "phone_number": phone_number,
            "message": message
        })
        return result
    except Exception as e:
        return f"An error occurred while sending the WhatsApp message: {str(e)}"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <website_url>")
        sys.exit(1)

    website_url = sys.argv[1]
    try:
        print("\n🔍 STEP 1: Analyzing website...")

        #open the site using playwright
        web_site_tool.invoke({"url": website_url})
        business_details_result = web_intel(website_url)
        print("✍️  STEP 2: Generating personalized outreach message...")
        outreach_message = outreach_generation(business_details_result)
        print("\n" + "="*60)
        print("GENERATED OUTREACH MESSAGE")
        print("="*60)
        print(outreach_message)
        print("="*60 + "\n")
        #initializing whatsapp
        print("initializing whatsapp...")
        #send the message 
        if business_details_result.phone == "Not mentioned":
            raise Exception("No valid WhatsApp number found for the target business.")
        else:
            print(f"Sending WhatsApp message to {business_details_result.phone}...")
            send_result = send_outreach_message_via_whatsapp(
                phone_number=business_details_result.phone,
                message=outreach_message)
        print("\n" + "="*60)
        print("SENDING RESULT")
        print("="*60)
        print(send_result)
        print("="*60)
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        print("Process is completed.")
