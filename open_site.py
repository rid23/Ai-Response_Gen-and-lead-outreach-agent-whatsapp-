from playwright.sync_api import sync_playwright
from langchain.tools import tool
import asyncio 



def open_site(url: str) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url , wait_until="domcontentloaded" , timeout=60000)
        #page.wait_for_load_state("networkidle")
        return f"Opened {url}"