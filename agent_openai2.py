from dotenv import load_dotenv
import os
from openai import OpenAI

# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# --------------------------------------------------
# 2. Read full historical dataset (JSONL)
# --------------------------------------------------
with open("enriched_output.jsonl", "r", encoding="utf-8") as f:
    dataset_text = f.read()

# --------------------------------------------------
# 3. Define agent goal
# --------------------------------------------------
AGENT_GOAL = (
    "Analysoi kuusitukin koko hintahistoria. "
    "Kuvaa aiempi hintakehitys, tunnista trendit, syklisyys ja kausivaihtelut. "
    "Arvioi nykyinen hintataso suhteessa historiaan. "
    "Kerro korkein tähän mennessä havaittu hinta sekä tyypillinen vuotuinen huippuajankohta. "
    "Ilmoita viimeisin hinta ja sen ilmoitusviikko. "
    "Tee ennuste seuraavalle viikolle sekä seuraaville neljälle viikolle. "
    "Arvioi lopuksi ennusteen luotettavuutta ja siihen vaikuttavia tekijöitä."
)

# --------------------------------------------------
# 4. Agent function
# --------------------------------------------------
def run_weekly_agent(dataset_text: str) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "Olet itsenäinen analyysiagentti puumarkkinoille. "
                "Saat käyttöösi täydellisen historiallisen hintadatan. "
                "Tehtäväsi on saavuttaa annettu päämäärä mahdollisimman hyvin. "
                "Vastaa aina selkeästi ja tiiviisti suomeksi. "
                "Älä tuota ohjelmakoodia, taulukoita, kaavioita tai teknisiä ohjeita."
            )
        },
        {
            "role": "user",
            "content": (
                f"PÄÄMÄÄRÄ:\n{AGENT_GOAL}\n\n"
                f"KÄYTETTÄVÄ DATA:\n{dataset_text}"
            )
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        temperature=0.3
    )

    return response.choices[0].message.content

# --------------------------------------------------
# 5. Run agent (weekly execution)
# --------------------------------------------------
if __name__ == "__main__":
    result = run_weekly_agent(dataset_text)
    print(result)
