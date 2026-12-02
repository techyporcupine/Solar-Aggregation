# Solar Data Aggregation

import requests
import json
from datetime import date, datetime, timedelta

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

todayDate = date.today().strftime("%Y-%m-%d") # today's date
exact_TS = datetime.now().strftime("%Y-%m-%d %H:%M")

def satcon():
    global totalDCPower
    satconPayload = {
        "binSize": 5,
        "context": "site",
        "start": todayDate,
        "end": todayDate,
        "sectionCode": -1,
        "query": None,
        "chartType": 15,
        "source": ["S45602"]
    }
    satconURL = 'https://pubdisplay.alsoenergy.com/api/view/chart?lastChanged=1900-01-01T00:00:00.000Z'
    satconRawJSON = json.dumps(satconPayload)
    satconHeaders = {"Content-Type": "application/json", "Referer": 'https://pubdisplay.alsoenergy.com/kiosk/18014398509527586?dashkey=2a5669734965572f4141773d3d&tag=8802171'}

    try:
        response = requests.post(satconURL, data=satconRawJSON, headers=satconHeaders, timeout=20) # send post request to alsoenergy
    except requests.exceptions.RequestException as e:
        print(f"Error grabbing Hartzler data: {e}")
        return

    print(response.json())

    satconInverterACData = response.json()['series'][1] # select the first list under 'series'
    satconInverterACOutput = satconInverterACData['dataBinned']
    satconInverterACOutputClean = [x for x in satconInverterACData['dataBinned'] if x is not None] # removes all entries with "None" in them
    satconCurrentACkW = satconInverterACOutputClean[-1]

    satconInverterDCData = response.json()['series'][0] # select the first list under 'series'
    satconInverterDCOutput = satconInverterDCData['dataBinned']
    satconInverterDCOutputClean = [x for x in satconInverterDCData['dataBinned'] if x is not None] # removes all entries with "None" in them
    satconCurrentDCkW = satconInverterDCOutputClean[-1]
    
    #print(satconInverterDCOutputClean)

    hours = [i * 5 / 60 for i in range(len(satconInverterACOutputClean))]

    fig, (ax1, ax2) = plt.subplots(1,2,figsize=(10,5),gridspec_kw={'width_ratios': [5, 1], 'wspace': 0.4})

    ax1.plot(hours, satconInverterACOutputClean, color='#0056B8') # use EMU colors
    ax1.set_xlabel("Hour of day")
    ax1.set_ylabel("Array AC output (kW)")
    ax1.set_xticks(range(0, 25, 2))
    ax1.set_yticks(range(0, 95, 5))

    ax2.bar([0],[satconCurrentACkW],color='#0056B8',width=0.5)
    ax2.set_yticks(range(0, 95, 5))
    ax2.set_ylabel("kW")
    ax2.set_xticks([0])
    ax2.set_xlim(-0.4, 0.4)
    ax2.set_xticklabels(["Current Production"])
    
    fig.text(
        0.91, 0.01,
        f"As of: {exact_TS}",
        ha="right",
        va="bottom",
        fontsize=6,
        color="gray"
    )

    plt.savefig("solar_plot.png", dpi=300, bbox_inches="tight", transparent = True)
    plt.show()

    #print("----Sadie Hartzler Library Solar----")
    #print("Producing since November 2010")
    #print("Latest data:")
    #print("- AC Wattage: " + str(satconCurrentACkW) + "kW")
    #print("- DC Wattage: " + str(satconCurrentDCkW) + "kW")

satcon()