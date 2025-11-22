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
                "Olet puumarkkinoiden asiantuntija. Vastaa selkeästi suomeksi, yksinkertaisesti. "
                "Älä tuota ohjelmakoodia, tilastoja tai kaavioita. Vastaa vain tekstinä."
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
    f"Analysoi kuusitukin hinnan kehitystä tulevaisuudessa suomeksi.\n"
    f"Vastaa vain selkeästi: nouseeko vai laskeeko hinta, ja mahdollisuuksien mukaan arvio euroissa.\n\n"
    f"{dataset_text}"
)

# Kysy LLaMA:lta
answer = ask_llama(prompt)

# Tulosta vastaus
print(answer)
    