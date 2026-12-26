import base64
from playwright.sync_api import ViewportSize, sync_playwright
from playwright_stealth import Stealth
import time
import pandas as pd
import customtkinter

_ENCODED_AUTHOR = "VmFzeWwgQ2hlbGxlbml1ayAoQnJveGVsZW4p"
__author__ = base64.b64decode(_ENCODED_AUTHOR).decode("utf-8")
__copyright__ = "Copyright © 2026, Vasyl Chelleniuk"
__version__ = "1.0.0"
__contacts__ = "https://github.com/Broxelen"


def parser():
    with sync_playwright() as p:
        user_dir = "/chrome_data"
        context = p.chromium.launch_persistent_context(
            user_dir,
            channel="chrome",
            headless=True,
            slow_mo=500,
            viewport=ViewportSize(width=1920, height=1080),
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        )
        Stealth().use_sync(context)
        page = context.new_page()
        page.goto("https://www.ebay.com/")
        search_query = entry_field.get()
        page.locator("#gh-ac").fill(search_query)
        page.locator("#gh-search-btn").click()
        time.sleep(2)
        names = page.locator(".su-styled-text.primary.default").all_text_contents()
        items = page.locator(".su-card-container.su-card-container--horizontal").all()
        scraped_data = []
        for item in items:
            title = item.locator(".su-styled-text.primary.default").first.text_content()
            if title == "Shop on eBay":
                continue
            price = item.locator(".s-card__price").first.text_content()
            scraped_data.append({"Title:": title, "Price:": price})

        context.close()

    excel_table = pd.DataFrame(scraped_data)
    with pd.ExcelWriter("ebay_scraped_data.xlsx", engine="openpyxl") as writer:
        excel_table.to_excel(writer, sheet_name="Ebay Titles", index=False)
        excel_table.to_excel(writer, sheet_name="Ebay Prices", index=False)
        worksheet_titles = writer.sheets["Ebay Titles"]
        worksheet_prices = writer.sheets["Ebay Prices"]

        for col in worksheet_titles.columns:
            max_width = max(len(str(cell.value)) for cell in col)
            worksheet_titles.column_dimensions[col[0].column_letter].width = max_width

        for col in worksheet_prices.columns:
            max_width = max(len(str(cell.value)) for cell in col)
            worksheet_prices.column_dimensions[col[0].column_letter].width = max_width

        textbox.delete("1.0", "end")

        output_text = ""
        for item in scraped_data:
            output_text += f"Title: {item['Title:']}\nPrice: {item['Price:']}\n\n"

        textbox.insert("1.0", output_text)


app = customtkinter.CTk()

app.title(f"eBay Parser v{__version__}")
app.geometry("600x420")
try:
    app.iconbitmap("ebay_parser.ico")
except Exception:
    pass
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)
app.grid_columnconfigure(2, weight=1)

app.grid_rowconfigure(2, weight=1)
app.grid_rowconfigure(3, weight=0)


button = customtkinter.CTkButton(app, text="Start Scraping", fg_color="Green", command=parser)
button.grid(row=1, column=1, padx=20, pady=10)


entry_field = customtkinter.CTkEntry(app, placeholder_text="Enter search query here...", width=300)
entry_field.grid(row=0, column=0, padx=20, pady=10, sticky="ew", columnspan=3)


textbox = customtkinter.CTkTextbox(app, corner_radius=0)
textbox.grid(row=2, column=0, columnspan=3, padx=20, pady=(10, 5), sticky="nsew")


footer_label = customtkinter.CTkLabel(
    app,
    text=f"Developed by {__author__} | {__copyright__}",
    font=("Arial", 11),
    text_color="gray"
)
footer_label.grid(row=3, column=0, columnspan=3, pady=(0, 10), sticky="ew")


app.mainloop()
