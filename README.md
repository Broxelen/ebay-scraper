# eBay Parser

A lightweight desktop application written in Python that scrapes product titles and prices from eBay and saves them to a formatted Microsoft Excel (`.xlsx`) file.

## ✨ Features

- **Modern GUI:** clean dark-mode interface with one-click operation.
- **Excel export:** generates `.xlsx` spreadsheets with auto-adjusted column widths.
- **Anti-bot handling:** built-in measures for more stable data extraction.

## 💻 Requirements

- Windows 10 / 11 (64-bit)
- Python 3
- Google Chrome installed
- Active internet connection

## ⚙️ Installation

```bash
git clone https://github.com/Broxelen/ebay-scraper.git
cd ebay-scraper
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 🚀 Usage

1. Run the application:
   ```bash
   python ebay_parser.py
   ```
2. Type your search query (e.g. `iPhone 14 Pro`) into the input field.
3. Click **Start Scraping**.
4. Find the results in `ebay_scraped_data.xlsx` in the project folder.

## ⚠️ Disclaimer

This project is intended for educational purposes. eBay’s terms restrict automated data collection, so review them before using this tool and use it at your own risk.
