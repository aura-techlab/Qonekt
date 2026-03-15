from typing import Optional


def get_current_user(token: Optional[str] = None):
    """Placeholder security helper.

    Replace this with real authentication (JWT, OAuth, etc.).
    """
    if not token:
        return None
    return {"sub": "anonymous"}