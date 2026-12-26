# Python Automation & Web Scraping Portfolio

Hi! I am a Python developer specializing in automating routine tasks, data extraction (web scraping), and building custom Telegram bots. 

Below are examples of ready-to-use scripts that solve common business tasks:

---

### 1. Automated Excel Price List Merger (`excel merger`)
* **Business Problem:** Businesses often receive dozens of daily price lists from different suppliers in `.xlsx` format and spend hours merging them manually.
* **Solution:** A Python script (`pandas`, `os`) that scans a folder, merges all Excel files into a single master table, removes out-of-stock items, and drops duplicate SKUs.
* **Result:** Saves hours of manual spreadsheet work with a single click.

### 2. Smart Folder & File Organizer (`File sorter`)
* **Business Problem:** Cluttered download folders with thousands of unorganized documents, images, and archives.
* **Solution:** A script (`pathlib`, `shutil`, `datetime`) that automatically sorts files into categorized folders and renames PDF documents by adding their creation date (`YYYY-MM-DD_filename.pdf`).

### 3. Multi-Page E-Commerce Web Scraper (`Web scraper`)
* **Business Problem:** Collecting competitor prices, product names, and stock availability across multiple catalog pages.
* **Solution:** A resilient scraper (`requests`, `BeautifulSoup4`) with pagination handling, custom headers, and polite request delays. Exports clean data directly to `.csv` ready for Excel.

### 4. Telegram Lead Generation Bot (`Telegram lead bot`)
* **Business Problem:** Capturing client inquiries 24/7 without losing leads.
* **Solution:** An interactive Telegram bot (`pyTelegramBotAPI`) that guides users through a step-by-step questionnaire (Name, Contact, Project Details) and instantly forwards formatted leads to the manager's Telegram.

---

### How to Run Locally
1. Clone the repository:
   `git clone https://github.com`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run any script:
   `python 03_web_scraper/books_scraper.py`
