"""Auth dependencies scaffold."""

type CurrentActor = str


async def get_current_actor() -> CurrentActor:
    """Auth hook placeholder for future JWT integration."""
    return "anonymous"
