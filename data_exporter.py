###DATA_EXPORTER###
import pandas as pd
import json
import os
import matplotlib.pyplot as plt

class DataExporter:
    def __init__(self, df: pd.DataFrame = None):
        """Initialize the class"""
        self.df = df    #Say what yo're using

    def set_dataframe(self, df: pd.DataFrame):
        """Set the dataframe the class is working on"""
        self.df = df
    
    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")    

    def export_to_json(self, filepath: str = "dataset_pulito.json", orient: str = "records", indent: int = 4):
        """Save df into a json file"""
        
        if self.df is None: #Safe check for no df loaded
            self.warn("Nessun DataFrame da esportare")
            return
    
        try:                                                                                                    
            
            json_str = self.df.to_json( #Create a json string
                orient=orient,  #Create a json structure, we'll use records for default (line 14)
                indent=indent,  #It makes the json str more "readable". Use parameter 4 (line 14)
                force_ascii=False   #Force ascii to false to not delete accented letters                                    
            )                                      
            
            with open(  #Open a file with open - use with to close automatically when out of the block without using "finally close"                
                filepath,   #Filepath ("dataset_pulito.json", line 14)
                "w",    #Using write mode
                encoding="utf-8"    #Using utf-8 to mantain accented letters
            ) as f: #Name in temporarily "f" (just inside the code)                              


                f.write(json_str)   #Write the string on this file
            
            print(f"\n Dataset esportato correttamente in JSON: {os.path.abspath(filepath)}")   #Return the absolute path of a given file name

        except Exception as e:  #Print the exception if occured
            self.warn(f"Errore durante l'esportazione in JSON: {e}")

    def export_to_txt(self, filepath: str = "dataset_pulito.txt"): 
        """Save df into a txt file"""
        
        if self.df is None: #Safe check for no df loaded                                            
            self.warn("Nessun DataFrame da esportare")
            return
        
        try:

            with open(  #Open a file with open - use with to close automatically when out of the block without using "finally close"                    
                filepath,   #Filepath ("dataset_pulito.txt", line 47)                                           
                "w",    #Using write mode
                encoding="utf-8"    #Using utf-8 to mantain accented letters                                   
            ) as f: #Name in temporarily "f" (just inside the code)

                f.write(self.df.to_string())    #Write the string on a txt file

            print(f"\n Dataset esportato in TXT: {os.path.abspath(filepath)}")  #Return the absolute path of a given filename
        
        except Exception as e:  #Print the exception if occured
            self.warn(f"Errore durante l'esportazione in TXT: {e}")

    def export_analysis_to_json(self, analysis_results: dict, filepath: str = "analisi.json", indent: int = 4):
        """Save an analysis (dictionary) into a json file"""

        if not analysis_results:    #Safe check
            self.warn("Nessun risultato di analisi da esportare.")
            return
            
        try:
            json_ready = {} #Create an empty dictionary
            
            for key, value in analysis_results.items(): #Check every key and value in the given dictionary                 
                if isinstance(value, (pd.DataFrame, pd.Series)):    #Check if there are dataframe or series types
                    json_ready[key] = value.to_dict()   #If the type is df or series, convert it to dictionary
                else:
                    json_ready[key] = value #If the type is "normal", take the value from the key
                
            with open(  #Use "with", so we'll not use finally: close at the end                
                filepath,   #Use the filepath = "analisi.json" (line 71)
                "w",    #User write mode
                encoding="utf-8"    #Use the utf-8 to mantain accented letters               
            ) as f: #Open it as f
                               
                json.dump(  #JSON = the library we delcared before. Dump  = write on a file    
                    json_ready, #The dictionary we created before
                    f,  #f is the file we opened before with "with"
                    indent = indent,    #Same parameter (4, lin 71) we gtave before. To make the file readable
                    ensure_ascii = False    #Need it to mantain accented letters                     
                )         
                
                print(f"\n Risultati esportati in JSON: {os.path.abspath(filepath)}")   #Return the absolute filepath of a given filename

        except Exception as e:  #Print the exception if occured
            self.warn(f"Errore durante l'esportazione in analisi: {e}")

    def save_plot(self, filename: str = "grafico.jpeg", format: str = "jpeg"):
        """Save the active graph (plt choose it automatically)"""

        try:
            plt.savefig(    #Use the matplotlib.pyplot function "savefig"                
                filename,   #Use the given filename or the default one
                format = format,    #Use the given format or the default one
                bbox_inches="tight" #Automatic adjustment of the graph margins                
            )
            
            print(f"\n File salvato come: {os.path.abspath(filename)}") #Print the absolute path of the file
        
        except Exception as e:  #Print the exception if occured
            self.warn(f"Errore durante il salvataggio del grafico: {e}")

    def save_figure(self, fig, filename: str = "grafico.jpeg", format: str = "jpeg"):
        """Save a plt figure (possibility to choose it manually)"""
        
        if fig is None:
            self.warn("Nessuna figura fornita")
            return
        
        try:
            fig.savefig(
                filename,
                format=format,
                bbox_inches="tight"
            )
            
            print(f"\nFigura salvata come {os.path.abspath(filename)}")

        except AttributeError:
            self.warn("La figura non è di tipo matplotlib. Impossibile salvare")

        except Exception as e:
            self.warn(f"Errore durante il salvataggio: {e}")