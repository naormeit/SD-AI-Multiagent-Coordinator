from fastapi import FastAPI

app = FastAPI()

@app.get("/model/qualitative_system_dynamics_model")
def load_model():
    return {
        "model_data": {
            "stocks": ["Customer Satisfaction"],
            "flows": ["Support Quality"],
            "auxiliaries": ["Response Time"],
            "equations": {"Customer Satisfaction": "integral(Support Quality)"}
        }
    }

@app.get("/model/interpret_loops")
def extract_loops():
    return {
        "loop_data": [
            {"name": "Reinforcing Loop R1", "description": "Faster responses → higher satisfaction → more referrals"},
            {"name": "Balancing Loop B1", "description": "Increased workload → slower responses → lower satisfaction"}
        ]
    }
