"""
PlantiFi CLI – Professional Farm Assistant Terminal
"""
import click
from rich.console import Console
from src.chatbot.farmer_assistant import FarmerAssistant

console = Console()

@click.group()
def cli():
    """PlantiFi CLI – Quick Farm Operations"""
    pass

@cli.command()
@click.argument('question')
@click.option('--lang', default='English', help='Language (English/Hindi)')
@click.option('--location', default=None, help='User location')
def chat(question, lang, location):
    """Ask the farming chatbot a question"""
    assistant = FarmerAssistant(lang=lang)
    answer = assistant.chat(question, user_location=location)
    console.print(f"[bold green]Chatbot:[/bold green] {answer}")

# TODO: Implement other commands: identify-plant, weather, add-plant, list-plants, market-price

if __name__ == '__main__':
    cli()
