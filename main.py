from rich.console import Console

from core.banner import show_banner
from core.menu import show_menu
from core.utils import clear, pause

from modules.system.info import system_info

console = Console()

while True:

    clear()

    show_banner()

    show_menu()

    pilihan = input("\nAINALSZ > ").strip()

    if pilihan in ["1", "01"]:

        clear()
        show_banner()
        system_info()
        pause()

    elif pilihan in ["99", "exit", "quit"]:

        console.print("\n[bold red]Good Bye![/bold red]")
        break

    else:

        console.print("\n[red]Menu tidak tersedia.[/red]")
        pause()