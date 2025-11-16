import os
import datetime as dt
import pandas as pd

# Viikottaiset puunhinnat
today = dt.datetime.now().date()
weeklyfile = '2021week.csv'
filetime = dt.datetime.fromtimestamp(os.path.getmtime(weeklyfile))
print("Nykyisen tiedoston päivä", filetime)
print("Onko uusin viikottainen puunhinnat-tiedosto haettu:")
if filetime.date() == today:
    print("Viimeisin tiedosto on haettu jo aiemmin")
else:
    print("Ei ole, haetaan uusi viikottaiset puunhinnat-tiedosto palvelimelta")

    link = 'https://smksatietotiimi.blob.core.windows.net/tieto/Hakkuuaikomukset_2021.xlsx'
    cols_hakkuuaikomukset = (5, 7, 8, 9, 10, 11, 12, 13, 14, 15)
    hd = pd.read_excel(link, usecols=cols_hakkuuaikomukset)
    hd_short = hd.groupby(['vuosi', 'viikko', 'hakkuutapa']).sum()
    hd_short = hd_short.groupby(level=1).sum()
    hd_short.to_csv('2021week.csv')
    print("Tiedosto ladattu")
