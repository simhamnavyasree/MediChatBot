
def validate_user_input(user_input):
    """
    Validate the user's question.
    """

    if not user_input:
        return False, "Please enter a question."

    if not user_input.strip():
        return False, "Question cannot be empty."

    if len(user_input) > 1000:
        return False, "Question is too long. Please keep it under 1000 characters."

    return True, "Valid input."
