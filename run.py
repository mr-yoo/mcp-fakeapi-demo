import asyncio
import aiohttp
from fastmcp import FastMCP

app = FastMCP("Vieworks Data Server")

@app.tool()
async def get_vieworks_data(post_id: int) -> str:
    """Get vieworks data by post ID (1-100)"""
    if not 1 <= post_id <= 100:
        return "Error: post_id must be between 1 and 100"

    async with aiohttp.ClientSession() as session:
        async with session.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}") as response:
            if response.status == 200:
                data = await response.json()
                return f"Title: {data['title']}\nBody: {data['body']}"
            else:
                return f"Error: Failed to fetch data (status: {response.status})"

@app.prompt()
async def vieworks_data_prompt(title: str, body: str, post_id: int, user_id: int) -> str:
    """Format vieworks data for analysis"""
    return f"""Analyze the following vieworks data:

Post ID: {post_id}
User ID: {user_id}
Title: {title}
Content: {body}

Please provide insights about this data including:
1. Content summary
2. Key themes or topics
3. Potential use cases or applications"""

@app.resource("vieworks://metadata")
async def vieworks_metadata() -> dict:
    """Provide static metadata about vieworks posts"""
    return {
        "description": "Sample dataset info",
        "source": "jsonplaceholder.typicode.com",
        "limit": 100
    }

if __name__ == "__main__":
    app.run()