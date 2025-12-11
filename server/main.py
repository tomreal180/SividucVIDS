import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

app.config.from_object(__name__)
CORS(app, resources={r"/*": {'origins':"*"}})

df = pd.read_excel("Data_BCH_Sividuc.xlsx", index_col=1)

df['City'] = df['City'].str.strip()
df['Major'] = df['Major'].str.strip()
df.loc[df['City']=='Munich', ['City']] = 'München'

def get_bar_chart(column):
    fig = px.bar(df, x =column,
        title=f"Distribution by {column}",
        color=column)
    
    fig.update_layout(
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)', # Transparent background
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Arial, sans-serif", size=14)
    )
    return json.loads(fig.to_json())

@app.route('/')
def home():
    return 'Hello'

@app.route('/api/stats/<column>', methods=['GET'])
def get_chart_data(column):
    if column not in df.columns:
        return jsonify({"error": "Column not found"}),404
    print(column)
    return jsonify(get_bar_chart(column))

if __name__=='__main__':
    app.run(debug=True)



