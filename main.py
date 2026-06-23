import pandas as pd
import pickle
from fastapi import FastAPI, Depends
from schema import CustomerCreate, CustomerRead, CustomerInput
from models import Customer, Base
from database import async_session, engine
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import AsyncSession
from pathlib import Path
import joblib



import os




path = Path(__file__).resolve().parent





@asynccontextmanager
async def lifespan(app: FastAPI):
  async with engine.begin() as conn:
    app.state.model = joblib.load(os.path.join(path, "logreg.joblib"))
    app.state.scaler = joblib.load(os.path.join(path, "scaler.pkl"))

    columns_path = os.path.join(path, "churn_columns6.pkl")

    with open(columns_path, 'rb') as f:
        # Load the data
        data = pickle.load(f)
        
        # If it's a pandas Index, convert it to a list before storing it in app.state
        if isinstance(data, pd.Index):
            app.state.columns = data.tolist()
        else:
            app.state.columns = data



  
    await conn.run_sync(Base.metadata.create_all)
    yield









app = FastAPI(lifespan=lifespan)


@app.post("/churn_prediction")
async def create_customer(input: CustomerInput, session: AsyncSession = Depends(async_session)):
  pass

  # get input data
  customer_dict = input.model_dump(mode='json')

  
  df = pd.DataFrame([customer_dict])
  print(df.values)
 
  # then dummmies

    
  encoded_df = pd.get_dummies(df)

  encoded_df = encoded_df.reindex(columns=app.state.columns, fill_value=0)

  encoded_df = encoded_df.astype(float)





  # scale data using scaler
  scaled = app.state.scaler.transform(encoded_df)

  print(scaled)


  # send data to model for pred
  pred = app.state.model.predict_proba(scaled)[:, 1]

  if pred[0] > 0.2:
    pred = "Yes"
  else:
    pred = "No"


  print('the prediction', pred)

  customer_result = CustomerRead(**customer_dict, churn_pred=pred)

  # add data an pred to database
  session.add(Customer(customer_result.model_dump(mode='json')))

  # return data



