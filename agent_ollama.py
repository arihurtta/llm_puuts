from ollama import Client

# Luo client-olio Ollama/LLaMA:lle
client = Client()

# Lue koko JSONL-tiedosto tekstiksi
with open("enriched_output.jsonl", "r", encoding="utf-8") as f:
    dataset_text = f.read()

# Funktio, joka kysyy LLaMA:lta
def ask_llama(prompt: str) -> str:
    # Viestihistoria, jossa mukana system-ohje suomeksi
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
    
    response = client.chat(
        model="llama3",
        messages=messages
    )
    
    # Hae vastaus turvallisesti
    if hasattr(response, "text"):
        return response.text
    elif hasattr(response, "content"):
        return response.content
    else:
        return str(response)

# Luo selkeä prompt suomeksi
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

# Kysy LLaMA:lta
answer = ask_llama(prompt)

# Tulosta vastaus
print(answer)
    