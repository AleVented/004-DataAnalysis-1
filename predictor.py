import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

class SimplePredictor:
    def __init__(self, df: pd.DataFrame):
        """Initialize the class with df, empty model and features"""
        self.df = df    #Use a clean dataframe
        self.model = None   #Set a model to None, we will train it
        self.features = [   #Define numeric feature to make predictions

            'Total_App_Usage_Hours',
            'Daily_Screen_Time_Hours',
            'Social_Media_Usage_Hours',
            'Gaming_App_Usage_Hours',
            'Productivity_App_Usage_Hours',
            'Number_of_Apps_Used'

        ]

    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")    

    def train(self, test_size=0.2, random_state=42):
        """Train the model"""

        if 'Age' not in self.df.columns:    #Safe check for the column "Age"
            self.warn("Impossibile addestrare il modello: colonna 'Age' mancante")
            return None

        X = self.df[self.features].select_dtypes(   #Select what we'll us to train the model
            include=[np.number]).fillna(    #We use linear regression, so we'll use numeric dtype only
                0)  #The df is already clean, so we do this to not crash (and how much variables do you want to lose? 2?)
        
        y = self.df['Age']  #This is what we want to predict

        X_train, X_test, y_train, y_test = train_test_split(    #Divide the df in two areas: train and test                             
            X,  #Input, what we us as a numeric feature
            y,  #Input, what we want to predict
            test_size=test_size,    #How big is the test area     
            random_state=random_state   #Randomize seed, need it to make te division reproducible            
        )

        self.model = LinearRegression() #Create a linear regression model
        self.model.fit(X_train, y_train)    #The model learns the train we made before between numeric features and age
        preds = self.model.predict(X_test)  #We use the trained model to predict the age. Preds will be an array with predicted ages

        return {

            "MAE" : float(mean_absolute_error(y_test, preds)),  #This is the mean absolute error (errore medio assoluto) between real and predicted age
            "R2" : float(r2_score(y_test, preds))   #This is how the model explain the correlation. 1= perfect, 0=null

        }
    
    def predict_age(self, sample: dict):
        """Take a dictionary from the user and using the trained model will predict the age"""

        if self.model is None:  #Safe check if trained model is empty
            self.warn("Modello non addestrato. Eseguire prima (train)")
            return None

        values = [] #Create an empty list of values                                        

        for k in self.features: #Check every feature in the user sample

            value = sample.get(k, 0)    #Take the value from every feature, if we have no value, take 0
            
            try:
                value = float(value)    #Try to turn it into float
            except:
                self.warn(f"Valore non valido per {k}: {value}")
            
            values.append(value)    #Insert it in the list

        x = np.array([values])  #Create an array from the list


        
        return float(
            self.model.predict( #Use the predict method
                x)[ #Using the x array we created at line 70 to make the prediction
                    0]) #Take the first value from the array - sklearn give you an array, also if we have just one number
    
