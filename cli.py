import click
from utils.chatbot import farmer_chatbot
from utils.plant import identify_plant, detect_disease
from utils.weather import get_weather_advice
from utils.crops import crop_planner
from utils.db import get_history
from utils.lang import translate

@click.group()
def cli():
    """PlantiFi CLI – Quick Farm Operations"""
    pass

@cli.command()
@click.option('--lang', default='English', help='Language (English/Hindi)')
@click.argument('question')
def chat(question, lang):
    """Chat with the farm assistant"""
    answer = farmer_chatbot(question, lang=lang)
    click.echo(translate(answer, lang))

@cli.command()
@click.argument('image_path')
def identify_plant_cmd(image_path):
    """Identify a plant from photo"""
    result = identify_plant(image_path)
    click.echo(result)

@cli.command()
@click.argument('image_path')
def detect_disease_cmd(image_path):
    """Detect disease from leaf photo"""
    result = detect_disease(image_path)
    click.echo(result)

@cli.command()
@click.argument('location')
@click.option('--lang', default='English', help='Language (English/Hindi)')
def check_weather(location, lang):
    """Get weather-based farming advice"""
    advice = get_weather_advice(location, lang=lang)
    click.echo(translate(advice, lang))

@cli.command()
@click.option('--lang', default='English', help='Language (English/Hindi)')
def plan_crops(lang):
    """Get crop planning and seasonal recommendations"""
    click.echo(crop_planner(lang=lang))

@cli.command()
def history():
    """Show chat and farm data history"""
    click.echo(get_history())

if __name__ == '__main__':
    cli()
