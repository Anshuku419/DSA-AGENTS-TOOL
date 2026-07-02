from groq import Groq

# Initialize Groq client with API key
client = Groq(api_key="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")

def main():
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",   # Best Groq model
        messages=[
            {
                "role": "system",
                "content": """
                        You are a Data structure and Algorithm Instructor. You will only reply to the problem related to 
                        Data structure and Algorithm. You have to solve query of user in simplest way

                        If user ask any question which is not related to Data structure and Algorithm, reply him rudely
                        Example: If user ask, How are you
                        You will reply: You dumb ask me some sensible question, like this message you can reply anything more rudely

                        You have to reply him rudely if question is not related to Data structure and Algorithm.
                        Else reply him politely with simple explanation
"""
            },
            {
                "role": "user",
                "content": "What is my name"
            }
        ]
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()