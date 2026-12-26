🕸️ WEBWEAVER
Crawl. Discover. Extract.

<p align="center">
<b>A simple, lightweight, and beginner-friendly Python web crawling tool.</b>
<br>
Discover links. Filter URLs. Explore websites.
</p>

<p align="center">
<img src="screenshots/preview.png" alt="WEBWEAVER Preview" width="750">
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Version-1.0.0-green" alt="Version">
<img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
<img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey" alt="Platforms">
</p>

📖 About WEBWEAVER

WEBWEAVER is a Python-based web crawling and URL discovery tool designed to make finding website links simple and fast.

Instead of manually searching through a webpage, WEBWEAVER automatically visits a URL, extracts its hyperlinks, and filters the results using a keyword provided by the user.

Whether you're a beginner learning Python, exploring HTML, or interested in web scraping, WEBWEAVER provides a simple way to get started.

⚡ What can it do?
Enter a website URL.
Provide a keyword to search for.
WEBWEAVER fetches the webpage.
Extracts all available hyperlinks.
Filters links containing your keyword.
Displays matching results in a colorful terminal interface.

Simple input. Fast scanning. Useful results.

✨ Features
Feature	Description
🔍 Website Crawling	Fetches webpage content using HTTP requests.
🔗 URL Extraction	Automatically extracts hyperlinks from HTML.
🎯 Keyword Filtering	Finds URLs containing your specified keyword.
🎨 Colorful Terminal UI	Beautiful terminal interface powered by Rich.
🖍️ Keyword Highlighting	Highlights matching keywords in the output.
⚡ Lightweight	Simple Python tool with minimal dependencies.
🛡️ Error Handling	Handles connection errors and unsuccessful HTTP responses.
🛠️ Built With

WEBWEAVER is developed using Python and three lightweight libraries.

Technology	Purpose
🐍 Python 3	Core programming language
🌐 Requests	Sends HTTP requests and retrieves webpage content
🍜 BeautifulSoup4	Parses HTML and extracts hyperlinks
🎨 Rich	Creates colorful and formatted terminal output
📋 Requirements

Before installing WEBWEAVER, make sure you have:

Python 3.8 or later.
An active internet connection.
Git (optional, for cloning the repository).

Don't have Python installed?

Download it here:

👉 https://www.python.org/downloads/

Important for Windows users: During Python installation, enable the Add Python to PATH option.

🚀 Installation & Setup

Choose your operating system and follow the steps below.

🪟 Windows Installation

Step 1. Install Python

Download Python:

https://www.python.org/downloads/windows/

During installation, make sure to check:

Add Python to PATH

Verify that Python is installed by opening Command Prompt and running:

bash
python --version


Step 2. Download WEBWEAVER

Open Command Prompt or PowerShell and run:

bash
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 3. Open the project folder

bash
cd WEBWEAVER


Step 4. Install the required libraries

bash
python -m pip install -r requirements.txt


Step 5. Start WEBWEAVER

bash
python webweaver.py


🎉 That's it! WEBWEAVER is now running.

🐧 Linux Installation

Open your terminal and execute these commands:

Step 1. Clone the repository

bash
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 2. Navigate into the project folder

bash
cd WEBWEAVER


Step 3. Install dependencies

bash
python3 -m pip install -r requirements.txt


Step 4. Run WEBWEAVER

bash
python3 webweaver.py

🍎 macOS Installation

Open Terminal and follow these steps:

Step 1. Clone the repository

bash
git clone https://github.com/YOUR-USERNAME/WEBWEAVER.git


Step 2. Enter the project directory

bash
cd WEBWEAVER


Step 3. Install dependencies

bash
python3 -m pip install -r requirements.txt


Step 4. Launch WEBWEAVER

bash
python3 webweaver.py

📦 Alternative Installation (Without Git)

Don't have Git installed? No problem!

You can download WEBWEAVER directly as a ZIP file.

Open the WEBWEAVER GitHub repository.
Click the green Code button.
Select Download ZIP.
Extract the downloaded ZIP file.
Open a terminal inside the extracted WEBWEAVER folder.
Install the dependencies:
bash
python -m pip install -r requirements.txt

Start the program:
bash
python webweaver.py


Note: On Linux and macOS, use python3 instead of python if necessary.

💻 How to Use WEBWEAVER

WEBWEAVER is designed to be easy to use, even if you're new to Python.

You don't need to understand complicated commands or provide multiple configuration options.

Step 1 — Launch the tool

Open your terminal inside the project folder and run:

bash
python webweaver.py

Step 2 — Enter a website URL

When prompted, enter the website you want to scan.

Example:

text
🌐 Enter the URL: https://example.com

Step 3 — Enter a keyword

Provide the keyword you want WEBWEAVER to search for.

Example:

text
🔎 Enter the keyword: about

Step 4 — View your results

WEBWEAVER will fetch the webpage, extract its hyperlinks, and display URLs containing your keyword.

Example:

text
🌐 Enter the URL: https://example.com

🔎 Enter the keyword: about

[+] Starting website scan...

[+] Extracting hyperlinks...

[+] Filtering matching URLs...

[+] Scan completed!


The actual matching URLs will depend on the webpage being scanned.

That's how easy it is! 🕸️

📸 Screenshots

See WEBWEAVER in action:

<p align="center">
<img src="screenshots/preview.png" alt="WEBWEAVER Terminal Interface" width="850">
<br>
<i>WEBWEAVER — Colorful and simple terminal interface.</i>
</p>

📁 Project Structure

Here is how the project files are organized:

text
WEBWEAVER/
│
├── webweaver.py          # Main Python application
│
├── requirements.txt      # Required Python libraries
│
├── README.md             # Project documentation
│
├── LICENSE               # MIT License
│
├── .gitignore            # Files ignored by Git
│
└── screenshots/
    └── preview.png       # Project screenshot

📌 What do these files do?
webweaver.py — Contains the main functionality of the tool.
requirements.txt — Lists the Python libraries required to run the project.
README.md — Explains the project and how to use it.
LICENSE — Defines the permissions for using and distributing the project.
.gitignore — Specifies files Git should ignore.
screenshots/ — Stores project screenshots.
📚 Dependencies

WEBWEAVER uses three external Python libraries:

requests
beautifulsoup4
rich

All dependencies can be installed with one command:

bash
pip install -r requirements.txt


Alternatively, install them individually:

bash
pip install requests beautifulsoup4 rich

🔮 Future Improvements

WEBWEAVER is currently at version 1.0.0, but there is plenty of room to grow!

Here are some features that could be introduced in future versions:

Recursive website crawling.
Export extracted URLs to TXT or CSV.
Support for multiple keywords.
Automatic duplicate URL removal.
Improved URL validation.
Custom crawling depth.
Detailed crawling statistics.
Improved crawling performance.

Have an idea? Contributions and suggestions are welcome!

🛡️ Disclaimer

WEBWEAVER is developed for educational purposes and authorized web crawling.

Please use this tool responsibly.

Only crawl websites you are authorized to access.
Respect website Terms of Service and crawling policies.
Avoid sending excessive requests that could affect website performance.
Do not attempt to access restricted or unauthorized resources.

The developer is not responsible for any misuse or damage caused by improper use of this tool.

👨‍💻 About the Developer

Hey! I'm Mohamed Hadi, the developer behind WEBWEAVER.

I created this project to explore Python programming, web crawling, HTML parsing, and terminal-based application development.

WEBWEAVER is a small project, but it's part of my journey of learning, experimenting, and building useful tools.

I'm always interested in improving my skills, exploring new technologies, and creating interesting projects.

If you find WEBWEAVER useful, feel free to explore the source code, share feedback, or contribute!

⭐ Support the Project

If you like WEBWEAVER, consider giving the repository a ⭐ on GitHub!

Your support helps the project gain visibility and motivates further development.

Found it useful? Leave a star! ⭐

🤝 Contributing

Contributions are always welcome!

If you have ideas for improvements or discover a bug:

Fork the repository.
Create a new branch.
Make your changes.
Submit a Pull Request.

Let's make WEBWEAVER better together!

📜 License

WEBWEAVER is distributed under the MIT License.

You are free to use, modify, and distribute this project according to the terms of the license.

See the LICENSE file for more information.

<p align="center">
<b>🕸️ WEBWEAVER v1.0.0</b>
<br>
<i>Crawl. Discover. Extract.</i>
<br><br>
Made with ❤️ by <b>Mohamed Hadi</b>
<br><br>
⭐ If you like this project, don't forget to star the repository!
</p>
