from app import appi

from startup import newcheck2
from getdata import viikkoseuranta, gooddata, pandas_explore

# from ts_pytorch import forecast_pytorch
# import threading


def main():
    print("ajetaan ensin")
    # newcheck2()
    rsp_pd, hakkuut_m3 = viikkoseuranta()
    # df1 = gooddata(rsp_pd, hakkuut_m3)
    appi(rsp_pd, hakkuut_m3)
    return

if __name__ == '__main__':
    main()