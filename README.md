# Puunhintojen LLM ennuste 
Tutkitaan miten LLM malli osaa ennustaa puunhintojen kehitystä perustuen avoimeen metsätietoon eli aikaisempien viikkojen toteutuneisiin puukauppahintoihin.

## Luken palvelu
### Rajapinta
https://statdb.luke.fi/PxWeb/pxweb/fi/LUKE/LUKE__met__metryv/0100_metryv.px/

Voit tehdä nettisivulla esimerkkihaun ja valitse sen jälkeen "Lisää taulukko sovellukseesi". Tämän jälkeen kopioi nettisivulla annettu json rakenne tiedostoon query.json

### Rajapinnan kyvykkyydet
**luke_endpoint_capabilities.py** -> luke_forest_endpoint.json\
Tästä on Chat GPT:n avulla tehty mappping.json jota käytetään haettavan ajantasaisen hintatiedon tulkitsemiseen luettavaan muotoon.

### Ajantasainen hintatieto
Ajantasainen viikkokohtainen hintatieto haetaan käyttäe query.json parametreja. Voit muokata parametreja käsin niin halutessasi.

## Koodien suorittamisjärjestys
Näillä skripteillä yhdistetään rajapintapalvelun data ja datan kuvaukset niin että lopputulos on ihmismäisesti luettava tekstimuotoinen tiedosto.\

Hintatiedon hakeminen\
query.json -> **luke_load.py** -> output.jsonl\

Hintatiedon muokkaaminen luettavaan muotoon mitä LLM ymmärtää\
mapping.json + output.jsonl -> **prepare_for_llm.py** -> enriched_output.jsonl

## LLM mallit
Tekstimuotoinen tiedosto annetaan LLM mallille ja kysytään haluttuja kysymyksiä. Voidaan käytää useampaa eri LLM mallia ja tutkia niiden analyysin kyvykkyyksiä.

### llama3
enriched_output.jsonl -> **agent_ollama.py**\
llama3, mikä on ilmainen, ei tuota kovinkaan hyvää analyysiä datasta.

asennetut Ollama-mallit näet komennolla\
`ollama list`

### Open AI
https://platform.openai.com/settings/organization/usage

enriched_output.jsonl -> **agent_openai.py**\

Maksullien OpenAI palvelu tuottaa selkokielisen tuloksen. Open AI käyttö edellyttää että tilaus on tehty ja on ostettu palvelua. Koodiin pitää asettaa `platform.openai.com`sivustolla tehty `OPENAI_API_KEY`.\

Open AI esimerkkianalyysi:\
Kuusitukin hinta on viime vuosina kehittynyt melko selkeän syklisesti: vuoden alussa ja keväällä hinnat nousevat, kun taas loppukesällä ja syksyllä on havaittavissa laskua. Korkeimmillaan hinta on yleensä ollut alkukesästä (touko–heinäkuu). Vuosittainen maksimi saavutettiin vuoden 2024 viikolla 27, jolloin hinta oli 83,45 €/m³, ja vuoden 2025 osalta korkeimmillaan viikolla 21, jolloin hinta oli 85,38 €/m³.