import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich.prompt import Prompt

console = Console()

# Defined the ASCII banner and subtitle
BANNER = """[bold yellow]
██╗    ██╗███████╗██████╗ ██╗    ██╗███████╗ █████╗ ██╗   ██╗███████╗██████╗
██║    ██║██╔════╝██╔══██╗██║    ██║██╔════╝██╔══██╗██║   ██║██╔════╝██╔══██╗
██║ █╗ ██║█████╗  ██████╔╝██║ █╗ ██║█████╗  ███████║██║   ██║█████╗  ██████╔╝
██║███╗██║██╔══╝  ██╔══██╗██║███╗██║██╔══╝  ██╔══██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚███╔███╔╝███████╗██████╔╝╚███╔███╔╝███████╗██║  ██║ ╚████╔╝ ███████╗██║  ██║
 ╚══╝╚══╝ ╚══════╝╚═════╝  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝
[/bold yellow]
[bold cyan]                 Crawl. Discover. Extract.[/bold cyan]
                         [white]v1.0.0[/white]

                 [bold magenta]Welcome to WEBWEAVER[/bold magenta]
                 [bold white]Made By Mohamed Hadi[/bold white]
"""

def spider_crawler(url, keyword):
    try:
        with console.status("[bold cyan]🔍 Crawling website...[/bold cyan]"):
            response = requests.get(url, timeout=10) # Added a timeout for safety
    except:
        console.print("[red]Invalid Error Occurred![/red]")
        return

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")

        a_tag = soup.find_all("a")
        urls = []

        for tag in a_tag:
            href = tag.get("href")

            if href is not None and href != "" and keyword in href:
                urls.append(href)

        if not urls:
            console.print("[red]No URLs found containing the keyword![/red]")
            return

        table = Table(title="🔗 Found URLs")

        table.add_column("#", style="cyan")
        table.add_column("URL", style="green")

        for number, found_url in enumerate(urls, 1):
            url_text = Text(found_url)
            url_text.highlight_words([keyword], style="bold red")

            table.add_row(str(number), url_text)

        console.print(table)

    else:
        console.print(
            f"[red]Request failed! Status code: {response.status_code}[/red]"
        )

# Print the banner when the script starts
console.print(BANNER)

url = Prompt.ask("[bold cyan]🌐 Enter the URL[/bold cyan]")
keyword = Prompt.ask("[bold yellow]🔎 Enter the keyword[/bold yellow]")

spider_crawler(url, keyword)
