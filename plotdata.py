def plotdata(rsp_pd, hakkuut_m3):
  import matplotlib.pyplot as plt
  from datetime import date, timedelta
  import pandas as pd
  import base64
  from io import BytesIO

  today = date.today()
  d1 = today.strftime("%Y-%m-%d")
  d2= (date.today() - timedelta(days=720)).strftime("%Y-%m-%d")
  d3 = (date.today() - timedelta(days=28)).strftime("%Y-%m-%d")
  d4 = "2016-01-01"
  d5 = "2020-01-01"

  fig = plt.figure(figsize=(4, 9))
  plt.subplots_adjust(hspace=1.0)
  # fig = plt.figure(figsize=(18, 9))

  ax0 = plt.subplot(311)
  plt.xticks(rotation=45)
  ax1 = ax0.twinx()
  ax2 = plt.subplot(312)
  plt.xticks(rotation=45)
  ax3 = ax2.twinx()
  ax4 = plt.subplot(313)
  plt.xticks(rotation=45)
  ax5 = ax4.twinx()

  ax0.get_shared_y_axes().join(ax0, ax2, ax4)
  ax1.get_shared_y_axes().join(ax1, ax3, ax5)

  ax0.set_xlim(pd.Timestamp(d4), pd.Timestamp(d1))
  ax0.set_title("Kuusitukki")
  ax0.set_ylabel("€")
  ax0.set_xlabel("Aika")

  ax0.plot(rsp_pd["kutEm3"], '-b', label='€')
  ax0.legend(loc=3)
  ax0.grid(True)
  ax1.plot(hakkuut_m3["kuusitukki_m3"], '-g', label='m3')
  ax1.set_ylabel("hakkuumäärä [m3]")
  ax1.yaxis.set_label_coords(1.03,1)
  ax1.legend(loc=4)

  ax2.set_xlim(pd.Timestamp(d2), pd.Timestamp(d1))
  ax2.set_title("Kuusitukki")
  ax2.set_ylabel("€")
  ax2.set_xlabel("Aika")
  ax2.grid(True)
  ax2.plot(rsp_pd["kutEm3"], marker='o')
  ax3.plot(hakkuut_m3["kuusitukki_m3"], 'g')

  ax4.set_xlim(pd.Timestamp(d3), pd.Timestamp(d1))
  ax4.set_title("Kuusitukki")
  ax4.set_ylabel("€")
  ax4.set_xlabel("Aika")
  ax4.grid(True)
  ax4.plot(rsp_pd["kutEm3"], marker='o')
  ax5.plot(hakkuut_m3["kuusitukki_m3"], 'g')

#   ax[0].set_title("kutEm3")
#   ax[0].set_ylabel("€")
#   ax[0].set_xlabel("aika")
#   ax[0].grid(True)
#   ax[0].plot(rsp_pd["kutEm3"])
#   ax.append(ax[0].twinx())
#   ax2[0].plot(hakkuut2019["kuusitukki_m3"])
#
#   ax[1].set_xlim(pd.Timestamp(d2), pd.Timestamp(d1))
# #  ax[1].set_xlim(pd.Timestamp('2021-01-01'), pd.Timestamp(d1))
#   ax[1].set_title("kutEm3")
#   ax[1].set_ylabel("€")
#   ax[1].set_xlabel("aika")
#   ax[1].grid(True)
#   ax[1].plot(rsp_pd["kutEm3"], marker='o')
#
#   ax[2].set_xlim(pd.Timestamp(d3), pd.Timestamp(d1))
#   ax[2].set_title("kutEm3")
#   ax[2].set_ylabel("€")
#   ax[2].set_xlabel("aika")
#   ax[2].grid(True)
#   ax[2].plot(rsp_pd["kutEm3"], marker='o')

  #  Save it to a temporary buffer.
  buf = BytesIO()
  fig.savefig(buf, format="png")
  # Embed the result in the html output.
  # dataaa = base64.b64encode(buf.getbuffer()).decode("ascii")
  dataaa = base64.b64encode(buf.getvalue()).decode("utf8")
  # return (f"<img src='data:image/png;base64,{dataaa}'/>")
  return(dataaa)
