from tavily import TavilyClient
import os

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_destination(destination: str):

    query = f"""
    Top attractions in {destination}
    Best things to do in {destination}
    Tourist places in {destination}
    """

    result = client.search(query)

    return str(result)