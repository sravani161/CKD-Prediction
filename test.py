import requests

url = "http://127.0.0.1:5001/predict"  # adjust port if needed

data = {
    "age": 45,
    "bp": 80,
    "sg": 1.02,
    "al": 1,
    "su": 0,
    "rbc": "normal",
    "pc": "normal",
    "pcc": "notpresent",
    "ba": "notpresent",
    "bgr": 121,
    "bu": 36,
    "sc": 1.8,
    "sod": 138,
    "pot": 4.5,
    "hemo": 11.2,
    "pcv": "44",
    "wc": "7800",
    "rc": "5.2",
    "htn": "yes",
    "dm": "yes",
    "cad": "no",
    "appet": "good",
    "pe": "no",
    "ane": "no"
}

response = requests.post(url, json=data)
resp_json = response.json()

ckd_status = "CKD Present" if resp_json["prediction"] == 1 else "CKD Not Present"

print("Status code:", response.status_code)
print("Raw response text:", response.text)
print("Interpretation:", ckd_status)

try:
    print("JSON:", response.json())
except Exception as e:
    print("Error decoding JSON:", e)
