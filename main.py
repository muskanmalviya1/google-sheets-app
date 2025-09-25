from fastapi import FastAPI
from pydantic import BaseModel
from google.oauth2 import service_account
from googleapiclient.discovery import build
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SERVICE_ACCOUNT = 'key.json'
SCOPES=['https://www.googleapis.com/auth/spreadsheets']

creds = service_account.Credentials.from_service_account_file( SERVICE_ACCOUNT, scopes=SCOPES)
print(creds)
speardsheet_id = '1JykcAJAd0xGHfFrh6ZfNSdFYWLAml4uZ30MexQ6Do80'
service = build('sheets', 'v4', credentials=creds)
sheet = service.spreadsheets()

def read_sheet(Range):
    result = sheet.values().get(spreadsheetId=speardsheet_id, range=Range).execute()
    values = result.get('values', [])
    return values

def write_sheet(Range, values):
    result = sheet.values().update(spreadsheetId=speardsheet_id,range=Range,valueInputOption='RAW', body={"values": values}).execute()
    return result


class SheetData(BaseModel):
    Range: str
    values: list[list[str]]
    
class RowData(BaseModel):
    values: list[str] 

@app.get ("/read/whole")
def read_whole():
    data = read_sheet("Sheet1")
    return {"data": data}

@app.get("/read")
def read(Range: str):
    data = read_sheet(Range)
    return {"data": data}

@app.post("/write")
def write(sheet_data: SheetData):
    result = write_sheet(sheet_data.Range, sheet_data.values)
    return {"updatedCells": result.get('updatedCells')}

@app.post("/append")
def append(row:RowData):
    result = sheet.values().append( spreadsheetId=speardsheet_id, range="Sheet1", valueInputOption="RAW", insertDataOption="INSERT_ROWS",body={"values": [row.values]} ).execute()
    return {"updatedRange": result.get("updates", {}).get("updatedRange") ,"values": row.values}

@app.delete("/clear")
def clear(Range: str):
    result = sheet.values().clear(spreadsheetId=speardsheet_id, range=Range).execute()
    return {"clearedRange": result.get('clearedRange')}
