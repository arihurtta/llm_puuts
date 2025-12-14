from dotenv import load_dotenv
import os
from openai import OpenAI

# Load .env file from the project folder
load_dotenv()

# Create OpenAI client using the API key inside .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read the entire JSONL dataset as text
with open("enriched_output.jsonl", "r", encoding="utf-8") as f:
    dataset_text = f.read()

def ask_gpt(prompt: str) -> str:
    """
    Sen
    
    ds a prompt to GPT-4.1 with Finnish instructions and returns the response text.
    """

    messages = [
        {
            "role": "system",
            "content": (
                "Olet puumarkkinoiden asiantuntija. Vastaa aina selkeästi suomeksi. "
                "Älä tuota ohjelmakoodia, tilastoja, kaavioita tai teknisiä ohjeita. "
                "Vastaa vain lyhyenä tekstinä ja tee yksinkertainen ennuste."
            )
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    # Call GPT-4.1 (or gpt-4.1-mini if you prefer cheaper)
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages
    )

    # Return the assistant's reply
    return response.choices[0].message.content


# Build the final prompt for the model
prompt = (
    "Analysoi kuusitukin hinnan kehitystä tulevaisuudessa suomeksi. "
    "Minkälainen edellinen hintakehitys on ollut. Mitä löydät datasta"
    "Onko datassa syklisyyttä. Onko joku aika vuodesta milloin hinta on korkein"
    "Mikä on paras hinta tähän mennessä? Mikä on vuotuinen korkein hinta ja millä viikolla se on?"
    "Mikä on viimeisin hinta ja mikä on sen ilmoitusviiko? Mitä arvioit seuraavan viikon hinnaksi?"
    "Tee hintaennuste myös seuraavalle neljälle viikolle"
    "Arvioi ennusteen luotettavuutta ja siihen vaikuttavia tekijöitä\n\n"
    f"{dataset_text}"
)

# Ask GPT and print the answer
answer = ask_gpt(prompt)
print(answer)
