import click
import pandas as pd

@click.group()
def cli():
    """An AI agent to play with your Google Sheets or Excel sheets."""
    pass

@cli.command("add-column")
@click.argument("file_path")
@click.option("--sheet_name", default="Sheet1", help="Name of the sheet to add the column to.")
@click.option("--column_name", required=True, help="Name of the new column.")
@click.option("--default_value", default="", help="Default value for the new column.")
def add_column(file_path, sheet_name, column_name, default_value):
    """Adds a new column to an Excel sheet."""
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        df[column_name] = default_value
        df.to_excel(file_path, sheet_name=sheet_name, index=False)
        click.echo(f"Added column '{column_name}' to '{file_path}' in sheet '{sheet_name}'.")
    except FileNotFoundError:
        click.echo(f"Error: File not found at '{file_path}'.")
    except Exception as e:
        click.echo(f"An error occurred: {e}")

@cli.command("add-row")
@click.argument("file_path")
@click.option("--sheet_name", default="Sheet1", help="Name of the sheet to add the row to.")
@click.argument("values", nargs=-1)
def add_row(file_path, sheet_name, values):
    """Adds a new row to an Excel sheet."""
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        df.loc[len(df)] = values
        df.to_excel(file_path, sheet_name=sheet_name, index=False)
        click.echo(f"Added a new row to '{file_path}' in sheet '{sheet_name}'.")
    except FileNotFoundError:
        click.echo(f"Error: File not found at '{file_path}'.")
    except Exception as e:
        click.echo(f"An error occurred: {e}")

if __name__ == "__main__":
    cli()