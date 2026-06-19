from pathlib import Path
import sys

PYDEPS = Path(__file__).with_name(".pydeps")
if PYDEPS.exists():
    sys.path.append(str(PYDEPS.resolve()))

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
)

if Path("spacex_launch_dash.csv").exists():
    spacex_df = pd.read_csv("spacex_launch_dash.csv")
else:
    spacex_df = pd.read_csv(DATA_URL)

min_payload = spacex_df["Payload Mass (kg)"].min()
max_payload = spacex_df["Payload Mass (kg)"].max()
site_options = [{"label": "All Sites", "value": "ALL"}] + [
    {"label": site, "value": site}
    for site in sorted(spacex_df["Launch Site"].unique())
]

app = Dash(__name__)
server = app.server

app.layout = html.Div(
    [
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#1f2937", "fontSize": 32},
        ),
        html.Div(
            [
                dcc.Dropdown(
                    id="site-dropdown",
                    options=site_options,
                    value="ALL",
                    placeholder="Select a Launch Site here",
                    searchable=True,
                    clearable=False,
                )
            ],
            style={"maxWidth": "820px", "margin": "0 auto 24px auto"},
        ),
        html.Div(
            dcc.Graph(id="success-pie-chart"),
            style={"maxWidth": "980px", "margin": "0 auto"},
        ),
        html.Div(
            [
                dcc.RangeSlider(
                    id="payload-slider",
                    min=0,
                    max=10000,
                    step=1000,
                    marks={i: f"{i}" for i in range(0, 10001, 2500)},
                    value=[min_payload, max_payload],
                    tooltip={"placement": "bottom", "always_visible": False},
                )
            ],
            style={"maxWidth": "860px", "margin": "28px auto 18px auto"},
        ),
        html.Div(
            dcc.Graph(id="success-payload-scatter-chart"),
            style={"maxWidth": "980px", "margin": "0 auto"},
        ),
    ],
    style={
        "fontFamily": "Arial, sans-serif",
        "backgroundColor": "#f8fafc",
        "minHeight": "100vh",
        "padding": "28px 18px",
    },
)


@app.callback(
    Output(component_id="success-pie-chart", component_property="figure"),
    Input(component_id="site-dropdown", component_property="value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL":
        fig = px.pie(
            spacex_df,
            values="class",
            names="Launch Site",
            title="Total Successful Launches by Site",
        )
    else:
        filtered_df = spacex_df[spacex_df["Launch Site"] == entered_site]
        fig = px.pie(
            filtered_df,
            names="class",
            title=f"Launch Outcomes for {entered_site}",
        )
        fig.update_traces(
            labels=["Failure", "Success"],
            textinfo="label+percent+value",
        )

    fig.update_layout(margin={"l": 20, "r": 20, "t": 60, "b": 20})
    return fig


@app.callback(
    Output(component_id="success-payload-scatter-chart", component_property="figure"),
    [
        Input(component_id="site-dropdown", component_property="value"),
        Input(component_id="payload-slider", component_property="value"),
    ],
)
def update_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    filtered_df = spacex_df[
        (spacex_df["Payload Mass (kg)"] >= low)
        & (spacex_df["Payload Mass (kg)"] <= high)
    ]

    title = "Correlation Between Payload and Success for All Sites"
    if entered_site != "ALL":
        filtered_df = filtered_df[filtered_df["Launch Site"] == entered_site]
        title = f"Correlation Between Payload and Success for {entered_site}"

    fig = px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Launch Site"],
        title=title,
    )
    fig.update_yaxes(
        tickmode="array",
        tickvals=[0, 1],
        ticktext=["Failure", "Success"],
        title="Launch Outcome",
    )
    fig.update_layout(margin={"l": 20, "r": 20, "t": 60, "b": 20})
    return fig


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
