
import json
from urllib.parse import parse_qs

def convert_inr_to_usd(amt:float)->float:
    return {"USD":amt/94.5}



# THIS 'async def app(scope,recevie,send)'  shape IS  the ASGI formate uvicorn speaks.
async def app(scope,resive,send):
    if scope["type"]!="http":
        return                              # uvicorn also sends startup/shutdown events

    # read ?amount =... from the URL (it arrives as raw bytes)
    params = parse_qs(scope.get("query_string", b"").decode())
    amount = float(params["amount"][0])

    # the one real line -- convert
    result=convert_inr_to_usd(amount)

    # replay by hand: status +headers first,then the body
    body=json.dumps(result).encode()
    await send({
        "type":"http.response.start",
        "status":200,
        "header":[(b"content-type", b"application/json")],
    })
    await send({"type":"http.response.body","body":body})
    