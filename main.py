from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel,validator
from typing import Dict
from datetime import datetime

app = FastAPI()

class VendorCreate(BaseModel):
    vendor_name:str
    market_location:str
    phone_number:str
    
    @validator("phone_number")
    def validate_phone_number(cls,number):
        if not number.isdigit():
            raise ValueError("Phone number must only contain digits")
        if len(number) != 11:
            raise ValueError("Phone number must be exactly 11 digits")
        return number

class Vendor(VendorCreate):
    vendor_id:int
    created_at:datetime

class Database():
    def __init__(self):
        self._vendors:Dict[int,Vendor] = {}
        self.vendor_id = 1
    def add_vendor(self,vendor:Vendor):
        self._vendors[self.vendor_id] = vendor
        self.vendor_id += 1
    def get_all_vendors(self):
        return list(self._vendors.values())
    def get_a_vendor(self,vendor_id:int):
        if vendor_id in self._vendors:
            return self._vendors[vendor_id]

db = Database()



@app.get("/")
def index():
    return {
        "message":"Welcome To Market Produce, Jos,Nigeria"
    }
@app.post("/vendors",status_code=status.HTTP_201_CREATED)
def create_vendor(vendor:VendorCreate):
    vendor.vendor_name=vendor.vendor_name.strip()
    vendor.market_location=vendor.market_location.strip()
    vendor.phone_number=vendor.phone_number.strip()

    if not vendor.vendor_name or not vendor.market_location or not vendor.phone_number:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,detail="All fields are required")
   
    for _,value in db._vendors.items():
        if vendor.phone_number == value.phone_number:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Vendor already exist")


    new_vendor = Vendor(
        vendor_name = vendor.vendor_name,
        market_location = vendor.market_location,
        phone_number = vendor.phone_number,
        vendor_id = db.vendor_id,
        created_at = datetime.utcnow()
    )


    db.add_vendor(vendor=new_vendor)
    
    return {
        "success":True,
        "data":new_vendor,
        "message":"vendor created successfully"
    }
    
@app.get("/vendors")
def get_vendors():
    vendors = db.get_all_vendors()
    return {
        "success":True,
        "data": vendors,
        "message":"vendors retrieved successfully"
    }

@app.get("/vendors/{vendor_id}")
def get_a_vendor(vendor_id:int):
    if not vendor_id:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,detail="All fields are required")
 

    if vendor_id not in db._vendors:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Vendor not found")

    vendor = db.get_a_vendor(vendor_id)
    return {
        "success":True,
        "data":vendor,
        "message":"vendor retrieved successfully"
    }

