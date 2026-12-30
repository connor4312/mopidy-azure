"""Standalone example: format playback time."""


def format_playback(seconds):
    """Return nonnegative integer seconds as 'M:SS' (e.g. 125 -> '2:05')."""
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an integer")
    if seconds < 0:
        raise ValueError("seconds must be nonnegative")
    minutes, secs = divmod(seconds, 60)
    return f"{minutes}:{secs:02d}"


if __name__ == "__main__":
    print(format_playback(5), format_playback(125))
