###DATA_CLEANER###
import pandas as pd

class DataCleaner:

    def __init__(self, df: pd.DataFrame = None):        #Automatic execution when this class is called
        self.df = df                                    #We define the dataframe to work on

    def set_dataframe(self, df: pd.DataFrame) -> None:  #Use this to change the dataframe
        self.df = df                                    #Define again the dataframe to work on. We need it to not declare a new object wit DataCleaner class type

    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")    

    def clean_data_types(self) -> pd.DataFrame:
        #This function convert the "object" dtype in a standard value. It will be actually used just for "string"
            
        if self.df is None:
                
            self.warn("Nessun DataFrame da pulire. Caricare i dati prima")
            return
            
        df_clean = self.df.copy()                                   #Copy the dataframe to not modify the original one

        for col in df_clean.columns:                                #Check all the columns with for cycle

            if df_clean[col].dtype == "object":                     #If we find an "object"

                try:
                    df_clean[col] = pd.to_numeric(df_clean[col])    #Try to convert in numeric dtype
                    continue                                        #Skip the iteration
                except ValueError:                                  #Check the ValueError as an exception
                    pass                                            #Fill the instruction

                try:
                    df_clean[col] = pd.to_datetime(df_clean[col])   #Try to convert in datetime type
                    continue                                        #Skip the iteration
                except ValueError:                                  #Check the ValueError as an exception
                    pass                                            #Fill the instruction

                df_clean[col] = df_clean[col].astype("string")      #Force the conversion to "string". 
                                                                        #We won't use "str" because python won't understand None and NaN values. Just to be aligned with the project

        print("Tipi di dato corretti automaticamente")
        print(df_clean.dtypes)

        return df_clean

    def fill_missing_values(self) -> pd.DataFrame:
        #This function fills the empty cells in two ways: with the median value for numeric dtypes and with "Unknown" for textual dypes (just "string")

        if self.df is None:
            
            self.warn("Nessun DataFrame da pulire. Caricare i dati prima")
            return

        df_clean = self.df.copy()                               #Copy the dataframe to not modify the original one

        for col in df_clean.columns:                            #Check all the columns with for cycle
    
            if df_clean[col].dtype in ['float64', 'int64']:     #Stop if the dtype of the columns is numeric

                mediana = df_clean[col].median()                #Calculate the median value for the column
                df_clean[col].fillna(mediana, inplace = True)   #Fill the empty cell with the median value

            else:

                df_clean[col].fillna('Unknown', inplace = True) #Fill the empty cell with "Unknown"

        return df_clean

    def remove_duplicates(self, id_col: str = "User_ID") -> pd.DataFrame:
        #This function deletes duplicated rows. It uses the "User_ID" value. This because we previously used "index_col=0" because we already have an ID column.

        if self.df is None:
            
            self.warn("Nessun DataFrame da pulire. Caricare i dati prima")
            return
        
        df_clean = self.df.copy()                                                               #Copy the dataframe to not modify the original one
        before = len(df_clean)                                                                  
        
        if id_col in df_clean.columns:
            df_clean = df_clean.drop_duplicates(subset=id_col, keep="first")                        #Delete the duplicates, but keep the first one
        else:
            df_clean = df_clean.drop_duplicates(keep="first")
        
        after = len(df_clean)
        
        print(f"\n Rimozione dei duplicati su '{id_col}' : {before - after} righe eliminate")   #Check how many duplicates were deleted
        return df_clean

    def remove_negatives_values(self) -> pd.DataFrame:
        #This function will be used to remove negative values. It's a fixed function, so it won't make exception for datas where neg values are allowed

        if self.df is None:
            
            self.warn("Nessun DataFrame da pulire. Caricare i dati prima")
            return

        df_clean = self.df.copy()                                                       #Copy the dataframe to not modify the original one
        numeric_cols = df_clean.select_dtypes(include=['number']).columns               #Check the columns with numeric dtypes
        
        before = len(df_clean)
        df_clean = df_clean[(df_clean[numeric_cols] >= 0).all(axis=1)]                  #Clean all the rows with numeric empty values
        after = len(df_clean)
        
        print(f"\n Rimozione dei valori negativi: {before - after} righe eliminate")    #Print the number of deleted rows
        return df_clean

    def remove_unknown_values(self) -> pd.DataFrame:
        #This function is useful just because we filled the empty cells with "Unknown". We could delete them previously

        if self.df is None:
            
            self.warn("Nessun DataFrame da pulire. Caricare i dati prima")
            return

        df_clean = self.df.copy()                                                                       #Copy the dataframe to not modify the original one
        textual_cols = df_clean.select_dtypes(include=['string']).columns                               #Check the columns with textual dtypes (just string)

        before = len(df_clean)
        df_clean = df_clean[(df_clean[textual_cols] != 'Unknown').all(axis=1)]                          #Clean all the rows with "Unknown" value
        after = len(df_clean)

        print (f"\n Rimozione dei valori testuali non conosciuti: {before - after} righe eliminate")    #Print the number of deleted rows
        return df_clean
    
    def full_clean(self, id_col: str = 'User_ID'):
        #This function will call the others and make a full automatic clean
        
        if self.df is None:
            
            self.warn("\nNessun dataset caricato, impossibile eseguire la pulizia")
            return
        
        print("\n INIZIO PULIZIA COMPLETA DEI DATI")

        df_clean = self.df.copy() 
        before = len(df_clean)

        df_clean = self.clean_data_types()          #First call
        self.set_dataframe(df_clean)                #Save the clean df on intern memory

        df_clean = self.fill_missing_values()       #Second call
        self.set_dataframe(df_clean)                #Save the clean df on intern memory

        df_clean = self.remove_duplicates()         #Third call
        self.set_dataframe(df_clean)                #Save the clean df on intern memory

        df_clean = self.remove_negatives_values()   #Fourth call
        self.set_dataframe(df_clean)                #Save the clean df on intern memory

        df_clean = self.remove_unknown_values()     #Fifth call
        self.set_dataframe(df_clean)                #Save the clean df on intern memory

        print ("\n PULIZIA COMPLETA DEI DATI TERMINATA")

        after = len(df_clean)

        print(f"\n TOTALE RIGHE ELIMINATA: {before - after}")

        return df_clean

    def summary(self):
        """Get a little report about the df"""

        if self.df is None:
            self.warn("Nessun dataset disponibile")
            return
        
        print(f"\nShape: {self.df.shape}")
        print("\nTipi di dato:")
        print(self.df.dtypes)
        print("\nValori null per colonna:")
        print(self.df.isna().sum()) #Check which datas are empty and sum them

