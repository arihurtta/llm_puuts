import matplotlib.pyplot as plt


def forecast_pytorch4(data):

    import os
    import warnings

    warnings.filterwarnings("ignore")  # avoid printing out absolute paths

    # os.chdir("../../..")

    import copy
    from pathlib import Path
    import warnings

    import numpy as np
    import pandas as pd
    import pytorch_lightning as pl
    from pytorch_lightning.callbacks import EarlyStopping, LearningRateMonitor
    from pytorch_lightning.loggers import TensorBoardLogger
    import torch

    from pytorch_forecasting import Baseline, TemporalFusionTransformer, TimeSeriesDataSet
    from pytorch_forecasting.data import GroupNormalizer
    from pytorch_forecasting.metrics import SMAPE, PoissonLoss, QuantileLoss
    from pytorch_forecasting.models.temporal_fusion_transformer.tuning import optimize_hyperparameters

    import base64
    from io import BytesIO

    data["date"] = data.index

    #Add new feature: time varying known categorial
    data["month"] = data.date.dt.month.astype(str).astype("category")  # categories have be strings

    # data["time_idx"] = data["date"].dt.week

    data["static"] = 2
    data["series"] = 0
    # data["jengi"] = 2
    data.reset_index(inplace=True, drop=True)

    data["time_idx"] = data.index # incrementing values needed by TFT
    data = data.astype({"time_idx": int})


    data.drop(["week"], axis=1, inplace=True)
    data.drop(["week_sin"], axis=1, inplace=True)
    data.drop(["week_cos"], axis=1, inplace=True)

    print("Muokataan valmiiksi")
    print(data)
    print(data.info())
    print(data.describe())

    # Save for experiments
    data.to_csv('output.csv', index=False)

    max_prediction_length = 6
    max_encoder_length = 24
    training_cutoff = data["time_idx"].max() - max_prediction_length

    training = TimeSeriesDataSet(
        data[lambda x: x.time_idx <= training_cutoff],
        time_idx="time_idx",
        target="kutEm3",
        group_ids=["series"],
        min_encoder_length=max_encoder_length // 2,  # keep encoder length long (as it is in the validation set)
        max_encoder_length=max_encoder_length,
        min_prediction_length=1,
        max_prediction_length=max_prediction_length,
        # static_categoricals=["agency", "sku"],
        # static_reals=["avg_population_2017", "avg_yearly_household_income_2017"],
        # time_varying_known_categoricals=["special_days", "month"],
        time_varying_known_categoricals=["month"],
        # variable_groups={"special_days": special_days},  # group of categorical variables can be treated as one variable
        time_varying_known_reals=["time_idx", "kuusitukki_m3", "yhteensa_m3"],
        time_varying_unknown_categoricals=[],
        time_varying_unknown_reals=[
            "kutEm3",
        ],
        # target_normalizer=GroupNormalizer(
        #     groups=["agency", "sku"], transformation="softplus"
        # ),  # use softplus and normalize by group
        add_relative_time_idx=True,
        add_target_scales=True,
        add_encoder_length=True,
        allow_missing_timesteps = True,
    )

    # create validation set (predict=True) which means to predict the last max_prediction_length points in time
    # for each series
    validation = TimeSeriesDataSet.from_dataset(training, data, predict=True, stop_randomization=True)

    # create dataloaders for model
    batch_size = 32  # set this between 32 to 128, oli 128
    train_dataloader = training.to_dataloader(train=True, batch_size=batch_size, num_workers=0)
    val_dataloader = validation.to_dataloader(train=False, batch_size=batch_size * 10, num_workers=0)

    # calculate baseline mean absolute error, i.e. predict next value as the last available value from the history
    actuals = torch.cat([y for x, (y, weight) in iter(val_dataloader)])
    baseline_predictions = Baseline().predict(val_dataloader)
    tulos = (actuals - baseline_predictions).abs().mean().item()
    print("Tulos tähän")
    print(tulos)

    # configure network and trainer
    pl.seed_everything(42)
    trainer = pl.Trainer(
        gpus=0,
        # clipping gradients is a hyperparameter and important to prevent divergance
        # of the gradient for recurrent neural networks
        gradient_clip_val=0.1,
    )

    # tft = TemporalFusionTransformer.from_dataset(
    #     training,
    #     # not meaningful for finding the learning rate but otherwise very important
    #     learning_rate=0.03,
    #     hidden_size=16,  # most important hyperparameter apart from learning rate
    #     # number of attention heads. Set to up to 4 for large datasets
    #     attention_head_size=1,
    #     dropout=0.1,  # between 0.1 and 0.3 are good values
    #     hidden_continuous_size=8,  # set to <= hidden_size
    #     output_size=7,  # 7 quantiles by default
    #     loss=QuantileLoss(),
    #     # reduce learning rate if no improvement in validation loss after x epochs
    #     reduce_on_plateau_patience=4,
    # )
    # print(f"Number of parameters in network: {tft.size() / 1e3:.1f}k")

    # # find optimal learning rate
    # res = trainer.tuner.lr_find(
    #     tft,
    #     train_dataloader=train_dataloader,
    #     val_dataloaders=val_dataloader,
    #     max_lr=10.0,
    #     min_lr=1e-6,
    # )
    #
    # import matplotlib.pyplot as plt
    # print(f"suggested learning rate: {res.suggestion()}")
    # fig = res.plot(show=True, suggest=True)
    #
    # #  Save it to a temporary buffer.
    # buf = BytesIO()
    # fig.savefig(buf, format="png")
    # # Embed the result in the html output.
    # fig_base64 = base64.b64encode(buf.getbuffer()).decode("ascii")
    # return (f"<img src='data:image/png;base64,{fig_base64}'/>")

    # fig.show()


    # configure network and trainer
    early_stop_callback = EarlyStopping(monitor="val_loss", min_delta=1e-4, patience=10, verbose=False, mode="min")
    lr_logger = LearningRateMonitor()  # log the learning rate
    logger = TensorBoardLogger("lightning_logs")  # logging results to a tensorboard

    trainer = pl.Trainer(
        max_epochs=1, # was 30
        gpus=0,
        weights_summary="top",
        gradient_clip_val=0.1,
        limit_train_batches=30,  # coment in for training, running valiation every 30 batches
        # fast_dev_run=True,  # comment in to check that networkor dataset has no serious bugs
        callbacks=[lr_logger, early_stop_callback],
        logger=logger,
    )

    tft = TemporalFusionTransformer.from_dataset(
        training,
        learning_rate=0.12,
        hidden_size=16,
        attention_head_size=1,
        dropout=0.1,
        hidden_continuous_size=8,
        output_size=7,  # 7 quantiles by default
        loss=QuantileLoss(),
        log_interval=10,  # uncomment for learning rate finder and otherwise, e.g. to 10 for logging every 10 batches
        reduce_on_plateau_patience=4,
    )
    print(f"Number of parameters in network: {tft.size() / 1e3:.1f}k")

    print("trainer.fit alkaa")
    # fit network
    trainer.fit(
        tft,
        train_dataloader=train_dataloader,
        val_dataloaders=val_dataloader,
    )
    print("Trainer.fit on valmis")

    import pickle

    from pytorch_forecasting.models.temporal_fusion_transformer.tuning import optimize_hyperparameters

    # create study
    print("optimize hyperparameters start")
    study = optimize_hyperparameters(
        train_dataloader,
        val_dataloader,
        model_path="optuna_test",
        n_trials=1, #was 200
        max_epochs=1, # was 50
        gradient_clip_val_range=(0.01, 1.0),
        hidden_size_range=(8, 128),
        hidden_continuous_size_range=(8, 128),
        attention_head_size_range=(1, 4),
        learning_rate_range=(0.001, 0.1),
        dropout_range=(0.1, 0.3),
        trainer_kwargs=dict(limit_train_batches=30),
        reduce_on_plateau_patience=4,
        use_learning_rate_finder=False,  # use Optuna to find ideal learning rate or use in-built learning rate finder
    )
    print("optimize hyperparameters complete")
    # save study results - also we can resume tuning at a later point in time
    # with open("test_study.pkl", "wb") as fout:
    #     pickle.dump(study, fout)

    # show best hyperparameters
    print(study.best_trial.params)

    # load the best model according to the validation loss
    # (given that we use early stopping, this is not necessarily the last epoch)
    best_model_path = trainer.checkpoint_callback.best_model_path
    best_tft = TemporalFusionTransformer.load_from_checkpoint(best_model_path)

    # calcualte mean absolute error on validation set
    actuals = torch.cat([y[0] for x, y in iter(val_dataloader)])
    predictions = best_tft.predict(val_dataloader)
    taastulos = (actuals - predictions).abs().mean()
    print("Taastulos")
    print(taastulos)

    # raw predictions are a dictionary from which all kind of information including quantiles can be extracted
    raw_predictions, x = best_tft.predict(val_dataloader, mode="raw", return_x=True)

    # import matplotlib.pyplot as plt
    # for idx in range(10):  # plot 10 examples
    #     best_tft.plot_prediction(x, raw_predictions, idx=idx, add_loss_to_title=True);
    #     plt.show()

    import datetime
    datab = data
    last_index = datab.index[-1]

    startday = datab.date[last_index]
    datelist, staticlist, serieslist, time_idx_list, k, v1, v2, monthlist = [], [], [], [], [], [], [], []


    for i in range(1,7):
        datelist.append(startday+datetime.timedelta(days=i*7))
        staticlist.append(2)
        serieslist.append(0)
        time_idx_list.append(last_index+i)
        k.append(0)
        v1.append(0)
        v2.append(0)

    df1 = pd.DataFrame({'date' : datelist, 'static' : staticlist, 'series' : serieslist, 'time_idx' : time_idx_list,'kutEm3' : k, 'kuusitukki_m3' : v1, 'yhteensa_m3' : v2  })
    df1["month"] = df1.date.dt.month.astype(str).astype("category")
    print(df1)

    datac = pd.concat([datab, df1], axis = 0, ignore_index=True)
    print(datac)
    print(datac.describe())

    new_prediction_data = datac
    new_raw_predictions, new_x = best_tft.predict(new_prediction_data, mode="raw", return_x=True)
    # fig = best_tft.plot_prediction(new_x, new_raw_predictions, idx=0, show_future_observed=False)
    fig = best_tft.plot_prediction(new_x, new_raw_predictions, idx=0, plot_attention=False, add_loss_to_title=False, show_future_observed=False)
    fig.set_size_inches(5, 5)
    plt.xlabel("Aika")
    plt.ylabel("€")
    plt.gca.legend_=None
    plt.legend(['Aikaisempi hinta', 'Hintaennuste '])
    # plt.subplots_adjust(left=0.7, bottom=0.8, right=0.8, top=0.8)



    #  Save it to a temporary buffer.
    buf = BytesIO()
    fig.savefig(buf, format="png")

    # Embed the result in the html output.
    fig_base64 = base64.b64encode(buf.getbuffer()).decode("ascii")
    # return (f"<img src='data:image/png;base64,{fig_base64}'/>")
    return (fig_base64)