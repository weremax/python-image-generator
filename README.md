## Image creator code

1. unzip image-generator.zip
2. cd into image-generator
3. npm install
4. node index.js or nodemon index.js
5. open ./public/test.html by right clicking and selecting Open with Live Server if installed.

### index.js
This is the server code. This when ran is currently using port 8900

Post with JSON to http://localhost:8900/drawImage will generate a Response with {
  "image": "{bas64code}"
}

### test.html
This is the manual html testing code. Open with Live Server opens with port 5500

### public
Storing the code and images.

### public/drawImage.html
This is the code that draws the imagery.

### public/background-new*.png
These are the images for the image to be drawn upon.

### python
python3 -m http.server
then run
python program

requires pyppeteer, json, asyncio, base64 and chromium