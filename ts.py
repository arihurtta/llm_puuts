def viikkoseuranta():
  # Connect luke for Stumpage prices of roundwood (Puun kantohinnat)
  import requests
  from pprint import pprint
  import json

  f = open('query.json')
  data = json.load(f)
  data["response"]["format"] = 'json'
# data=data["queryObj"]

#  print(data)
  url = 'https://statdb.luke.fi:443/PXWeb/api/v1/fi/LUKE/04 Metsa/04 Talous/26 Puukaupan viikkoseuranta/01_Kantohinnat_viikoittain.px'
  rsp = requests.post(url, json=data)
  print("nyt tulee status koodi")
  print(rsp.status_code)
  rsp_dict = rsp.json()  # Data is stored in dictionary
  pprint(rsp_dict)

#  print("tutkitaan")
#  pprint(rsp_dict["columns"])
#  print("väli")
#  pprint(rsp_dict["columns"][1]["code"])

  print("tutkitaan lisää")
  pprint(rsp_dict["data"][900]["values"][0])
#  print("toinen väli")
#  pprint(rsp_dict["data"][0]["values"])

  import pandas as pd
  pd.set_option('display.max_columns', 10)
#  rsp_pd = pd.DataFrame(list(rsp_dict()))
#  print("panda")
#  print(list(rsp_dict.items()))

  item_list = []
  print("item print")
  for item in (rsp_dict["data"]):
    print(item)
#    rsp_pd = pd.DataFrame.from_dict(item)
#    print("rsp_pd")
#    print(rsp_pd)
    item_list_row = []
    for item2 in item.values():
      item_list_row.append(item2)
      print("item2 row")
      print(item_list_row)
    item_list.append([item_list_row])

#      for item3 in item2:
#        print("item3")
#        print(item3)
#      print("values")
#      print(item2)
#      print(item[item2])

#      rsp_pd = pd.Series(item(item2))

#  print("rsp_pd")
#  print(rsp_pd)
  print("item_list")
  print(item_list)
  # for outerKey, innerDict in rsp_dict["data"].items():
  #   for innerKey, values in innerDict.items():
  #     reformed_dict[(outerKey, innerKey)] = values

  print("listasta näyte")
  print(item_list[1])
  print(item_list[1][0][0])
  print(item_list[1280][0][1])
  print(item_list[1][0][0][0]) # vuosi ja viikko
  print(item_list[1280][0][1][0])  # kuutiot

  print("pituus")
  print(len(rsp_dict["data"]))

  yearweek, kutEm3 = [], []
  for i in range(len(rsp_dict["data"])-1):
    yearweek.append(item_list[i][0][0][0])
    kutEm3.append(item_list[i][0][1][0])

  print("yearweek")
  print(yearweek)
  print("kuuusi eur m3")
  print(kutEm3)

  rsp_pd = pd.DataFrame(list(zip(yearweek, kutEm3)), columns=['yearweek', 'kutEm3'])
  print("panda head")
  print(rsp_pd.head())

  print("tyyppi")
  print(type(rsp_pd.iloc[1284].at["kutEm3"]))
  print(rsp_pd.iloc[1284].at["kutEm3"])

  from datetime import datetime
  print(datetime.strptime(rsp_pd.iloc[1284].at["yearweek"] + ' 1', "%YW%W %w"))

#  rsp_pd["yearweek"] = pd.to_datetime(rsp_pd.yearweek.sub(1).astype(str).add('-0'), format="%YW%W-%w")
  rsp_pd["yearweekdate"] = rsp_pd.yearweek.map(lambda x: str(x) + '-0')
  print("panda head after lambda")
  print(rsp_pd.head())

  print("taulukko")
  print(rsp_pd)

  rsp_pd["yearweekdate"] = pd.to_datetime(rsp_pd["yearweekdate"], format="%YW%W-%w")
  rsp_pd=rsp_pd.set_index("yearweekdate")
  print("datetimepanda head after lambda")
  print(rsp_pd.tail())

  print("datetimepanda head before numeric")
  print(rsp_pd.info(verbose=True))

  rsp_pd["kutEm3"] = pd.to_numeric(rsp_pd["kutEm3"], errors='coerce')

  print("datetimepanda head after numeric")
  print(rsp_pd.tail())



  import base64
  from io import BytesIO
  from matplotlib.figure import Figure
  # import io
  import matplotlib.pyplot as plt
  from datetime import date, timedelta

  today = date.today()
  d1 = today.strftime("%Y-%m-%d")
  d2= (date.today() - timedelta(days=720)).strftime("%Y-%m-%d")
  d3 = (date.today() - timedelta(days=28)).strftime("%Y-%m-%d")
  d4 = "2016-01-01"
  d5 = "2020-01-01"

  paluu="testi"

  print("datantiedot")
  print(rsp_pd["kutEm3"].min())
  print(rsp_pd["kutEm3"].max())

  print("kaiken jälkeen")
  print(type(rsp_pd.iloc[1284].at["yearweek"]))
  print(rsp_pd.iloc[1284].at["yearweek"])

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

  hakkuut2016 = pd.read_csv('2016week.csv')
  hakkuut2017, hakkuut2018 = pd.read_csv('2017week.csv'), pd.read_csv('2018week.csv')
  hakkuut2019, hakkuut2020 = pd.read_csv('2019week.csv'), pd.read_csv('2020week.csv')
  hakkuut2021 = pd.read_csv('2021week.csv')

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
  print("hakkuut 2019 year week date")
  print(hakkuut2019.head())

  hakkuut2019["yearweekdate"] = pd.to_datetime(hakkuut2019["yearweekdate"], format="%YW%W-%w")
  hakkuut2019 = hakkuut2019.set_index("yearweekdate")
  print("hakuut 2019 head after lambda")
  print(hakkuut2019.tail())


  hakkuut2020['viikko'] = hakkuut2020['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2020["yearweekdate"] = hakkuut2020.viikko.map(lambda x: '2020W' + str(x) + '-0')
  hakkuut2020["yearweekdate"] = pd.to_datetime(hakkuut2020["yearweekdate"], format="%YW%W-%w")
  hakkuut2020 = hakkuut2020.set_index("yearweekdate")

  hakkuut2021['viikko'] = hakkuut2021['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  hakkuut2021["yearweekdate"] = hakkuut2021.viikko.map(lambda x: '2021W' + str(x) + '-0')
  hakkuut2021["yearweekdate"] = pd.to_datetime(hakkuut2021["yearweekdate"], format="%YW%W-%w")
  hakkuut2021 = hakkuut2021.set_index("yearweekdate")

  # hakkuut2021.reset_index(inplace=True)
  # hakkuut2021.rename(columns = {'index' : 'viikko'})
  # hakkuut2021['viikko'] = hakkuut2021['viikko'].apply(lambda x: '{0:0>2}'.format(x))
  # hakkuut2021["yearweekdate"] = hakkuut2021.viikko.map(lambda x: '2021W' + str(x) + '-0')
  # hakkuut2021["yearweekdate"] = pd.to_datetime(hakkuut2021["yearweekdate"], format="%YW%W-%w")
  # hakkuut2021 = hakkuut2021.set_index("yearweekdate")

  print("miltä näyttää 2021")
  print(hakkuut2021)
  print(hakkuut2021.tail())

  hakkuut_m3 = pd.concat([hakkuut2016, hakkuut2017, hakkuut2018, hakkuut2019, hakkuut2020, hakkuut2021], axis=0)

# Time series ML model

#  fig, ax = plt.subplots(1,3,figsize=(18,9), sharey=True)
  fig = plt.figure(figsize=(18, 9))
  ax0 = plt.subplot(131)
  ax1 = ax0.twinx()
  ax2 = plt.subplot(132)
  ax3 = ax2.twinx()
  ax4 = plt.subplot(133)
  ax5 = ax4.twinx()

  ax0.get_shared_y_axes().join(ax0, ax2, ax4)
  ax1.get_shared_y_axes().join(ax1, ax3, ax5)

  ax0.set_xlim(pd.Timestamp(d4), pd.Timestamp(d1))
  ax0.set_title("kutEm3")
  ax0.set_ylabel("€")
  ax0.set_xlabel("aika")
  ax0.grid(True)
  ax0.plot(rsp_pd["kutEm3"])
  ax1.plot(hakkuut_m3["kuusitukki_m3"], 'g')

  ax2.set_xlim(pd.Timestamp(d2), pd.Timestamp(d1))
  ax2.set_title("kutEm3")
  ax2.set_ylabel("€")
  ax2.set_xlabel("aika")
  ax2.grid(True)
  ax2.plot(rsp_pd["kutEm3"], marker='o')
  ax3.plot(hakkuut_m3["kuusitukki_m3"], 'g')

  ax4.set_xlim(pd.Timestamp(d3), pd.Timestamp(d1))
  ax4.set_title("kutEm3")
  ax4.set_ylabel("€")
  ax4.set_xlabel("aika")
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
  dataaa = base64.b64encode(buf.getbuffer()).decode("ascii")
  return (rsp_pd, hakkuut_m3, f"<img src='data:image/png;base64,{dataaa}'/>")

def forecast_tensorflow(rsp_pd, hakkuut_m3):
  import numpy as np
  from datetime import datetime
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
  print("Ennuste alkaa")
  print(df1)
  print(df1.describe().transpose())

  print("week type")
  print(type(df1['week'][0]))

  n = len(df1)
  train_df = df1[0:int(n * 0.7)]
  val_df = df1[int(n * 0.7):int(n * 0.9)]
  test_df = df1[int(n * 0.9):]
  num_features = df1.shape[1]
  print("features")
  print(num_features)

  train_mean = train_df.mean(numeric_only = True)
  train_std = train_df.std(numeric_only =  True)



  print("tyypit")
  print(train_df)
  print(train_mean)
  print(train_std)

  print("datatyypit")
  print(train_df.dtypes)

  train_df = (train_df - train_mean) / train_std
  val_df = (val_df - train_mean) / train_std
  test_df = (test_df - train_mean) / train_std

  print("normalisoidut")
  print(train_df.describe(include='all').transpose())

  class WindowGenerator():
    def __init__(self, input_width, label_width, shift,
                 train_df=train_df, val_df=val_df, test_df=test_df,
                 label_columns=None):
      # Store the raw data.
      self.train_df = train_df
      self.val_df = val_df
      self.test_df = test_df

      # Work out the label column indices.
      self.label_columns = label_columns
      if label_columns is not None:
        self.label_columns_indices = {name: i for i, name in
                                      enumerate(label_columns)}
      self.column_indices = {name: i for i, name in
                             enumerate(train_df.columns)}

      # Work out the window parameters.
      self.input_width = input_width
      self.label_width = label_width
      self.shift = shift

      self.total_window_size = input_width + shift

      self.input_slice = slice(0, input_width)
      self.input_indices = np.arange(self.total_window_size)[self.input_slice]

      self.label_start = self.total_window_size - self.label_width
      self.labels_slice = slice(self.label_start, None)
      self.label_indices = np.arange(self.total_window_size)[self.labels_slice]

    def __repr__(self):
      return '\n'.join([
        f'Total window size: {self.total_window_size}',
        f'Input indices: {self.input_indices}',
        f'Label indices: {self.label_indices}',
        f'Label column name(s): {self.label_columns}'])

  w2 = WindowGenerator(input_width=24, label_width=1, shift=1,
                       label_columns=['kutEm3'])
  print("window")
  print(w2)

  def split_window(self, features):
    inputs = features[:, self.input_slice, :]
    labels = features[:, self.labels_slice, :]
    if self.label_columns is not None:
      labels = tf.stack(
        [labels[:, :, self.column_indices[name]] for name in self.label_columns],
        axis=-1)

    # Slicing doesn't preserve static shape information, so set the shapes
    # manually. This way the `tf.data.Datasets` are easier to inspect.
    inputs.set_shape([None, self.input_width, None])
    labels.set_shape([None, self.label_width, None])

    return inputs, labels

  WindowGenerator.split_window = split_window

  import tensorflow as tf

  print("tensorin tyypit")
  print(train_df.dtypes)
  print("w2 tiedot")
  print(w2.total_window_size)

  # train_df1 = np.asarray(train_df).astype('float32')
  # print("train df1 tiedot")
  # print(train_df.dtypes)

  print("numpy array")

  a = np.array(train_df[:w2.total_window_size])
  print(a.shape)

  print("onko panda vai numpy")
  print(train_df[200:200+w2.total_window_size])



#  Stack three slices, the length of the total window.
  example_window = tf.stack([np.array(train_df[:w2.total_window_size]),
                             np.array(train_df[50:50 + w2.total_window_size]),
                             np.array(train_df[150:150 + w2.total_window_size])])

#  example_window = tf.stack([train_df1[:w2.total_window_size], train_df1[100:100 + w2.total_window_size], train_df1[200:200 + w2.total_window_size]])

  example_inputs, example_labels = w2.split_window(example_window)

  print('All shapes are: (batch, time, features)')
  print(f'Window shape: {example_window.shape}')
  print(f'Inputs shape: {example_inputs.shape}')
  print(f'Labels shape: {example_labels.shape}')

# Plot data
  w2.example = example_inputs, example_labels

  def plot(self, model=None, plot_col='kutEm3', max_subplots=3):

    inputs, labels = self.example
    plt.figure(figsize=(12, 8))
    plot_col_index = self.column_indices[plot_col]
    max_n = min(max_subplots, len(inputs))
    for n in range(max_n):
      plt.subplot(max_n, 1, n + 1)
      plt.ylabel(f'{plot_col} [normed]')
      plt.plot(self.input_indices, inputs[n, :, plot_col_index],
               label='Inputs', marker='.', zorder=-10)

      if self.label_columns:
        label_col_index = self.label_columns_indices.get(plot_col, None)
      else:
        label_col_index = plot_col_index

      if label_col_index is None:
        continue

      plt.scatter(self.label_indices, labels[n, :, label_col_index],
                  edgecolors='k', label='Labels', c='#2ca02c', s=64)
      if model is not None:
        predictions = model(inputs)
        plt.scatter(self.label_indices, predictions[n, :, label_col_index],
                    marker='X', edgecolors='k', label='Predictions',
                    c='#ff7f0e', s=64)

      if n == 0:
        plt.legend()

    plt.xlabel('Week [Date]')

    buf = BytesIO()
    plt.savefig(buf, format="png")
    # Embed the result in the html output.
    databb = base64.b64encode(buf.getbuffer()).decode("ascii")
    return (f"<img src='data:image/png;base64,{databb}'/>")

  WindowGenerator.plot = plot

  import base64
  from io import BytesIO
  import matplotlib.pyplot as plt

  print("plottaillaan")
#kuvatus = w2.plot()

  # Tehdään datasetti
  def make_dataset(self, data):
    data = np.array(data, dtype=np.float32)
    ds = tf.keras.preprocessing.timeseries_dataset_from_array(
      data=data,
      targets=None,
      sequence_length=self.total_window_size,
      sequence_stride=1,
      shuffle=True,
      batch_size=32, )

    ds = ds.map(self.split_window)

    return ds

  WindowGenerator.make_dataset = make_dataset

  #ominaisuudet
  @property
  def train(self):
    return self.make_dataset(self.train_df)

  @property
  def val(self):
    return self.make_dataset(self.val_df)

  @property
  def test(self):
    return self.make_dataset(self.test_df)

  @property
  def example(self):
    """Get and cache an example batch of `inputs, labels` for plotting."""
    result = getattr(self, '_example', None)
    if result is None:
      # No example batch was found, so get one from the `.train` dataset
      result = next(iter(self.train))
      # And cache it for next time
      self._example = result
    return result

  WindowGenerator.train = train
  WindowGenerator.val = val
  WindowGenerator.test = test
  WindowGenerator.example = example

  # Each element is an (inputs, label) pair.

  w2.train.element_spec

#  w2.train.element_spec
  for example_inputs, example_labels in w2.train.take(1):
    print(f'Inputs shape (batch, time, features): {example_inputs.shape}')
    print(f'Labels shape (batch, time, features): {example_labels.shape}')

  single_step_window = WindowGenerator(
    input_width=1, label_width=1, shift=1,
    label_columns=['kutEm3'])

  for example_inputs, example_labels in single_step_window.train.take(1):
    print(f'Inputs shape (batch, time, features): {example_inputs.shape}')
    print(f'Labels shape (batch, time, features): {example_labels.shape}')

  column_indices = {name: i for i, name in enumerate(train_df.columns)}

  class Baseline(tf.keras.Model):
    def __init__(self, label_index=None):
      super().__init__()
      self.label_index = label_index

    def call(self, inputs):
      if self.label_index is None:
        return inputs
      result = inputs[:, :, self.label_index]
      return result[:, :, tf.newaxis]

  baseline = Baseline(label_index=column_indices['kutEm3'])

  baseline.compile(loss=tf.losses.MeanSquaredError(),
                   metrics=[tf.metrics.MeanAbsoluteError()])

  val_performance = {}
  performance = {}

  print("Baseline single_step_window")
  val_performance['Baseline'] = baseline.evaluate(single_step_window.val)
  performance['Baseline'] = baseline.evaluate(single_step_window.test, verbose=0)

  wide_window = WindowGenerator(input_width=52, label_width=52, shift=1, label_columns=['kutEm3'])

  print("Baseline wide_window")
  val_performance['Baseline wide'] = baseline.evaluate(wide_window.val)
  performance['Baseline wide'] = baseline.evaluate(wide_window.test, verbose=0)

#  kuvatus = wide_window.plot(baseline)

  linear = tf.keras.Sequential([tf.keras.layers.Dense(units=1)])

  MAX_EPOCHS = 20

  def compile_and_fit(model, window, patience=2):
    early_stopping = tf.keras.callbacks.EarlyStopping(monitor='val_loss',
                                                      patience=patience,
                                                      mode='min')

    model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adam(),
                  metrics=[tf.metrics.MeanAbsoluteError()])

    history = model.fit(window.train, epochs=MAX_EPOCHS,
                        validation_data=window.val,
                        callbacks=[early_stopping])
    return history

  compile_and_fit(linear, single_step_window)

  print("Linear model single_step_window")
  val_performance['Linear'] = linear.evaluate(single_step_window.val)
  performance['Linear'] = linear.evaluate(single_step_window.test, verbose=0)

  print("Linear model wide_window")
  val_performance['Linear wide'] = linear.evaluate(wide_window.val)
  performance['Linear wide'] = linear.evaluate(wide_window.test, verbose=0)

  kuvatus = wide_window.plot(linear)

#  ax6 = plt.subplot(134)
#   ax4 = plt.bar(x=range(len(train_df.columns)),
#           height=linear.layers[0].kernel[:, 0].numpy())
#   ax4.plt.gca()
#   ax4.set_xticks(range(len(train_df.columns)))
#  _ = axis.set_xticklabels(train_df.columns, rotation=90)
#
#   buf = BytesIO()
#   fig.savefig(buf, format="png")
#   # Embed the result in the html output.
#   datacc = base64.b64encode(buf.getbuffer()).decode("ascii")
#   kuvatus = f"<img src='data:image/png;base64,{datacc}'/>"


  return(kuvatus)


