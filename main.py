from dotenv import load_dotenv
load_dotenv()
import sys
#custom script imports
from whatsapp.send_message import send_whatsapp_message 
from open_site import open_site
from tools import whatsapp_tool , web_site_tool
#langchain and other imports

from langchain_google_genai import GoogleGenerativeAI , ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_classic.agents import create_tool_calling_agent , AgentExecutor 
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage , SystemMessage
from pydantic import BaseModel , Field
from typing import List
import pandas as pd
import json 


class BusinessDetails(BaseModel):
    business_name: str
    business_industry: str = Field(default="Not mentioned")
    website_url: str
    services: List[str] = Field(default_factory=list)
    target_customers: str = Field(default="Not mentioned")
    email: str = Field(default="Not mentioned")
    phone: str = Field(default="Not mentioned")
    has_whatsapp: bool = False

@tool(description="Generate a personalized WhatsApp outreach message for a business owner based on their business details." , args_schema=BusinessDetails)
def outreach_generation(
    business_name: str,
    business_industry: str ,
    website_url: str,
    services: List[str] ,
    target_customers: str, 
    email: str  ,
    phone: str ,
    has_whatsapp: bool
):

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
    industry = business_industry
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



    chain = prompt | llm 
    result = ""
    for chunk in chain.invoke({"business_data": {
                                 "business_name": business_name,
                                 "business_industry": business_industry,
                                 "website_url": website_url,
                                 "services": services,
                                 "target_customers": target_customers,
                                 "email": email,
                                 "phone": phone,
                                 "has_whatsapp": has_whatsapp
    },
                           "industry_tone": Industry_Tone_config,
                           "industry_tone_style": industry_tone_style,
                           "industry_language": industry_language,
                           "industry_cta": industry_cta}):
        
        
        result += chunk
        print(chunk , end="", flush=True)
       
       
        
    return result

@tool(description="Extract structured business intelligence from a given website URL.")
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
        email: str 
        phone: str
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
        #model = "gemini-2.5-flash",
        model = "gemini-3-pro-preview",
        temperature = 0.2

    )

    print("\n🔍 STEP 1: Analyzing website...")
    chain = prompt | llm | json_parser

    
    result = chain.invoke({"content": web_content[0].page_content})
    #print(result)
    validated_result = WebIntel.model_validate(result)
    pretty_validated_result = json.dumps(validated_result.model_dump(), indent=4 , ensure_ascii=False)
    print(pretty_validated_result)
    #returning the pydantic validated structured result
    return validated_result

@tool(description="Send outreach message via WhatsApp to the given phone number scraped from the target business site using this tool")
def send_outreach_message_via_whatsapp(phone_number: str, message: str):
    """Send outreach message via WhatsApp to the given phone number scraped from the target business site using this tool"""
    try:
        print("="*60)
        print(f"sending the outreach message to {phone_number}")
        print("="*60)
        result = whatsapp_tool.invoke({
            "phone_number": phone_number,
            "message": message
        })
        return result
    except Exception as e:
        return f"An error occurred while sending the WhatsApp message: {str(e)}"


def agent_main():
    """
    Creates an AI agent that can automatically analyze websites and send outreach messages
    """
    #create a prompt that guides the agent's behavior
    agent_prompt = ChatPromptTemplate.from_messages([
    (
                "system",
                """
        You are an autonomous B2B outreach agent.

        Your mission:
        1. Analyze a business website
        2. Extract structured business intelligence
        3. Generate a personalized WhatsApp outreach message
        4. Send the message if a valid phone number exists

        Rules:
        - Always analyze the website first
        - Use ONLY the available tools
        - Do NOT invent data
        - If no phone number exists, stop and explain why
        - Be precise and deterministic
        - Never expose internal reasoning
        """
    ),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

    llm = ChatGoogleGenerativeAI(
        model = "gemini-3-pro-preview",
        temperature = 0.2
    )

    #define the tools the agent can use
    tools = [web_intel, outreach_generation, send_outreach_message_via_whatsapp]

    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=agent_prompt,
        
    )

    #wrap in the agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )
    

    return agent_executor
    


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <website_url>")
        sys.exit(1)
        
    website_url = sys.argv[1]
    agent = agent_main()

    result = agent.invoke({"input": f"Analyze the website {website_url} and send a personalized WhatsApp outreach message to the business owner."})
    print("\n" + "="*60)
    print("FINAL AGENT OUTPUT")
    print("="*60)
    print(result)
    print("="*60 + "\n")
