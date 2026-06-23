from pydantic import BaseModel, Field
from value_validation import Response,SeniorCitizen, Gender, InternetService, Service, Contract, PaymentMethod

from typing import Literal




class CustomerInput(BaseModel):
  gender: Gender
  SeniorCitizen: SeniorCitizen
  Partner: Response
  Dependents: Response
  tenure: int
  PhoneService: Response
  MultipleLines: Service
  InternetService: InternetService
  OnlineSecurity: Service
  OnlineBackup: Service
  DeviceProtection: Service
  TechSupport: Service
  StreamingTV: Service
  StreamingMovies: Service
  Contract: Contract
  PaperlessBilling: Response
  PaymentMethod: PaymentMethod
  MonthlyCharges: float
  TotalCharges: float


class CustomerCreate(CustomerInput):
  
  churn_pred: Literal["Yes", "No"]# this will return yes if 1 and 0 if no 


class CustomerRead(CustomerCreate):
    pass


  


