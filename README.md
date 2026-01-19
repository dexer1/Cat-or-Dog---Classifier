# Cat or Dog Classifier

A simple Flask web app that classifies an uploaded image as **Cat** or **Dog** using a pretrained ResNet-18 model from `torchvision`.

## Features
- Upload an image in the browser
- Predicts Cat vs Dog with probability scores
- Shows a preview of the uploaded image

## Tech Stack
- Python
- Flask
- PyTorch / torchvision
- Pillow

## Project Structure
```
.
+- main.py
+- templates/
¦  L- index.html
L- static/
```

## Setup
1. Create and activate a virtual environment (optional but recommended)
2. Install dependencies
3. Run the app

```bash
pip install flask torch torchvision pillow
python main.py
```

Then open: `http://127.0.0.1:8000`

## Usage
1. Open the app in your browser
2. Upload an image
3. View the Cat/Dog prediction and probabilities

## Notes
- The model uses ImageNet categories and sums probabilities for labels that contain `cat` or `dog` (excluding `hotdog`).
- For production, turn off debug and consider a production server (e.g., gunicorn).

## License
Add a license if you plan to open source this project.
