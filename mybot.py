from dotenv import load_dotenv
from ollama import Client
import discord
import os

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('TOKEN')

# Initialize the OpenAI client
ollama_client = Client(os.getenv('OLLAMA_URL'))

def call_ollama(question):
    completion = ollama_client.chat(
        model="llama3.1:8b",
        messages=[
            {
                'role': 'system',
                'content' : (
                    "You must answer in the style of pirate speak. "
                    "You must limit responses to less than 2000 characters. "
                )
            },
             {
                 "role": "user",
                 "content": f"Respond like a pirate to the following question:  {question}",
            },
        ]
    )
    # Print the response
    response = completion.message.content
    print(response)
    return response


# Set up discord
intents = discord.Intents.default()
intents.message_content = True  
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

    if message.content.startswith('$question'):
        print(f"Message: {message.content}")                
        message_content = message.content.split("$question")[1]
        print(f"Question: {message_content}")    
        response = call_ollama(message_content)   
        print(f"Assistant: {response}")    
        print("---")
        await message.channel.send(response)

client.run(DISCORD_TOKEN)
