
# FASTAPI
    # -FastAPI is a python web framwork using to ddevlop a bacaken api for the application 
        # not only for the websites also for the every application

#  The below code is completly offile and it will be exited after we run it

def inr_to_doller_converter(amt:float)->float:
    return {"USD ": amt/94.8}

print(inr_to_doller_converter(13500))

# Condition to make the abo0ve code to the online and accesable over the internet and it never exits
# RULE - ASGI Rule
# uvicorn library helps in validating ASGI rule

# other rules
# ========================

# - CGI  -process per request
# - WSGI -sync
# - ASGI -async



# ==============================================
# IMPORTANT rules to follow in FastAPI is 
# ==============================================
# Uvicorn Library helps to follow this 3 rules

    # 1. ASGI -Always On 
    # 2. Listen + Response in a formate
        # Formates are:
        #  formates:[REST,GraphQL,gRPC,SOAP,tRPC]
    # 3.Transport




# HTTP HAVE MANY VERSION 
# - HTTP/0.9
# - HTTP/1.0
# - HTTP/1.1
# - HTTP/2 -----current most of the program runs here
# - HTTP/3 - some new once are here


# METHODS OF HTTP PROTOCAL 
# -> GET 
# -> POST
# -> PUT
# -> PATCH
# -> DELETE
# -> HEAD
# -> OPTIONS
# -> QUERY

# STATUS CODE IN THE HTTP PROTOCAL
# 200 -- OK
# 201 -- CREATED
# 204 -- NO CONTENT
# 400 -- BAD REQUEST
# 401 -- UNAUTHORIZED
# 403 -- FORBIDDEN
# 404 -- NOT FOUND ERROR
# 422 -- UNPROCESSABLE 
# 429 -- TOO MANY REQUESTS
# 500 -- SERVER ERROR 

# REST= resources(URLs) + HTTP verbs + Status_Code ,carrued over HTTP. thats the whole deffination of REST 


# =============================================================================
# CONVERTING THE ABOVE  SMALL PROGRAM TO FOLLW THIS 3 RULES
# =============================================================================

import json
from urllib.parse import parse_qs

def convert_inr_to_usd(amt:float)->float:
    return {"USD":amt/94.5}



# THIS 'async def app(scope,recevie,send)'  shape IS  the ASGI formate uvicorn speaks.
async def app(scope,resive,send):
    if scope["type"]!="http":
        return                              # uvicorn also sends startup/shutdown events

    # read ?amount =... from the URL (it arrives as raw bytes)
    params = parse_qs(scope["query-string"].decode())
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
    await send({"type":"http.reponse.body","body":body})




# ==================================================================================
# SIMPLIFY- WE CAN SIMPLIFY USING THE FRAMEWORKS LIKE - FLASK , DJONGO  and FASTAPI
# ==================================================================================

from fastapi import FastAPI

app=FastAPI()

@app.get("/convert")
def convert_inr_to_usd(amt:float)->float:
    return {"USD":amt/94.5}




# WHAT IS API 
# Application programming interface. in on eline a doorway (a contract)-you send a request ,
#  you get a structure answer back- without ever seeing the messy kitchen behind it 


# Anatomy of a single API call 
# https://api.onepercentdeveloper.com/convert?amount=8900 

# 1 - schema -https:// ---> How to talk (secure HTTP)
# 2 - Host =api.onepercentdeveloper.com ---> which server to reach
# 3 - path /convert --> which resource or action you wanyt
# 4 - Query ?amount=8900. ==> The input you pass in(here, the rupees to convert). 


