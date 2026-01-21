from mcp.server.fastmcp import FastMCP
import http.client
import urllib.parse
import os

mcp = FastMCP("latest-news-fetcher")

@mcp.tool()
def fetch_news(query: str) -> str:
    """
    Fetch news from RapidAPI Real-Time News Data API.
    
    Args:
        query: The search query (e.g., "Football").
    """
    conn = http.client.HTTPSConnection("real-time-news-data.p.rapidapi.com")

    headers = {
        'x-rapidapi-key': os.getenv("API_KEY"),
        'x-rapidapi-host': os.getenv("API_HOST")
    }
    
    params = {
        "query": query,
        "limit": 5,
        "time_published": "1d",
        "country": "IN",
        "lang": "en"
    }
    
    query_string = urllib.parse.urlencode(params)
    conn.request("GET", f"/search?{query_string}", headers=headers)

    res = conn.getresponse()
    data = res.read()
    
    return data.decode("utf-8")

if __name__ == "__main__":
    mcp.run()
