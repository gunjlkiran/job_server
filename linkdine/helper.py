from datetime import datetime


def convert_timestamps(timestamps):
    try:
        return datetime.fromtimestamp(int(timestamps) / 1000)
    except:
        return None


def format_description(description):
    return f'{description[:150]}... <span class="show-more" data-description="{description}">Show more</span>' if len(
        description) > 150 else description
