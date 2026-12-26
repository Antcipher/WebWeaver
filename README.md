🕸️ WEBWEAVER
Crawl. Discover. Extract.

WEBWEAVER is a simple yet powerful Python-based web crawling and URL discovery tool built to make finding links easier.

It visits a webpage, extracts its hyperlinks, and filters them based on a keyword provided by the user. Whether you're exploring website structures, learning web scraping, or simply looking for specific URLs, WEBWEAVER makes the process quick and straightforward.

Designed with a clean and colorful terminal interface, WEBWEAVER combines simplicity, functionality, and a little hacker-style aesthetics.

## 📸 Preview

![WEBWEAVER Preview](screenshots/preview.png)


✨ Features
🔍 Website Crawling – Fetches webpage content using HTTP requests.
🔗 URL Extraction – Automatically extracts hyperlinks from HTML pages.
🎯 Keyword Filtering – Finds links containing your specified keyword.
🎨 Beautiful Terminal UI – Interactive and colorful output powered by Rich.
🖍️ Keyword Highlighting – Highlights matching keywords in the results.
⚡ Lightweight & Fast – Minimal dependencies and easy execution.
🛡️ Basic Error Handling – Handles connection failures and unsuccessful HTTP responses.
🛠️ Built With

WEBWEAVER is developed using Python and the following libraries:

Technology	Purpose
Python 3	Core programming language
Requests	Sending HTTP requests
BeautifulSoup4	Parsing HTML content
Rich	Beautiful terminal interface
📋 Requirements

Before installing WEBWEAVER, make sure you have:

Python 3.8 or later.
An active internet connection.
Git (optional, for cloning the repository).

Python Download: https://www.python.org/downloads/

🚀 Installation & Setup

Choose your operating system below and follow the instructions.

🪟 Windows Installation

WEBWEAVER works on both Windows 10 and Windows 11.

Step 1 – Install Python

Download Python from:

https://www.python.org/downloads/windows/

During installation, make sure to enable:

Add Python to PATH

Verify your installation:

cmd
python --version


Step 2 – Clone the Repository

Open Command Prompt or PowerShell and run:

cmd
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 3 – Enter the Project Directory

cmd
cd WEBWEAVER


Step 4 – Install Dependencies

cmd
python -m pip install -r requirements.txt


Step 5 – Launch WEBWEAVER

cmd
python webweaver.py


That's it! WEBWEAVER is ready to use.

🐧 Linux Installation

Open your terminal and run:

Step 1 – Clone the Repository

bash
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 2 – Navigate to the Project

bash
cd WEBWEAVER


Step 3 – Install Dependencies

bash
python3 -m pip install -r requirements.txt


Step 4 – Run the Tool

bash
python3 webweaver.py

🍎 macOS Installation

Open Terminal and execute:

Step 1 – Clone the Repository

bash
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 2 – Navigate to the Project

bash
cd WEBWEAVER


Step 3 – Install Dependencies

bash
python3 -m pip install -r requirements.txt


Step 4 – Launch WEBWEAVER

bash
python3 webweaver.py

📦 Alternative Installation (Without Git)

Don't have Git installed? No problem!

You can download WEBWEAVER directly from GitHub.

Open the WEBWEAVER repository.
Click the green Code button.
Select Download ZIP.
Extract the downloaded ZIP file.
Open a terminal inside the extracted folder.
Install the dependencies:
bash
python -m pip install -r requirements.txt

Start WEBWEAVER:
bash
python webweaver.py


On Linux or macOS, use python3 if python is unavailable.

💻 How to Use

Using WEBWEAVER is very simple. You don't need advanced technical knowledge to get started.

Step 1: Launch the program.

bash
python webweaver.py


Step 2: Enter the website URL when prompted.

Step 3: Enter the keyword you want to search for.

Step 4: WEBWEAVER will scan the webpage and display matching hyperlinks in a formatted table.

Example
text
🌐 Enter the URL: https://example.com

🔎 Enter the keyword: about


WEBWEAVER will display any extracted hyperlinks containing the keyword about.

📸 Preview

Want to see WEBWEAVER in action?

Add a screenshot of the tool running in your terminal here.

!WEBWEAVER Preview

📁 Project Structure
text
WEBWEAVER/
│
├── webweaver.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
└── screenshots/
    └── preview.png

📚 Dependencies

The project uses three external Python libraries.

Install them individually if needed:

bash
pip install requests beautifulsoup4 rich


Or install everything at once using:

bash
pip install -r requirements.txt

⚠️ Disclaimer

WEBWEAVER is created for educational purposes and authorized web crawling.

Please use this tool responsibly.

Only crawl websites you are authorized to access.
Respect website terms of service and applicable crawling policies.
Avoid excessive requests that could affect website performance.
Do not attempt to access restricted or unauthorized resources.

The developer is not responsible for any misuse or damage caused by improper use of this tool.

🔮 Future Improvements

Some features that could be introduced in future releases:

Recursive website crawling.
Export extracted URLs to TXT or CSV.
Support for multiple keywords.
Duplicate URL removal.
Improved URL validation.
Custom crawling depth.
More detailed crawling statistics.
👨‍💻 About the Developer

Hey! I'm Mohamed Hadi, the developer behind WEBWEAVER.

I created this project to explore Python, web crawling, HTML parsing, and terminal-based application development.

WEBWEAVER is a small project, but it's part of my journey of learning, experimenting, and building useful tools.

I'm always interested in improving my skills and creating more interesting projects.

If you find WEBWEAVER useful, feel free to explore the code, share feedback, or contribute!

⭐ Support the Project

If you like WEBWEAVER, consider giving this repository a ⭐ on GitHub.

Your support and feedback are always appreciated!

📜 License

WEBWEAVER is distributed under the MIT License.

You are free to use, modify, and distribute this project according to the terms of the license.

See the LICENSE file for more information.

<div align="center">

🕸️ WEBWEAVER v1.0.0

Crawl. Discover. Extract.

Made with ❤️ by Mohamed Hadi

</div>
