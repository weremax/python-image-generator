const express = require('express')
const bodyParser = require('body-parser')
const puppeteer = require('puppeteer')
const path = require('path')
const { exec } = require('child_process')

const app = express()
const port = 8900

app.use(function(req, res, next) {
    res.header("Access-Control-Allow-Origin", "*")
    res.header("Access-Control-Allow-Headers", "Origin, X-Requested-With, Content-Type, Accept")
    next()
})

app.use(bodyParser.urlencoded())
app.use(bodyParser.json())
app.use(express.static(path.join(__dirname, 'public')))

app.post('/drawImage', async (req, res) => {
    let json = JSON.stringify(req.body)
    function checkCorrectOrder(json) {
        let correctOrder = {}
        let x = json.length
        let i = 1

        for(let i = 0; i < x; i++) {
            let fame = i + 1
            json.forEach(element => {
                if (element.step === fame) {
                    correctOrder[i] = element
                }
            })
        }

        if (Object.keys(correctOrder).length === x && Object.keys(correctOrder).length < 8)
            return correctOrder
        else
            return 'JSON ERROR'
    }

    executionSteps = checkCorrectOrder(req.body['executionSteps'])
    if (executionSteps === 'JSON ERROR') {
        res.send({ image: executionSteps })
    } else {
        let json_encode = btoa(json)
        let base_url = 'http://localhost:8900'
        
        const browser = await puppeteer.launch()
        try {
            const [page] = await browser.pages()
            await page.goto(`${base_url}/drawImage.html?json=${json_encode}`)
            const data = await page.evaluate(() => {
                return document.querySelector('#myCanvas').toDataURL()
            })
            res.send({ image: data })
        } catch (err) { console.log(err) } finally {
            await browser.close()
        }
    }
})

app.listen(port, () => {
    console.log(`Example app listening on port ${port}`)
})