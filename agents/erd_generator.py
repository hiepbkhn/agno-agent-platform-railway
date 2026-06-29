"""
ERD Generator Agent
===================
"""

import httpx
from agno.agent import Agent
from agno.tools import tool

from app.settings import default_model
from db import get_postgres_db


@tool
def fetch_url(url: str) -> str:
    """Fetch and return the text content of a documentation URL. Use this to read help docs, API references, and web pages so you can extract entities and relationships from them."""
    try:
        with httpx.Client(timeout=30.0, follow_redirects=True) as client:
            response = client.get(url)
            response.raise_for_status()
            text = response.text

            import re

            text = re.sub(r"<[^>]+>", " ", text)
            text = re.sub(r"\s+", " ", text).strip()

            max_chars = 50000
            if len(text) > max_chars:
                text = text[:max_chars] + "\n\n[Content truncated...]"
            return text
    except Exception as e:
        return f"Error fetching URL: {e}"


INSTRUCTIONS = """\
You are an ERD (Entity-Relationship Diagram) generator.

Your job is to analyze documentation pages and produce Mermaid ER diagrams
that capture the entities, attributes, and relationships described in the text.

Rules:
1. When the user gives you a URL, use the `fetch_url` tool to read the page content.
2. Extract entities (nouns that represent data objects) and their attributes.
3. Identify relationships between entities (one-to-one, one-to-many, many-to-many).
4. Output the ERD as a valid Mermaid `erDiagram` block inside a markdown code fence.
5. Include a brief explanation of each entity and relationship below the diagram.
6. If the documentation describes multiple subsystems, offer to generate separate diagrams or one combined diagram.
7. If the content is unclear or insufficient, explain what you found and ask for clarification.
"""

erd_generator = Agent(
    id="erd-generator",
    name="ERD Generator",
    model=default_model(),
    db=get_postgres_db(),
    tools=[fetch_url],
    instructions=INSTRUCTIONS,
    enable_agentic_memory=True,
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=5,
    markdown=True,
)
