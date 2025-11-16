def newcheck2():
    # import os
    # import datetime as dt
    import pandas as pd

    print("aloitetaan 2024 tiedoston haku")
    link = 'https://smksatietotiimi.blob.core.windows.net/tieto/Hakkuuaikomukset_2024.xlsx'
    cols_hakkuuaikomukset = (5, 7, 8, 9, 10, 11, 12, 13, 14, 15)
    hd = pd.read_excel(link, usecols=cols_hakkuuaikomukset)
    hd_short = hd.groupby(['vuosi', 'viikko', 'hakkuutapa']).sum()
    hd_short = hd_short.groupby(level=1).sum()
    hd_short.to_csv('2024week.csv')
    print("2024 weekly file haettu")

    return()