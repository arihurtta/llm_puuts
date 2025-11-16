from flask import Flask, render_template
from flask_bootstrap import Bootstrap
from flask_caching import Cache
from startup import newcheck2
from getdata import get_eur, get_m3, gooddata, pandas_explore
from plotdata import plotdata
from ts import forecast_tensorflow
from ml import forecast_pytorch4
import threading




app = Flask(__name__)
cache = Cache(app,config={'CACHE_TYPE': 'simple'})
bootstrap = Bootstrap(app)

def thread_before():
    with app.app_context():
        newcheck2()
        cache.set("hakkuut_eur", get_eur(), timeout=0)
        cache.set("hakkuut_m3", get_m3(), timeout=0)
        # print("Ollaahn threadissa")
        cache.set("ennuste", forecast_pytorch4(gooddata(cache.get("hakkuut_eur"), cache.get("hakkuut_m3"))), timeout=0)
        return

# thread_before()

@app.before_first_request
def execute_this():
    threading.Thread(target=thread_before).start()

@app.route('/', methods=['GET'])
def home(): 
    print("tulostetaan")
    return render_template('index.html')

@app.route('/market', methods=['GET', 'POST'])
def market():
    plotit = plotdata(cache.get("hakkuut_eur"), cache.get("hakkuut_m3"))
    return render_template('market.html', plot_url=plotit)

@app.route('/forecast', methods=['GET'])
def forecast():
    return render_template('forecast.html', plot_url=cache.get("ennuste"))

@app.route('/about', methods=['GET'])
def about():
    return render_template('about.html')



# def startp_app():
#     threading.Thread(target=app.run).start()

if __name__ == '__main__':
    # startp_app()
    app.run(debug=True, threaded=True)



