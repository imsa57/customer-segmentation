import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import joblib
import os

from sklearn.pipeline import make_pipeline,Pipeline
from sklearn.impute import SimpleImputer
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer, StandardScaler, RobustScaler, MinMaxScaler,OrdinalEncoder
from .transformers import FeatureCreator
import mlflow
from mlflow.models import infer_signature
import dagshub

# mlflow server --backend-store-uri sqlite:///mlflow.db --port 7006


class TrainingPipeline():
    def __init__(self,n_clusters=3, random_state=42):
        self.random_state=random_state
        self.n_clusters = n_clusters
        self.required_columns = ["NumWebVisitsMonth","Income","Response","Year_Birth","Education","Kidhome","Teenhome","MntWines","MntFruits","MntMeatProducts","MntFishProducts","MntSweetProducts","MntGoldProds","NumDealsPurchases","NumWebPurchases","NumCatalogPurchases","NumStorePurchases"]

    def loading_data(self,data_url="customer_segmentation.csv")->pd.DataFrame:
        df = pd.read_csv(data_url)
        print("Data Loaded Successfully!")
        return df

    
    def checking_data(self,data_url)-> pd.DataFrame:
        df = self.loading_data(data_url)

        missing_columns = []

        for col in self.required_columns:
            if col in df.columns:
                continue
            else:
                missing_columns.append(col)

        if len(missing_columns) > 0:
            print(f"Columns are missing : {missing_columns}")
            return
        _df = df[self.required_columns]
        null_value = _df.isnull().sum().sum()
        duplicate_value = _df.duplicated().sum()
        if duplicate_value > 0:
            _df.drop_duplicates()
        print("Data Verification Passed")
        return _df  

    def build_pipeline(self):

        log1p_features = ["Total_purchase_count","web_share"]
        nrm_con_features = ["NumWebVisitsMonth","store_share","Income","wine_share","Age"]
        sqrt_features = ["meat_share","Total_spending","deal_ratio","catalog_share"]
        nochange_features=["isGraduated","Response"]
        ordinal_features=["newChild1"]

  
        log1p_pipeline = make_pipeline(
            FunctionTransformer(np.log1p, feature_names_out="one-to-one"),
            RobustScaler()
        )
        sqrt_pipeline = make_pipeline(
            FunctionTransformer(np.sqrt, feature_names_out="one-to-one"),
            RobustScaler()
        )
        ordinal_pipeline=make_pipeline(
            OrdinalEncoder(),
            MinMaxScaler()
        )
        normal_pipeline = make_pipeline(
            SimpleImputer(strategy="median"),
            RobustScaler()
        )

        preprocessor = ColumnTransformer(
            transformers=[
                ("log1p", log1p_pipeline, log1p_features),
                ("sqrt", sqrt_pipeline, sqrt_features),
                ("normal", normal_pipeline, nrm_con_features),
                ("ordinal", ordinal_pipeline, ordinal_features),
                ("passthrough", "passthrough", nochange_features),
            ],
            remainder="drop"
        )

        full_pipeline = Pipeline(steps=[
            ("feature_creator", FeatureCreator(current_year=2014)),
            ("preprocessor", preprocessor),
            ("clusterer", KMeans(n_clusters=self.n_clusters, random_state=self.random_state, n_init=10,init="k-means++"))
        ])
        print("Preprocessing Pipeline Building completed!")
        return full_pipeline

    def train(self, data_url="customer_segmentation.csv"):
        dagshub.init(repo_owner='imsa57', repo_name='customer-segmentation', mlflow=True)

        mlflow.set_tracking_uri("https://dagshub.com/imsa57/customer-segmentation.mlflow")
        # tracking_uri = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:7006")
        # mlflow.set_tracking_uri(tracking_uri)

        mlflow.set_experiment("Customer Segmenataion")
        df = self.checking_data(data_url)
        with mlflow.start_run(run_name="rf-baseline"):
            self.model = self.build_pipeline()
            cluster = self.model.fit_predict(df)
            signature = infer_signature(df,cluster)
            df["Cluster"] = cluster
            mlflow.sklearn.log_model(
                sk_model=self.model,
                name="model",
                signature=signature,
                serialization_format="skops",
                skops_trusted_types=["numpy.dtype", "model_scripts.transformers.FeatureCreator"]

            )

        os.makedirs('artifacts', exist_ok=True)
        joblib.dump(self.model, os.path.join('artifacts', 'model.pkl'))

        return df, self.model
    

# Usage Example:
if __name__ == "__main__":
    trainer = TrainingPipeline(n_clusters=3)
    clustered_df, trained_pipeline = trainer.train("data/customer_segmentation.csv")
    print(clustered_df["Cluster"].value_counts())
