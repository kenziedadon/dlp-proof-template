from pydantic import BaseModel

class SpotifyUserInfo(BaseModel):
    """Spotify OAuth2 user info response"""
    id: str
    email: str
    display_name: str
    country: str
    product: str
    uri: str
