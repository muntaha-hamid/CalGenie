

# CalGenie: 🍎

CalGenie is a Final Year Project (FYP) designed to estimate nutritional information from a single image using **Computer Vision** and **Monocular Depth Estimation**. The system utilizes a microservices bridge to calculate the 3D volume of food items and map them to caloric density.

## 🏗️ System Architecture

The project is split into three core services to handle the processing load and separate concerns:

1.  **Backend (Node.js/Express):** The orchestrator. It manages the user database (PostgreSQL), handles API requests, and synchronizes data between AI services.
2.  **Detection Service (YOLOv11):** A Python FastAPI service that identifies food classes and provides precise 2D bounding boxes.
3.  **Depth Service (MiDaS):** A Python FastAPI service that generates relative depth maps to estimate the $Z$-axis (thickness) of food items.



## 🛠️ Tech Stack

* **Runtime:** Node.js, Python 3.10+
* **Frameworks:** Express.js, FastAPI, Prisma ORM
* **AI Models:** YOLOv11m (Ultralytics), MiDaS (Intel ISL)
* **Database:** PostgreSQL
* **Communication:** REST API (Axios / Node-Fetch)

---

## 🚀 Getting Started

### 1. Prerequisites
* Ensure you have **Python 3.10+** and **Node.js 18+** installed.
* **Crucial:** If you are on Windows and experience DLL blocking errors, move the project to a root directory (e.g., `C:\CalGenie`) to bypass OneDrive/Desktop security policies.

### 2. Python Services Setup (YOLO & Depth)
Repeat these steps inside both the `yolo_service` and `depth_service` directories:
```bash
# Navigate to the service folder
cd yolo_service # or depth_service

# Create and activate Virtual Environment
python -m venv venv
.\venv\Scripts\activate  # Windows

# Install dependencies
pip install fastapi uvicorn torch torchvision timm opencv-python Pillow numpy
```

### 3. Backend Setup
```bash
cd calgenie-backend
npm install
npx prisma generate
```

---

## 🏃 Running the Project

You must open **three separate terminals** to run the full pipeline:

| Terminal | Command | Port |
| :--- | :--- | :--- |
| **Terminal 1: YOLO** | `python -m uvicorn app:app --port 8000 --reload` | 8000 |
| **Terminal 2: MiDaS** | `python -m uvicorn main:app --port 8001 --reload` | 8001 |
| **Terminal 3: Node.js** | `npm start` | 5000 |

---

## 📡 API Usage

### Analyze Food Image
**Endpoint:** `POST /api/scan/analyze`  
**Payload:** `multipart/form-data`

| Key | Type | Description |
| :--- | :--- | :--- |
| `image` | File | The photo of the food. |
| `userId` | Text | Unique ID of the user for calibration data retrieval. |

**Success Response (Example):**
```json
{
    "success": true,
    "results": [
        {
            "foodClass": "udon noodle",
            "weightG": 245,
            "calories": 370,
            "volumeCm3": 350.2,
            "confidence": "76.07%"
        }
    ],
    "total_calories": 370
}
```

---

## 📏 Volumetric Logic
The system uses the **Pinhole Camera Model** to map 2D pixels to 3D space.
* **Area:** Derived from YOLO bounding boxes.
* **Depth:** Extracted from MiDaS depth map mean values.
* **Scaling:** Calibrated using a physical reference object (Credit Card) to determine the `focalLengthPx` and `pixelsPerMm`.



---
