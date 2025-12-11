import json
import os
from flask import Flask, jsonify
from flask import Flask, render_template, request, redirect, session
app = Flask(__name__)



@app.route('/api/data', methods=['GET'])
def get_json_data():
    # Construct the full path to the json file
    # This ensures the file can be found regardless of where the script is run from
    site_root = os.path.realpath(os.path.dirname(__file__))
    json_url = os.path.join(site_root, "test.json")

    # Open the JSON file and load the data into a Python dictionary
    with open(json_url, 'r') as f:
        data = json.load(f)

    # Return the data as a JSON response
    print(data)
    #print("\nSorted by age and name:")
    sorted(data, key=lambda x: x['price'])
    return jsonify(data)
@app.route('/api/handle_post', methods=['POST'])
def handle_post():
    if request.method == 'POST':
        name = request.json['name']
        category = request.json['category']
        price=request.json['price']
        site_root = os.path.realpath(os.path.dirname(__file__))
        json_url = os.path.join(site_root, "test.json")

        # Open the JSON file and load the data into a Python dictionary
        with open(json_url, 'r') as f:
            data = json.load(f)
        print(type(name),type(category),type(price),data)
        data.append({'name':name,'category':category,'price':price})
        return jsonify(data)

if __name__ == '__main__':
    # Run the Flask app
    # debug=True allows for auto-reloading and easier debugging
    app.run(debug=True)
