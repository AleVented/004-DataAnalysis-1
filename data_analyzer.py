###DATA_ANALYZER###
import pandas as pd

class DataAnalyzer:

    def __init__(self, df: pd.DataFrame):
        """Initialize the analyzer with a pandas DataFrame"""
        self.df  = df

    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")    #Set a std for warning messages

    def check_columns (self, required : list) -> bool:
        """Check if required columns are present"""
        for col in required:    #Chck every column in the required ones
            if col not in self.df.columns:  #If there is not that column
                return False    #Return false
        return True #If every column is present, return true
                                  
    def get_description(self):
        """Return descriptive statistics for DataFrame columns"""
        if self.df is None:
            self.warn("Nessun dataset caricato. Impossibile fornire descrizione")   #Safe check
            return

        try:
            description = self.df.describe(include="all",   #Take the descriptive analysis;
                                            datetime_is_numeric=True)  #Datetime_is_numeric for Pandas 2.x
        
        except TypeError:
            description = self.df.describe(include="all"),   #Take the descriptive analysis; No datetime for pandas >2.0
        
        return description

    def get_missing_values(self):
        """Return the missing value count for each column"""
        if self.df is None:
            self.warn("Nessun dataset caricato. Impossibile fornire valori mancanti")   #Safe check
            return
        
        missing = self.df.isnull().sum()    #Sum all the null values for each column

        return missing

    def get_dtypes(self):
        """Return the data types for each column"""
        if self.df is None:
            self.warn("Nessun dataset caricato. Impossibile fornire tipi di dato")  #Safe check
            return

        dtypes = self.df.dtypes #Return all the dtypes for each column

        return dtypes

    def get_correlations(self):
        """Return the correlation matrix for numeric columns"""
        if self.df is None:
            self.warn("Nessun dataset caricato. Impossibile correlazioni")  #Safe check
            return
        
        correlations = self.df.corr(
            numeric_only=True   #Use only numeric columns
            ).round(2) #Use just two floating points

        return correlations

    def complete_analysis(self) -> dict:
        """Return a complete analysis of the dataset"""
        if self.df is None:
            self.warn("Nessun dataset caricato. Impossibile analisi completa")  #Safe check
            return

        description = self.get_description()    #Call the description method
        missing = self.get_missing_values()     #Call the missing values method
        dtypes = self.get_dtypes()              #Call the dtypes method
        correlations = self.get_correlations()  #Call the correlations method

        return{
            "description"   : description,
            "missing"       : missing,
            "dtypes"        : dtypes,
            "correlations"  : correlations
        }   #Return the results as a dictionary

    def get_mean_by_gender(self):
        """Return the mean of numeric columns for each gender"""
        if not self.check_columns(['Gender']):  #Safe check
            self.warn("Nessuna colonna gender trovata. Impossibile eseguire relativa analisi ")
            return
        
        mean_by_gender = self.df.groupby(   #Create a new df from the original one
            'Gender'    #Take the gender column
            ).mean( #Calculate the mean value for...
                numeric_only=True)  #...each numeric column                  
        return mean_by_gender

    def get_usage_by_gender(self):
        """Return the mean of 'app-type' column for each gender"""
        cols = ['Social_Media_Usage_Hours',
                'Productivity_App_Usage_Hours',
                'Gaming_App_Usage_Hours']
        
        if not self.check_columns(['Gender'] + cols):   #Safe check

            self.warn(f"Nessuna colonna Gender o {cols} trovata. Impossibile eseguire relativa analisi")
            return
        
        usage_by_gender = self.df.groupby(  #Create a new df from the original one
            'Gender')   #Take the gender column  
        [cols   #For each column that is inlcuded in "cols"...   
            ].mean()   #Calculate the mean value
        return usage_by_gender
        
    def get_top_locations (self):
        """Return the top 5 location with highest screen time"""
        if not self.check_columns(['Location', 'Daily_Screen_Time_Hours']): #Safe check
            self.warn("Nessuna colonna Location o Daily Screen Time Trovata. Impossibile eseguire relativa analisi") 
            return
        
        top_location = (self.df.groupby(    #Create a new df from the original one
            'Location'  #Take the location column...
            )['Daily_Screen_Time_Hours']    #...and the Daily Screen Time Hours column
        .mean()     #Calculate the mean values
        .sort_values(ascending=False)   #Sort in descending order
        .head(5)    #Take only the first five rows
        )                        
        return top_location

    def complete_aggregated_analysis(self) -> dict:
        """Return a complete aggregated analysis"""
        mean_by_gender  = self.get_mean_by_gender() #Call the mean by gender method     (first one)
        usage_by_gender = self.get_usage_by_gender()#Call the usage by gender method    (second one)
        top_locations   = self.get_top_locations()  #Call the top locations method      (third one)

        return{
            'mean_by_gender' : mean_by_gender,
            'usage_by_gender' : usage_by_gender,
            'top_locations' : top_locations
        }   #Return the results as a dictionary