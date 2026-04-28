from fastapi import FastAPI
import json
from jd_parser import parse_jd
from matcher import match_score
from interest_agent import simulate_interest
from pydantic import BaseModel

app = FastAPI()

# -------- FINAL SCORE --------
def final_score(m, i):
    return 0.7*m + 0.3*i

# -------- REQUEST MODEL --------
class JDRequest(BaseModel):
    jd: str

# -------- API --------
@app.post("/analyze")
def analyze(request: JDRequest):

    try:
        jd_text = request.jd
        print("Received JD:", jd_text)

        # -------- PARSE JD --------
        try:
            jd_data = parse_jd(jd_text)
            print("Parsed JD:", jd_data)
        except Exception as e:
            print("JD Parsing Error:", e)

        # -------- LOAD CANDIDATES --------
        with open("candidates.json") as f:
            candidates = json.load(f)

        results = []

        # -------- PROCESS EACH CANDIDATE --------
        for c in candidates:
            try:
                print("Processing:", c["name"])

                m = match_score(c, jd_data)

                try:
                    i = simulate_interest(c, jd_data["role"])
                except Exception as e:
                    print("Interest Error:", e)
                    i = 50  # fallback score

                final = final_score(m, i)

                results.append({
                    "name": c["name"],
                    "match_score": m,
                    "interest_score": i,
                    "final_score": final
                })

            except Exception as e:
                print("Candidate Error:", e)
                continue

        # -------- SORT --------
        results = sorted(results, key=lambda x: x["final_score"], reverse=True)

# 🔥 ALWAYS RETURN LIST
        return {
           "results": results
        }

    except Exception as e:
        print("GLOBAL ERROR:", e)
        return {"error": "Something went wrong in backend"}