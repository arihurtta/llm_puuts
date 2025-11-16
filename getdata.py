def get_eur():
  # Connect luke for Stumpage prices of roundwood (Puun kantohinnat)
  import requests
  from pprint import pprint
  import json
  import pandas as pd

  pd.set_option('display.expand_frame_repr', False)

  # Firstly we'll work with prices of wood, logs that is kantohinnat

  f = open('query.json')
  data = json.load(f)
  data["response"]["format"] = 'json'
# data=data["queryObj"]

#  print(data)
  url = 'https://statdb.luke.fi:443/PXWeb/api/v1/fi/LUKE/04 Metsa/04 Talous/26 Puukaupan viikkoseuranta/01_Kantohinnat_viikoittain.px'
  rsp = requests.post(url, json=data)
  print("statdb.luke.fi - Kantohinnat viikottain - response status code:", rsp.status_code)
  rsp_dict = rsp.json()  # Data is stored in dictionary

  # print("******************************************")
  # pprint(rsp_dict) # Check the contents of dictionary

  # Serialize rsp_dict to a JSON string
  json_string = json.dumps(rsp_dict, indent=4)  # indent for pretty formatting
  
  # Write JSON string to file
  with open('eurm3.json', 'w') as json_file:
      json_file.write(json_string)




  # pd.set_option('display.max_columns', 10)

  #Create lists to store relevant and interesting data
  item_list = []
  # print("item print")
  for item in (rsp_dict["data"]):
    # print(item)
    item_list_row = []
    for item2 in item.values():
      item_list_row.append(item2)
      # print("item2 row")
      # print(item_list_row)
    item_list.append([item_list_row])

  # print("Full list storing all relevant information")
  # print(item_list)
  #
  # print("Check some samples from full list")
  # print(item_list[1])
  # print(item_list[1][0][0])
  # print(item_list[1280][0][1])
  # print("Vuosi ja viikko esimerkki:", item_list[1][0][0][0]) # vuosi ja viikko
  # print("Kantohinta kuusitukille, koko Suomi, päähakkuut esimerkki:", item_list[1280][0][1][0])  # kuutiot

  # Create one dimensional lists
  # print(len(rsp_dict["data"]))
  yearweek, kutEm3 = [], []
  for i in range(len(rsp_dict["data"])):
    yearweek.append(item_list[i][0][0][0])
    kutEm3.append(item_list[i][0][1][0])

  # print("Lista vuosista ja viikoista:\n", yearweek,)
  # print("Lista kuusitukin kantohinnoista:\n", kutEm3)

  #Create pandas dataframe from lists and
  rsp_pd = pd.DataFrame(list(zip(yearweek, kutEm3)), columns=['yearweek', 'kutEm3'])
  print("Dataframe head")
  print(rsp_pd.head())

  rsp_pd["yearweekdate"] = rsp_pd.yearweek.map(lambda x: str(x) + '-0')

  rsp_pd["yearweekdate"] = pd.to_datetime(rsp_pd["yearweekdate"], format="%YW%W-%w")
  rsp_pd=rsp_pd.set_index("yearweekdate")

  rsp_pd["kutEm3"] = pd.to_numeric(rsp_pd["kutEm3"], errors='coerce') # kutEm3 needs to be numeric value

  print("Complete dataframe, tail samples")
  # pd.set_option('display.max_rows', None)
  # print(rsp_pd)
  print(rsp_pd.tail())

  hakkuut_eur = rsp_pd
  return(hakkuut_eur)

def get_m3():
  import pandas as pd

  # Secondly we'll work with the amount of wood and logs which is planned to be harvested (metsänkäyttöilmoitukset)


  import base64
  from io import BytesIO
  from matplotlib.figure import Figure
  # import io
  # import matplotlib.pyplot as plt
  # from datetime import date, timedelta
  #
  # today = date.today()
  # d1 = today.strftime("%Y-%m-%d")
  # d2= (date.today() - timedelta(days=720)).strftime("%Y-%m-%d")
  # d3 = (date.today() - timedelta(days=28)).strftime("%Y-%m-%d")
  # d4 = "2016-01-01"
  # d5 = "2020-01-01"

  paluu="testi"

  # print("datantiedot")
  # print(rsp_pd["kutEm3"].min())
  # print(rsp_pd["kutEm3"].max())
  #
  # print("kaiken jälkeen")
  # print(type(rsp_pd.iloc[1284].at["yearweek"]))
  # print(rsp_pd.iloc[1284].at["yearweek"])

  import requests

  # sresult = requests.get("https://app.powerbi.com/view?r=eyJrIjoiNjcyNjQ5OGYtMjhlNS00OGY5LTgzZWEtNWQ3MDA5NDA4MDc3IiwidCI6ImVhMjQwMTY4LTU1NjAtNDYyMC05NmI1LWE4MjMxOWNlODBhMSIsImMiOjh9&amp;amp;pageName=ReportSection")
  # print("Power pi status code")
  # print(sresult.status_code)
  # print("content")
  # print(sresult.content)

#   from bs4 import BeautifulSoup
#   sresult = requests.get("https://www.metsakeskus.fi/fi/avoin-metsa-ja-luontotieto/tietoa-metsien-kaytosta/hakkuuaikomukset")
#   src = sresult.content
#   print("scribe")
#   print(src)
#   soup = BeautifulSoup(src, 'html.parser')
#   print(soup.prettify())
# #  print("tags")
# #  print(soup.find_all('p'))


  # Open the files which have been loaded in advance
  # Modify the dataframes to have datetime index
  hakkuut2016 = pd.read_csv('2016week.csv')
  hakkuut2017, hakkuut2018 = pd.read_csv('2017week.csv'), pd.read_csv('2018week.csv')
  hakkuut2019, hakkuut2020 = pd.read_csv('2019week.csv'), pd.read_csv('2020week.csv')
  hakkuut2021, hakkuut2022 = pd.read_csv('2021week.csv'), pd.read_csv('2022week.csv')
  hakkuut2023, hakkuut2024 = pd.read_csv('2023week.csv'), pd.read_csv('2024week.csv')
  # hakkuut2023 = pd.read_csv('2023week.csv')

  hakkuut2016['viikko'] = hakkuut2016['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2016["yearweekdate"] = hakkuut2016.viikko.map(lambda x: '2016W' + str(x) + '-0')
  hakkuut2016["yearweekdate"] = pd.to_datetime(hakkuut2016["yearweekdate"], format="%YW%W-%w")
  hakkuut2016 = hakkuut2016.set_index("yearweekdate")

  hakkuut2017['viikko'] = hakkuut2017['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2017["yearweekdate"] = hakkuut2017.viikko.map(lambda x: '2017W' + str(x) + '-0')
  hakkuut2017["yearweekdate"] = pd.to_datetime(hakkuut2017["yearweekdate"], format="%YW%W-%w")
  hakkuut2017 = hakkuut2017.set_index("yearweekdate")

  hakkuut2018['viikko'] = hakkuut2018['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2018["yearweekdate"] = hakkuut2018.viikko.map(lambda x: '2018W' + str(x) + '-0')
  hakkuut2018["yearweekdate"] = pd.to_datetime(hakkuut2018["yearweekdate"], format="%YW%W-%w")
  hakkuut2018 = hakkuut2018.set_index("yearweekdate")


  hakkuut2019['viikko'] = hakkuut2019['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2019["yearweekdate"] = hakkuut2019.viikko.map(lambda x: '2019W' + str(x) + '-0')
  hakkuut2019["yearweekdate"] = pd.to_datetime(hakkuut2019["yearweekdate"], format="%YW%W-%w")
  hakkuut2019 = hakkuut2019.set_index("yearweekdate")

  hakkuut2020['viikko'] = hakkuut2020['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2020["yearweekdate"] = hakkuut2020.viikko.map(lambda x: '2020W' + str(x) + '-0')
  hakkuut2020["yearweekdate"] = pd.to_datetime(hakkuut2020["yearweekdate"], format="%YW%W-%w")
  hakkuut2020 = hakkuut2020.set_index("yearweekdate")

  hakkuut2021['viikko'] = hakkuut2021['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2021["yearweekdate"] = hakkuut2021.viikko.map(lambda x: '2021W' + str(x) + '-0')
  hakkuut2021["yearweekdate"] = pd.to_datetime(hakkuut2021["yearweekdate"], format="%YW%W-%w")
  hakkuut2021 = hakkuut2021.set_index("yearweekdate")

  hakkuut2022['viikko'] = hakkuut2022['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2022["yearweekdate"] = hakkuut2022.viikko.map(lambda x: '2022W' + str(x) + '-0')
  hakkuut2022["yearweekdate"] = pd.to_datetime(hakkuut2022["yearweekdate"], format="%YW%W-%w")
  hakkuut2022 = hakkuut2022.set_index("yearweekdate")

  hakkuut2023['viikko'] = hakkuut2023['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2023["yearweekdate"] = hakkuut2023.viikko.map(lambda x: '2023W' + str(x) + '-0')
  hakkuut2023["yearweekdate"] = pd.to_datetime(hakkuut2023["yearweekdate"], format="%YW%W-%w")
  hakkuut2023 = hakkuut2023.set_index("yearweekdate")

  hakkuut2024['viikko'] = hakkuut2024['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2024["yearweekdate"] = hakkuut2024.viikko.map(lambda x: '2024W' + str(x) + '-0')
  hakkuut2024["yearweekdate"] = pd.to_datetime(hakkuut2024["yearweekdate"], format="%YW%W-%w")
  hakkuut2024 = hakkuut2024.set_index("yearweekdate")
  # hakkuut2024['viikko'] = hakkuut2024['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  # hakkuut2024["yearweekdate"] = hakkuut2024.viikko.map(lambda x: '2024W' + str(x) + '-0')
  # hakkuut2024["yearweekdate"] = pd.to_datetime(hakkuut2024["yearweekdate"], format="%YW%W-%w")
  # hakkuut2024 = hakkuut2024.set_index("yearweekdate")

  # hakkuut2021.reset_index(inplace=True)
  # hakkuut2021.rename(columns = {'index' : 'viikko'})
  # hakkuut2021['viikko'] = hakkuut2021['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  # hakkuut2021["yearweekdate"] = hakkuut2021.viikko.map(lambda x: '2021W' + str(x) + '-0')
  # hakkuut2021["yearweekdate"] = pd.to_datetime(hakkuut2021["yearweekdate"], format="%YW%W-%w")
  # hakkuut2021 = hakkuut2021.set_index("yearweekdate")

  #Combine all years to one single dataframe
  hakkuut_m3 = pd.concat([hakkuut2016, hakkuut2017, hakkuut2018, hakkuut2019, hakkuut2020, hakkuut2021, hakkuut2022, hakkuut2023, hakkuut2024], axis=0)
  print("Complete metsänkäyttöilmoitukset dataframe, tail samples \n", hakkuut_m3.tail(10))

  return (hakkuut_m3)

def gooddata(rsp_pd, hakkuut_m3):
  import numpy as np
  df1 = rsp_pd.join(hakkuut_m3, how='outer')
  df1['index_datetime'] = df1.index
  df1['week'] = df1['index_datetime'].dt.week
  df1.drop(['index_datetime'], inplace=True, axis=1)
  df1.drop(['yearweek'], inplace=True, axis=1)
  df1.drop(['viikko'], inplace=True, axis=1)
  df1.drop(['mantytukki_m3', 'mantykuitu_m3', 'kuusikuitu_m3', 'muutukki_m3', 'muukuitu_m3'], inplace=True, axis=1)
  df1['week'] = df1['week'].astype(int)
  df1['week_sin'] = np.sin(2 * np.pi * df1['week']/53)
  df1['week_cos'] = np.cos(2 * np.pi * df1['week']/53)
  df1 = df1.dropna()
  return(df1)

def pandas_explore(input_dataframe):
  print("Tärkeimmät tiedot dataframesta")
  print(input_dataframe)
  print(input_dataframe.info())
  print(input_dataframe.describe())
  import matplotlib.pyplot as plt
  import matplotlib.pyplot as plt
  plt.close("all")
  input_dataframe.boxplot(column=['kutEm3'])
  plt.show()

  return()