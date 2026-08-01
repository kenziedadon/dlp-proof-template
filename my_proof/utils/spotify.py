import logging
import requests
from typing import Optional

from my_proof.models.spotify import SpotifyUserInfo
from my_proof.config import settings

def get_spotify_user() -> Optional[SpotifyUserInfo]:
    """
    Get Spotify user information using the OAuth token.

    Returns:
        Optional[SpotifyUserInfo]: User information if successful, None if failed
    """
    try:
        if not settings.SPOTIFY_TOKEN:
            raise ValueError("SPOTIFY_TOKEN is not set in environment")

        response = requests.get(
            "https://api.spotify.com/v1/me",
            headers={"Authorization": f"Bearer {settings.SPOTIFY_TOKEN}"}
        )

        response.raise_for_status()
        user_data = response.json()

        return SpotifyUserInfo(
            id=user_data.get("id", ""),
            email=user_data.get("email", ""),
            display_name=user_data.get("display_name", ""),
            country=user_data.get("country", ""),
            product=user_data.get("product", ""),
            uri=user_data.get("uri", "")
        )

    except Exception as e:
        logging.error(f"Failed to get Spotify user info: {str(e)}")
        return None
