"""
CodeOrbit Tech - AI Internship
Task 1: Rule-Based Chatbot

How the chatbot decides its response (summary):
1. The user's message is cleaned (lowercase, extra spaces removed).
2. The message is checked against rules in a fixed order using
   if-else logic and regular-expression (pattern) matching.
3. The FIRST rule that matches decides the reply.
4. If no rule matches, a fallback reply is returned.
"""

import re
import random
from datetime import datetime

BOT_NAME = "OrbitBot"


def clean_text(text):
    """Convert input to lowercase and remove extra spaces/punctuation
    so that 'Hello!!' and 'hello' are treated the same way."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s']", "", text)   # remove punctuation
    text = re.sub(r"\s+", " ", text)       # collapse multiple spaces
    return text


def get_response(user_input):
    """Decide the bot's reply using rules (if-else + pattern matching)."""
    text = clean_text(user_input)

    # Rule 0: Empty input -> ask the user to type something
    if text == "":
        return "Please type something so I can help you."

    # Rule 1: Greetings
    # \b means a whole-word match, so 'hi' won't match inside 'this'.
    if re.search(r"\b(hi|hello|hey|hii|good morning|good evening|good afternoon)\b", text):
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there! What would you like to know?",
            "Hey! Nice to meet you.",
        ])

    # Rule 2: Asking how the bot is
    if re.search(r"\bhow are you\b|\bhow r u\b|\bhow do you do\b", text):
        return "I'm just a program, but I'm running great! How about you?"

    # Rule 3: Asking the bot's name
    if re.search(r"\b(your name|who are you|what are you)\b", text):
        return f"I'm {BOT_NAME}, a simple rule-based chatbot built with Python."

    # Rule 4: Asking what the bot can do
    if re.search(r"\b(help|what can you do|features|abilities)\b", text):
        return ("I can greet you, tell the time and date, tell a joke, "
                "and answer a few basic questions. Type 'bye' to exit.")

    # Rule 5: Time
    if re.search(r"\b(time)\b", text):
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    # Rule 6: Date
    if re.search(r"\b(date|today|day)\b", text):
        return "Today's date is " + datetime.now().strftime("%d %B %Y (%A)") + "."

    # Rule 7: Questions about the internship / company
    if re.search(r"\b(internship|codeorbit)\b", text):
        return "CodeOrbit Tech offers an AI internship with hands-on tasks and a verified certificate."

    # Rule 8: Questions about Python
    if re.search(r"\b(python)\b", text):
        return "Python is a beginner-friendly programming language widely used in AI and data science."

    # Rule 9: Questions about AI
    if re.search(r"\b(ai|artificial intelligence)\b", text):
        return "AI means making machines perform tasks that normally need human intelligence, like learning and decision-making."

    # Rule 10: Jokes
    if re.search(r"\b(joke|funny|laugh)\b", text):
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the Python programmer wear glasses? Because they couldn't C!",
            "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep.'",
        ])

    # Rule 11: Thanks
    if re.search(r"\b(thanks|thank you|thx)\b", text):
        return "You're welcome! Happy to help."

    # Rule 12: Goodbye (also used by main loop to exit)
    if re.search(r"\b(bye|goodbye|exit|quit|see you)\b", text):
        return "Goodbye! Have a great day!"

    # FALLBACK: no rule matched, so respond to unknown input politely
    return random.choice([
        "Sorry, I didn't understand that. Could you rephrase it?",
        "Hmm, I don't know about that yet. Try asking about the time, Python, or AI.",
        "I'm not sure how to respond. Type 'help' to see what I can do.",
    ])


def is_exit(user_input):
    """Check whether the user wants to end the chat."""
    return bool(re.search(r"\b(bye|goodbye|exit|quit)\b", clean_text(user_input)))


def main():
    print("=" * 50)
    print(f"  Welcome to {BOT_NAME} - Rule-Based Chatbot")
    print("  Type 'help' for options or 'bye' to exit.")
    print("=" * 50)

    while True:
        user_input = input("You: ")
        print(f"{BOT_NAME}:", get_response(user_input))
        if is_exit(user_input):
            break


if __name__ == "__main__":
    main()
