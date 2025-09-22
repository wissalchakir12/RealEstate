from agno.agent import Agent
from agno.team import Team
from agno.models.openai import OpenAIChat
from agno.tools.firecrawl import FirecrawlTools
from agno.tools.reasoning import ReasoningTools
from textwrap import dedent

from tools.airtable_tools import get_all_records, add_record, update_record, add_changes

# Modèle OpenAI
openai_model = OpenAIChat(id="gpt-4o-mini")

# Agents
scraper_agent = Agent(
    name="ScraperAgent",
    model=openai_model,
    instructions=dedent("""
        Tu es un scraper. Récupère les 10 dernières annonces immobilières à Barcelone.
        Extrais : agency_name, url, status ("for sale" ou "for rent").
    """),
    tools=[FirecrawlTools(scrape=True, crawl=False, limit=10)],
    use_json_mode=True
)

logic_agent = Agent(
    name="LogicAgent",
    model=openai_model,
    instructions=dedent("""
        Compare les annonces actuelles avec celles enregistrées :
        - "still" si existe encore
        - "removed" si disparue
        - ajoute nouvelles avec "still"
        Mets à jour Airtable et enregistre les changements.
    """),
    tools=[get_all_records, add_record, update_record, add_changes, ReasoningTools(add_instructions=True)],
    use_json_mode=True,
    show_tool_calls=True
)

ask_agent = Agent(
    name="AskAgent",
    model=openai_model,
    instructions="Réponds aux questions de l’utilisateur sur les annonces sauvegardées.",
    tools=[get_all_records]
)

# Module (Team)
RealEstateModule = Team(
    name="RealEstateModule",
    description="Module pour surveiller et gérer les annonces immobilières à Barcelone.",
    members=[scraper_agent, logic_agent, ask_agent],
    model=openai_model
)
