import os
import requests
from playwright.sync_api import sync_playwright

URL = "https://widget.afisha.yandex.ru/w/sessions/ticketsteam-7661%4066679446?clientKey=990fbf76-01d9-4c27-8bb1-ad38449a2813&widgetName=w2"
BOT_TOKEN = os.environ["9126313991:AAG3sEc5EifskwonQ-fg2Z7IZ4UNLDFO8DI"]
CHAT_ID = os.environ["394463270"]

def send_telegram(text):
    api_url = f"https://telegram.org{BOT_TOKEN}/sendMessage"
    requests.post(api_url, data={"chat_id": CHAT_ID, "text": text})

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(3000)
        
        content = page.inner_text("body")
        browser.close()

        # Если фразы "Билеты проданы" больше нет, а страница не пустая — бьем тревогу
        if "Билеты проданы" not in content and len(content.strip()) > 20:
            send_telegram(f"🚨 ПОЯВИЛИСЬ БИЛЕТЫ / ОТКРЫЛАСЬ РЕГИСТРАЦИЯ!\n\nСрочно переходи:\n{URL}")
            print("Уведомление отправлено!")
        else:
            print("Пока без изменений (Билеты проданы).")

if __name__ == "__main__":
    main()
