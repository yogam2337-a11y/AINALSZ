from pyfiglet import Figlet
from rich.console import Console

console = Console()

def show_banner():
    fig = Figlet(font="slant")

    console.print(f"[bold cyan]{fig.renderText('AINALSZ')}[/bold cyan]")

    console.print("[green]Advanced Intelligent Linux Security Zone[/green]")
    console.print("[white]Author : Chulo[/white]")
    console.print("[white]Version: 1.0.0[/white]")

    console.rule()