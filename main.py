from __future__ import annotations


import io 
from typing import Tuple

from flask import Flask, request, render_template
import base64
from PIL import Image
import torch
from torchvision import models
from torchvision.models import ResNet18_Weights

app = Flask(__name__)

_weights = ResNet18_Weights.DEFAULT
_model = models.resnet18(weights=_weights)
_model.eval()
_preprocess = _weights.transforms()
_categories = _weights.meta["categories"]


def _cat_dog_indices() -> Tuple[list[int], list[int]]:
    cat_idxs = []
    dog_idxs = []
    for i, name in enumerate(_categories):
        lname = name.lower()
        if "cat" in lname and "hotdog" not in lname:
            cat_idxs.append(i)
        if "dog" in lname and "hotdog" not in lname:
            dog_idxs.append(i)
    return cat_idxs, dog_idxs


_CAT_IDXS, _DOG_IDXS = _cat_dog_indices()






# HTML is now served from templates/index.html with static assets.



def _predict_cat_dog(image: Image.Image) -> Tuple[str, float, float]:
    img = image.convert("RGB")
    tensor = _preprocess(img).unsqueeze(0)
    with torch.no_grad():
        logits = _model(tensor)
        probs = torch.softmax(logits, dim=1).squeeze(0)

    cat_prob = float(probs[_CAT_IDXS].sum().item())
    dog_prob = float(probs[_DOG_IDXS].sum().item())

    label = "Cat" if cat_prob >= dog_prob else "Dog"
    return label, cat_prob * 100, dog_prob * 100


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    cat_prob = None
    dog_prob = None
    image_data = None

    if request.method == "POST":
        if "image" not in request.files:
            return "File not found"
        else:
            file = request.files["image"]
            data = file.read()
            if not data:
                return "No file selected"
            else:
                img = Image.open(io.BytesIO(data))
                label, cat_p, dog_p = _predict_cat_dog(img)
                result = label
                cat_prob = f"{cat_p:.4f}"
                dog_prob = f"{dog_p:.4f}"
                # prepare data URI for preview in template
                try:
                    b64 = base64.b64encode(data).decode("utf-8")
                    mimetype = file.mimetype or "image/jpeg"
                    image_data = f"data:{mimetype};base64,{b64}"
                except Exception:
                    image_data = None


    return render_template(
        "index.html",
        result=result,
        cat_prob=cat_prob,
        dog_prob=dog_prob,
        image_data=image_data,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)