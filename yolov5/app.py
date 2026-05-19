import yaml
from fastapi import FastAPI, File, UploadFile
from ultralytics import YOLO
from PIL import Image
import io
import uvicorn

app = FastAPI()

# 1. Load names from data.yaml automatically
def load_class_names(yaml_path):
    try:
        with open(yaml_path, 'r') as f:
            data = yaml.safe_load(f)
            return data.get('names', {})
    except Exception as e:
        print(f"⚠️ Could not load data.yaml: {e}")
        return {}

# Make sure the path to data.yaml is correct relative to this script
class_names = load_class_names("data.yaml")

try:
    model = YOLO("best (2).pt") 
    print("✅ YOLOv11m Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading YOLOv11m: {e}")

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        img = Image.open(io.BytesIO(contents))
        results = model(img, verbose=False) 

        detections = []
        for r in results:
            for box in r.boxes:
                class_id = int(box.cls)
                
                # Use the names we loaded from data.yaml
                # If class_id is 20, it looks up index 20 in your yaml list
                food_name = class_names.get(class_id, f"Unknown_{class_id}")

                detections.append({
                    "bbox": box.xyxy[0].tolist(),
                    "confidence": float(box.conf),
                    "class_id": class_id,
                    "food_name": food_name 
                })

        return {"success": True, "detections": detections}
    
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)