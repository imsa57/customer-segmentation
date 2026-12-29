
import joblib
import os
from .train import TrainingPipeline
import pandas as pd


class PredictionPipeline:
    def __init__(self):
        self.required_columns= ["NumWebVisitsMonth","Income","Response","Year_Birth","Education","Kidhome","Teenhome","MntWines","MntFruits","MntMeatProducts","MntFishProducts","MntSweetProducts","MntGoldProds","NumDealsPurchases","NumWebPurchases","NumCatalogPurchases","NumStorePurchases"]

    def loading_model(self):
        model_path = os.path.join('artifacts', 'model.pkl')
        if not os.path.exists(model_path):
            trainer = TrainingPipeline(n_clusters=3)
            clustered_df, trained_pipeline = trainer.train("customer_segmentation.csv")


        model = joblib.load(model_path)
        return model


    def predict(self,input_data):

        input = {}
        for key in input_data.keys():
            input[key]= [input_data[key]]
        X = pd.DataFrame(input)
        print(X.head())
        model = self.loading_model()
        model_result = model.predict(X)
        result = self.interpratation(model_result)
        return result
        

    def interpratation(self,model_result):
        cluster = model_result[0]
        cluster_string = {0:"Premium Customer",1:"Basic Customer", 2:"Affordable Customer"}
        print(cluster_string[cluster])
        return {"Customer Type":cluster_string[cluster]}


    def final_result(self, model_result):
        print("final result",model_result )
        return model_result   