from flask import Flask, render_template, request, jsonify
import requests
import json

BACKEND_URL = 'http://localhost:6000'

app = Flask(__name__)
@app.route('/')  
def home():         
    return render_template('index.html')

@app.route('/submittodoitem', methods=['POST']) 
def submittodoitem():                           
    data = dict(request.form)
    requests.post(BACKEND_URL + '/submittodoitem', json = data)
    return 'Data submitted Successfully'

@app.route('/getdata')
def getdata():
    response = requests.get(BACKEND_URL + '/view')
    data = response.json()
    return jsonify(data)
  
if __name__=='__main__':

    app.run(host='localhost',port=5000,debug=True)
