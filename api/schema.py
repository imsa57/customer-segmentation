from pydantic import BaseModel, Field
from enum import Enum



class BinaryType(int,Enum):
    Yes = 1
    No = 0

class EducationType(str, Enum):
    Basic = "Basic"
    Graduation="Graduation"
    Master = "Master"
    Second_Cycle = "2n Cycle"
    PhD = "PhD"

class InputFeature(BaseModel):
    Income: float = Field(...,gt=0,examples=[58138.0, 46344.0, 71613.0],description="Yearly Income")

    Year_Birth: int = Field(..., examples=[1957, 1954, 1965])

    Response: BinaryType

    Education: EducationType

    Kidhome: int = Field(...,gte=0,examples=[0, 1, 2], description="Number of kids")
    Teenhome: int = Field(...,gte=0,examples=[0, 1, 2], description="Number of Teens")

    MntWines:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on Wine")
    MntFruits:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on fruits product")
    MntMeatProducts:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on meats product")
    MntFishProducts:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on fish product")
    MntSweetProducts:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on sweet product")
    MntGoldProds:int = Field(..., gte=0, examples=[635, 11, 426], description="Spent on gold product")

    NumDealsPurchases: int =Field(..., gte=0,examples = [3, 2, 1], description="Number of purchases made with a discount" )
    NumWebPurchases: int =Field(..., gte=0,examples = [3, 2, 1], description="Number of purchases made through the company's website" )
    NumCatalogPurchases: int =Field(..., gte=0,examples = [3, 2, 1], description="Number of purchases made using a catalog" )
    NumStorePurchases: int =Field(..., gte=0,examples = [3, 2, 1], description="Number of purchases made directly in physical stores" )
    NumWebVisitsMonth: int = Field(..., gt=0, examples=[7, 5, 4], description="Number of visits to the company's website in the last month")









