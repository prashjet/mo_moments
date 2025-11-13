"""Console script for mo_moments."""

import typer
from rich.console import Console

from mo_moments import utils

app = typer.Typer()
console = Console()


@app.command()
def main():
    """Console script for mo_moments."""
    console.print("Replace this message by putting your code into "
               "mo_moments.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
