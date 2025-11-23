from fastapi import FastAPI
import os
import uvicorn

app = FastAPI()

@app.get("/model/qualitative_system_dynamics_model")
def load_model():
    return {
        "model_data": {
            "stocks": ["Customer Satisfaction"],
            "flows": ["Support Quality"],
            "auxiliaries": ["Response Time"],
            "equations": {
                "Customer Satisfaction": "integral(Support Quality)"
            }
        }
    }

@app.get("/model/interpret_loops")
def extract_loops():
    return {
        "loop_data": [
            {
                "name": "Reinforcing Loop R1",
                "description": "Faster responses → higher satisfaction → more referrals"
            },
            {
                "name": "Balancing Loop B1",
                "description": "Increased workload → slower responses → lower satisfaction"
            }
        ]
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
