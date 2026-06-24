SUMMARIZE_PROMPT = """
Summarize the following text clearly and concisely:

{text}
"""

TRANSLATE_PROMPT = """
Translate the following text into {language}.

Text:
{text}
"""

EMAIL_PROMPT = """
Generate a professional email.

Purpose: {purpose}
Tone: {tone}
Recipient: {recipient}

Write only the email content.
"""