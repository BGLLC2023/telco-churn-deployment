from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, mapped_column

Base = declarative_base()


class Customer(Base):
    __tablename__ = 'customers'
    # the data will be loaded from a csv file and the customer_id will be generated automatically by the database, so we set autoincrement to True and primary_key to True
    customer_id: Mapped[int] = mapped_column(Integer, autoincrement=True, nullable=False, primary_key=True)
    # use enum for male or female
    gender: Mapped[str] = mapped_column(String(10), nullable=False)
    # use enum for yes or no, this will be mnormalized later
    SeniorCitizen: Mapped[int] = mapped_column(Integer, nullable=False)
    Partner: Mapped[str] = mapped_column(String(10), nullable=False)
    Dependents: Mapped[str] = mapped_column(String(10), nullable=False)
    tenure: Mapped[int] = mapped_column(Integer, nullable=False)
    PhoneService: Mapped[str] = mapped_column(String(10), nullable=False)
    MultipleLines: Mapped[str] = mapped_column(String(10), nullable=False)
    InternetService: Mapped[str] = mapped_column(String(20), nullable=False)
    OnlineSecurity: Mapped[str] = mapped_column(String(10), nullable=False)
    OnlineBackup: Mapped[str] = mapped_column(String(10), nullable=False)
    DeviceProtection: Mapped[str] = mapped_column(String(10), nullable=False)
    TechSupport: Mapped[str] = mapped_column(String(10), nullable=False)
    StreamingTV: Mapped[str] = mapped_column(String(10), nullable=False)
    StreamingMovies: Mapped[str] = mapped_column(String(10), nullable=False)
    Contract: Mapped[str] = mapped_column(String(20), nullable=False)
    PaperlessBilling: Mapped[str] = mapped_column(String(10), nullable=False)
    PaymentMethod: Mapped[str] = mapped_column(String(20), nullable=False)
    MonthlyCharges: Mapped[float] = mapped_column(nullable=False)
    TotalCharges: Mapped[float] = mapped_column(nullable=False)
    # when the model makes a prediction then we update this column with the prediction
    Churn_pred: Mapped[str] = mapped_column(String(10), nullable=False)
    # if 0 then yes else no










