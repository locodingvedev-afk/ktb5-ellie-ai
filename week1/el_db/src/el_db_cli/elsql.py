import click
from week1.el_db.src.el_db.commands.el_cli import start_cli

@click.command()
@click.option('--host', default='127.0.0.1', show_default=True, help='el_db bind host')
@click.option('--port', default=9876, show_default=True, help='el_db bind port')
def run_el_db(host: str, port: int) -> None:
    """EL_DB(ellie db) CLI"""
    start_cli(host, port)


if __name__ == "__main__":
    run_el_db()