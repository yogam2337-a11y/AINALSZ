from rich.table import Table
from rich.console import Console

console = Console()

def show_menu():

    table = Table(title="AINALSZ")

    table.add_column("No", justify="center")
    table.add_column("Module")

    table.add_row("01", "System Information")
    table.add_row("02", "Network Toolkit")
    table.add_row("03", "Web Toolkit")
    table.add_row("04", "Hash Toolkit")
    table.add_row("05", "Encoder Toolkit")
    table.add_row("06", "Utilities")
    table.add_row("99", "Exit")

    console.print(table)