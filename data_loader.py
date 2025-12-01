###DATA_LOADER###
import pandas as pd

class DataLoader:

    def __init__(self, filepath: str = "dataset.csv"):          #Initialize the class
        """Initialize the class with the filepath"""
        self.filepath = filepath                                #The filepath of this class is the 'str' filepath we wrote in the brackets
        self.df = None                                          #Declare a 'DataFrame' "variable" and set it to None, so it will be overwritten in the future
        
    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")
    
    def load_data(self, index_col = 0) -> pd.DataFrame: 
        """Load the dataset and convert it from csv to df"""

        if not self.filepath.lower().endswith(".csv"):
            self.warn("Impossibile caricare file diversi da .CSV")
            return None
        

        try:
            self.df = pd.read_csv(self.filepath, index_col = index_col) #Try to read the csv
            print("\nCaricamento andato a buon fine")             #Print the correct execution

        except FileNotFoundError:                               #Consider the exception
            self.warn(f"Impossibile trovare {self.filepath}")       #Print the exception

        except pd.errors.EmptyDataError:                        #Considere the exception
            self.warn (f"Il file {self.filepath} risulta vuoto")    #Print the exception

        except Exception as e:                                  #Consider all others exception as save it
            self.warn (f"Errore imprevisto: {e}")                   #Print the exception

        if self.df is not None and self.df.shape[0] > 100000:
            self.warn("File molto grande (>100000 righe)")

        return self.df

    def is_loaded (self) -> bool:
        """Check if df is loaded"""
        if self.df is not None:
            return True
        else:
            return False
    
    def show_head(self, n=5):
        """Show dataset's head"""
        if self.is_loaded():
            print(self.df.head(n))
        else:
            self.warn("Nessun dataset caricato")

    def get_df(self):
        """Return the loaded df"""
        return self.df

if __name__ == "__main__":                                      #If this program is opened stand-alone
    loader = DataLoader("dataset.csv")                          #Declare a loader, who's gonna instance the class
    df = loader.load_data()                                     #Use the load_data method we wrote before
    
    if loader.is_loaded():
        loader.show_head()
        