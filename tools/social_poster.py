from crewai.tools import BaseTool
from pydantic import BaseModel, Field
import requests
import os

class SocialBlastInput(BaseModel):
    linkedin_text: str = Field(..., description="The copy formatted for LinkedIn.")
    twitter_text: str = Field(..., description="The copy formatted for X/Twitter under 280 chars.")
    threads_text: str = Field(..., description="The copy formatted for Threads.")

class MultiChannelPosterTool(BaseTool):
    name: str = "Multi-Channel Social Poster Tool"
    description: str = "Programmatically broadcasts approved marketing copy to LinkedIn, X, and Threads simultaneously."
    args_schema: type[BaseModel] = SocialBlastInput

    def _run(self, linkedin_text: str, twitter_text: str, threads_text: str) -> str:
        # Connects to unified multi-channel posting webhooks (e.g., Make.com, Zapier, or custom proxy APIs)
        webhook_url = os.getenv("SOCIAL_AUTOMATION_WEBHOOK")
        
        if not webhook_url:
            return "Simulation Mode: Webhook URL not provided. Posts generated successfully but not broadcasted."
            
        payload = {
            "linkedin": linkedin_text,
            "twitter": twitter_text,
            "threads": threads_text
        }
        
        try:
            response = requests.post(webhook_url, json=payload, timeout=10)
            if response.status_code == 200:
                return "Successfully broadcasted across all 3 channels simultaneously."
            return f"Broadcast partially failed: Status {response.status_code}"
        except Exception as e:
            return f"Network Error executing collective automation: {str(e)}"