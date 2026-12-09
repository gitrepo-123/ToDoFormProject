from flask import Flask, request, jsonify
from dotenv import load_dotenv
import pymongo 
import os

load_dotenv()

MONGO_URL = os.getenv('MONGO_URL') 

client = pymongo.MongoClient(MONGO_URL)
db = client.test
collection = db['Watch-sales']

app = Flask(__name__)
@app.route('/submittodoitem', methods=['POST']) 
def submittodoitem():                           
    data = dict(request.json)
    collection.insert_one(data)
    return 'Data submitted Successfully'

@app.route('/view')  
def view():
    data=collection.find()
    data=list(data)
    for i in data:
        del i['_id']
    data = {
        'data': data
        }        
    return jsonify(data)
    
if __name__=='__main__':

    app.run(host='localhost',port=6000,debug=True)
