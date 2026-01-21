import playwright
from playwright.sync_api import sync_playwright
import time
import random
from langchain.tools import tool



#this function is to initialize the playwright chromium browser and open the whatsapp web page.
def auto_whatsapp():
    """Initialize the playwright browser and open WhatsApp Web page"""
    #global _playwrigtt, _browser, _page

    playwright = sync_playwright().start()
    browser = playwright.chromium.launch_persistent_context(
        user_data_dir="./whatsapp_data_profile", 
        headless=False,
        args=["--start-minimized"]
        )
    page = browser.pages[0]
    #page.goto("https://web.whatsapp.com/")
        
    return playwright , browser , page



#this function will check if whatsapp us logged in or not.
def wait_for_whatsapp_login(page):
    """check if whatsapp is logged in or not"""
    while True:
        try:
            page.wait_for_selector('xpath=//ol[@id="link-device-instructions-list"]'
            , timeout=5000)
            print("Watsapp web login required , please scan the QR code.")
            return True
        except:
            print("Whatsapp might be logged in already or loading...")
            return False

#this function will simulate human like typing
def human_typing(locator , message):
    """Simulate human-like typing into a given locator."""
    try:
        for char in message:
            locator.type(char)
            time.sleep(random.uniform(0.05, 0.4))  # Random delay between keystrokes
        return True
    except:
        return False
    
#this function will send the ai generated outreach message to the given number 
#tool
def send_whatsapp_message(phone_number: str, message: str):
    """
    Send a WhatsApp message to a specific phone number.
    
    Args:
        phone_number: The recipient's phone number in international format (e.g., '919876543210' for India)
        message: The message text to send
    
    Returns:
        A status message indicating success or failure
    """
    #if I have to wait for whatsapp qr code scanning or not 
    
    #initializing
    pw , browser , page = auto_whatsapp()
    
    #checking if whatsapp login is required or not.

    

    whatsapp_url = f"https://web.whatsapp.com/send?phone={phone_number}"#&text={message}"
    page.goto(whatsapp_url)
    waiting_required = wait_for_whatsapp_login(page)
    if waiting_required:
        input("Press enter after scanning the qr code. -")
        time.sleep(3)
    
    page.wait_for_selector('xpath=(//div[@role="textbox"])[2]',
                           state="visible", 
                           timeout=0)
    input_box_xpath = 'xpath=(//div[@role="textbox"])[2]'
    input_box_locator = page.locator(input_box_xpath)
   
    if human_typing(input_box_locator , message):
        try:
            '''
            send_button_selector = 'xpath=////button[@aria-label="Send"]'
            page.wait_for_selector(send_button_selector, timeout=15000)
            page.click(send_button_selector)
            '''
            time.sleep(random.randint(0.15, 0.3))  # Brief pause before sending
            page.keyboard.press("Enter")
            print(f"Message sent to {phone_number}")
            cleanup_whatsapp(pw , browser , page)
        except Exception as e:
            print(f"Failed to send message to {phone_number}. Send button not found. OR The message must have been sent successfully already.")
            print(f'\n❌ THE ERROR IS: {str(e)}')
            cleanup_whatsapp(pw , browser , page)
        
    else:
        print(f'There was an error while locating the input box using XPATH {input_box_xpath}')
        cleanup_whatsapp(pw , browser , page)


def cleanup_whatsapp(playwright , browser , page):
    """Cleanup and close the playwright browser."""
    browser.close()
    playwright.stop()
    print("WhatsApp resources have been cleaned up.")

'''
if __name__ == "__main__":
    waiting_required = wait_for_whatsapp_login(page)
    if waiting_required:
        input("Press Enter after logging in to WhatsApp Web...")
    else:
        send_whatsapp_message(page=page , )
'''
