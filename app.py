from dash import Dash, dcc, html, Input, Output, State
import plotly.express as px
import pandas as pd

stocks_df = pd.read_csv("StockData.csv").dropna()
app = Dash(__name__)

colors = px.colors.qualitative.Plotly
companies = stocks_df['Company'].unique()
color_map = {company:colors[i % len(colors)] for i, company in enumerate(companies)}

app.layout = html.Div(className="parent", children=[

    html.H1("Stock Market Analysis Dashboard", style={'textAlign':'center'}),

    html.Div(className="filtering", children=[
        html.Label("Select Month: "),
        dcc.Dropdown(
                id='day_dropdown_comp',
                options=stocks_df['Month'].unique(),
                value=stocks_df['Month'].unique()[0],
                clearable=False,
                style={"width": "30%"}
            ),
        html.Label("Select Stock Price Metric: "),
        dcc.RadioItems(
            id="radio_id",
            options=["High","Low","Open","Close"],
            value="High",
            inline=True
        ),
        html.Button("Update Charts", id="update_button", n_clicks=0)

    ]),

    html.Div(className="graphs", children=[
        html.Div(className="graph1", children=[
            dcc.Graph(id="bar_plot_comp")
        ]),
        html.Div(className="graph2", children=[
            dcc.Graph(id="box_plot_comp")
        ]),
    ]),

    
])

@app.callback(
    Output('bar_plot_comp', 'figure'),
    Output('box_plot_comp','figure'),
    Input('update_button', 'n_clicks'),
    State('radio_id','value'),
    State('day_dropdown_comp','value')
)
def update_total_bill_vs_tip_chart(n_clicks, selected_metric, selected_month):
    filtered_df = stocks_df[stocks_df['Month'] == selected_month]
    avg_stock_price = filtered_df.groupby('Company')[selected_metric].mean().reset_index()

    bar_fig = px.bar(avg_stock_price, x = 'Company', y = selected_metric, 
                     title=f"Average {selected_metric} Price by Company", template="simple_white",
                     color='Company', color_discrete_map=color_map)
    box_fig = px.box(filtered_df, x = 'Company', y = selected_metric, 
                     title=f"Stock {selected_metric} Price Distribution", template="simple_white",
                     color='Company', color_discrete_map=color_map)

    return bar_fig, box_fig

if __name__ == '__main__':
    app.run(debug=True)
