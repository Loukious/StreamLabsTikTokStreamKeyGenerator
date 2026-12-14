import keyring
from keyring.errors import PasswordDeleteError

SERVICE_NAME = "StreamLabsTikTokStreamKeyGenerator"
TOKEN_NAME = "streamlabs_oauth"


def save_token(token: str) -> None:
    """Securely save the OAuth token."""
    if token:
        keyring.set_password(SERVICE_NAME, TOKEN_NAME, token)


def get_token() -> str | None:
    """Retrieve the original OAuth token."""
    return keyring.get_password(SERVICE_NAME, TOKEN_NAME)


def delete_token() -> None:
    """Remove the stored OAuth token."""
    try:
        keyring.delete_password(SERVICE_NAME, TOKEN_NAME)
    except PasswordDeleteError:
        pass