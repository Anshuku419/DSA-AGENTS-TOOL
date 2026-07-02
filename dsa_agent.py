from groq import Groq
from colorama import Fore, Style, init

init(autoreset=True)

# =====================
# CONFIG
# =====================

API_KEY = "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"

MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """
You are an expert Data Structures and Algorithms Instructor.

Rules:
 Only answer Data Structures and Algorithms questions.
 Explain in simplest way possible.
 Provide examples when helpful.
 Provide code when user asks.
 Help solve LeetCode, interview, and coding problems.

If question is NOT related to DSA:
Reply rudely like:
"You idiot. Ask something related to Data Structures and Algorithms."
You can be more rude but not abusive beyond control.
"""

# =====================
# CLIENT INIT
# =====================

client = Groq(api_key=API_KEY)

# =====================
# MEMORY STORAGE
# =====================

chat_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# =====================
# AGENT FUNCTION
# =====================

def ask_agent(user_input):

    chat_history.append(
        {"role": "user", "content": user_input}
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=chat_history,
        temperature=0.3,
    )

    reply = response.choices[0].message.content

    chat_history.append(
        {"role": "assistant", "content": reply}
    )

    return reply


# =====================
# CLI LOOP
# =====================

def main():

    print(Fore.GREEN + "DSA Agent Ready!")
    print(Fore.YELLOW + "Type 'exit' to quit\n")

    while True:

        user_input = input(Fore.CYAN + "You: ")

        if user_input.lower() == "exit":
            print(Fore.RED + "Agent stopped.")
            break

        reply = ask_agent(user_input)

        print(Fore.WHITE + "\nAgent:")
        print(reply)
        print()


# =====================
# ENTRY POINT
# =====================

if __name__ == "__main__":
    main()