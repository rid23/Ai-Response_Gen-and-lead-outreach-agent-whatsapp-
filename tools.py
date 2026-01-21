from langchain_core.tools import StructuredTool
from whatsapp.send_message import send_whatsapp_message
from open_site import open_site

whatsapp_tool = StructuredTool.from_function(
    func=send_whatsapp_message,
    name="send_whatsapp_message",
    description="Use this tool to send a WhatsApp message to a specific phone number. The phone number must be in international format without any '+' or leading zeros. For example, for India, use '919876543210'.",
)

web_site_tool = StructuredTool.from_function(
    func=open_site,
    name="open_site",
    description="Use this tool to open a website in a Playwright browser.",
)