from groq import Groq
from dotenv import load_dotenv
import os 
load_dotenv() #open locker 

client = Groq(api_key = os.getenv("GROQ_API_KEY")) #from that locker calling env inside api key 

chat_completion = client.chat.completions.create(
    #
    # Required parameters
    #
    messages=[
        # Set an optional system message. This sets the behavior of the
        # assistant and can be used to provide specific instructions for
        # how it should behave throughout the conversation.
        {
            "role": "system",
            "content": "Answer using only the mysql data provided."
        },
        # Set a user message for the assistant to respond to.
        {
            "role": "user",
            "content": f"{data}:{question}",
        }
    ],

    # The language model which will generate the completion.
    model="openai/gpt-oss-120b",

)

# Print the completion returned by the LLM.
print(chat_completion.choices[0].message.content)
