from difflib import get_close_matches

def find_match(user_input, categories):

    match = get_close_matches(
        user_input,
        categories,
        n=1,
        cutoff=0.5
    )

    if match:
        return match[0]

    return None