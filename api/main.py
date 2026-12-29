from fastapi import FastAPI, HTTPException
import uvicorn
from typing import Dict
from api.schema import InputFeature
from model_scripts.predict import PredictionPipeline
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Customers Segmentation")

origins = [
    "http://localhost:3000",
    "https://your-frontend-domain.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # Maps to Access-Control-Allow-Origin
    # allow_origins=origins,          # Maps to Access-Control-Allow-Origin
    allow_credentials=True,         # Maps to Access-Control-Allow-Credentials
    allow_methods=["*"],            # Maps to Access-Control-Allow-Methods
    allow_headers=["*"],            # Maps to Access-Control-Allow-Headers
    expose_headers=["X-Request-ID"] # Maps to Access-Control-Expose-Headers
)


@app.get('/',tags=["Health"])
async def root() -> Dict[str, str]:
    return {"message": "Customer Segmentation API is Running..."}

@app.post('/predict',tags=["Prediction"])
async def prediction(request:InputFeature):
    payload = request.model_dump(mode="json")
    print(payload) 
    prediction = PredictionPipeline()
    result = prediction.predict(input_data=payload) 
    print(result)
    # cluster = int(result[0]) if hasattr(result, "__iter__") else int(result)
    return result


if __name__ == "__main__":
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0", 
        port=8000,
        reload = True,
        log_level = "info"
    ) 