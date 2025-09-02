import base64
import json
import asyncio
from pyppeteer import launch

async def scraper():
    
   jso = '''{
    "executionSteps": [
    {
        "step": 1,
        "description": "Read data from MongoDB",
        "sqlQuery": "db.providersAll.find()",
        "input": "providersAll collection in MongoDB",
        "output": "Data from providersAll collection",
        "color": "steelblue"
    },
    {
        "step": 2,
        "description": "Transform data using DataFrame API",
        "sqlQuery": "SELECT individualConsumerId, individualFirstNm, individualLastNm,... FROM providersAll",
        "input": "Data from providersAll collection",
        "output": "Transformed data",
        "color": "teal"
    },
    {
        "step": 3,
        "description": "Filter data using DataFrame API",
        "sqlQuery": "SELECT individualConsumerId, individualFirstNm, individualLastNm,... FROM providersAll WHERE individualConsumerId IN (list of IDs)",
        "input": "Transformed data",
        "output": "Filtered data",
        "color": "green"
    },
    {
        "step": 4,
        "description": "Map data using DataFrame API",
        "sqlQuery": "SELECT individualConsumerId, individualFirstNm, individualLastNm,... FROM providersAll WHERE individualConsumerId IN (list of IDs) AND individualFirstNm IS NOT NULL AND individualLastNm IS NOT NULL",
        "input": "Filtered data",
        "output": "Mapped data",
        "color": "red"
    },
    {
        "step": 5,
        "description": "Aggregate data using DataFrame API",
        "sqlQuery": "SELECT individualConsumerId, COUNT(*) AS count, SUM(individualFirstNm) AS sum_first_nm, SUM(individualLastNm) AS sum_last_nm,... FROM providersAll WHERE individualConsumerId IN (list of IDs) AND individualFirstNm IS NOT NULL AND individualLastNm IS NOT NULL GROUP BY individualConsumerId",
        "input": "Mapped data",
        "output": "Aggregated data"
    },
    {
        "step": 6,
        "description": "Load data into Hive",
        "sqlQuery": "INSERT INTO customer_details_2 VALUES ('loadedTime','startTime', 'prv/cust')",
        "input": "Aggregated data",
        "output": "Data loaded into customer_details_2 table in Hive"
    },
    {
        "step": 7,
        "description": "Store data in Hive",
        "sqlQuery": "INSERT INTO customer_details_1 SELECT * FROM customer_details_2",
        "input": "Data loaded into customer_details_2 table in Hive",
        "output": "Data stored in customer_details_1 table in Hive",
        "color": "purple"
    }]
    }'''
   encoded = base64.b64encode(jso.encode("ascii")).decode('ascii')
   # print(encoded)
   # launch the browser and a new page instance
   browser = await launch({"headless": False})
   page = await browser.newPage()

   # visit the target website
   await page.goto("http://localhost:8000/public/drawImage.html?json="+encoded)

   data = await page.evaluate('''() => {
      return document.querySelector('#myCanvas').toDataURL()
   }''')
   print(data)
   await browser.close()

asyncio.run(scraper())