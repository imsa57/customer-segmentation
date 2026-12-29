import  numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class FeatureCreator(BaseEstimator, TransformerMixin):

  def __init__(self,current_year=2014):
    self.current_year = current_year
   
  def fit (self, X, y=None):
    return self

  def transform(self, X):
    X = pd.DataFrame(X) if not isinstance(X, pd.DataFrame) else X
    X["Age"] = self.current_year - X["Year_Birth"]
    X["Age"] = X["Age"].clip(upper=70)
    X["Total_child"] = X['Kidhome'] + X["Teenhome"]
    X["newChild1"] = np.where(X["Total_child"]==0,"0",np.where(X["Total_child"]==1,"1","1+"))
    X["Education"] = X['Education'].replace("2n Cycle","Master")
    X["isGraduated"] = X["Education"].apply(lambda x: 0 if x=="Basic" else 1)
    X["Total_spending"] = X["MntWines"] + X["MntFruits"] + X["MntMeatProducts"] + X["MntFishProducts"] + X["MntSweetProducts"] + X["MntGoldProds"]
    X["Total_purchase_count"] = X["NumDealsPurchases"] + X["NumWebPurchases"] + X["NumCatalogPurchases"] + X["NumStorePurchases"]

    X['web_share'] = (X['NumWebPurchases'] / X['Total_purchase_count']).fillna(0)
    X['catalog_share'] = (X['NumCatalogPurchases'] / X['Total_purchase_count']).fillna(0)
    X['store_share'] = (X['NumStorePurchases'] / X['Total_purchase_count']).fillna(0)
    X['wine_share'] = (X['MntWines'] / X['Total_spending']).fillna(0)
    X['meat_share'] = (X['MntMeatProducts'] / X['Total_spending']).fillna(0)
    X['gold_share'] = (X['MntGoldProds'] / X['Total_spending']).fillna(0)

    other_food = X['MntFruits'] + X['MntFishProducts'] + X['MntSweetProducts']
    X['other_food_share'] = (other_food / X['Total_spending']).fillna(0)
    X['deal_ratio'] = (X['NumDealsPurchases'] / X['Total_purchase_count']).fillna(0)

    return X

  def get_feature_names_out(self, input_features=None):
    # Pipeline compatibility ke liye
        new_cols = [
            "Age", "isGraduated", "Total_child", "Total_spending", "Total_purchase_count",
            "web_share", "catalog_share", "store_share", "deal_ratio",
            "wine_share", "meat_share", "gold_share", "other_food_share"
        ]
        if input_features is not None:
            valid_new = [c for c in new_cols if c not in input_features]
            return np.asarray(list(input_features) + valid_new)
        return np.asarray(new_cols)  