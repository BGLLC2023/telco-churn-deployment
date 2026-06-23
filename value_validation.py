from enum import Enum



class Response(Enum):
    yes = "Yes"
    no = "No"


class SeniorCitizen(Enum):
    yes = 1
    no = 0

class Gender(Enum):
    male = 'Male'
    female = 'Female'


class InternetService(Enum):
    dsl = "DSL"
    fiber_optic = "Fiber optic"
    no = "No"

class Service(Enum):
    no = "No"
    yes = "Yes"
    none = 'No phone service'

class Contract(Enum):
    month_to_month = "Month-to-month"
    one_year = "One year"
    two_year = "Two year"

class PaymentMethod(Enum):
    electronic_check = "Electronic check"
    mailed_check = "Mailed check"
    bank_transfer = "Bank transfer (automatic)"
    credit_card = "Credit card (automatic)"
