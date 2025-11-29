#DATA_VISUALIZER###
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class DataVisualizer:

    def __init__(self, df: pd.DataFrame):
        """Intialize the visualizer with a Pandas DataFrame"""
        self.df = df
        sns.set_theme(style="whitegrid")    #Set defaullt theme for seaborn

    def warn(self, message: str):
        """Print a formatted warning message"""
        print(f"\nWARNING: {message}")

    def check_columns (self, required : list) -> bool:
        """Check if required columns are present"""
        for col in required:    #Chck every column in the required ones
            if col not in self.df.columns:  #If there is not that column
                return False    #Return false
        return True #If every column is present, return true

    def check_column_dtype(self, required : list):
        """Check if required columns have numeric dtype"""
        for col in required:    #Chck every column in the required ones
            if not pd.api.types.is_numeric_dtype(self.df[col]): #If that column has not numeric dtype
                return False    #Return false
        return True #If every column has numeric dtype, return true

    def format_label(self, text: str) -> str:
        """Replace underscores with spaces"""
        return text.replace("_", " ").title()    

    def plot_distribution(self, column_name: str, show=True):
        """Create an histogram froma given column name and dataset"""
        if not self.check_columns([column_name]):
            self.warn(f"Colonna {column_name} assente") #Safe check
            return
        
        if not self.check_column_dtype([column_name]):
            self.warn(f"Tipo dato in {column_name} non numerico")   #Safe check
            return
        
        clean_column_name = self.format_label(column_name)  #Clean underscores

        plt.figure(figsize=(8, 5))  #Create a figure
        plt.hist(   #Create an histogram
            self.df[column_name].dropna(),  #Use column data, excludes emtpy cells
            bins = 20,  #Number of classes in histogram. Higher number, tighter bars
            color = 'skyblue',  #Bar color
            edgecolor = 'black')    #Bar borders color
        plt.title(f"Distribuzione di {clean_column_name}")  #Graph title with clean name
        plt.xlabel(clean_column_name)   #Name of x label
        plt.ylabel("Frequenza") #Name of y label
        plt.grid(   #Set the grid parameters
            axis = 'y', #Show grid only on y label 
            alpha = 0.3)    #Set grid opacity   
        plt.tight_layout()  #Define margins
            
        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph
        return fig  #Return the figure
            
    def plot_correlation_matrix (self, correlations: pd.DataFrame, show=True):
        """Show the correlation matrix calculated in the analyzer"""
        if correlations.empty:
            self.warn(" Non ci sono colonne numeriche per visualizzare correlazioni")   #Safe check            
            return
        
        plt.figure(figsize=(8, 5))  #Create a figure
        sns.heatmap(    #Create a heatmap
            correlations,   #Correlation matrix to visualize
            annot=True, #Write numeric values into cells
            cmap='coolwarm',    #Color scale: red = negative, blue = positive     
            fmt=".2f")  #Use 2 floating points    
        plt.title("Matrice di correlazione")    #Graph title
        plt.tight_layout()  #Define margins

        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph     
        return fig  #Return the figure

    def plot_missing_values (self, missing_counts: pd.Series, show=True):
        """Show the missing cells calculated in the analyzer"""
        if missing_counts.empty:
            self.warn(" Non ci sono celle vuote o valori mancanti nel dataset") #Safe check                        
            return
        
        plt.figure(figsize=(8, 5))  #Create a figure
        missing_counts.plot(    #Create a graph
            kind='bar', #Graph type: vertical bars 
            color='orange', #Bars color 
            edgecolor='black')  #Bars borders color  
        plt.title("Valori mancanti per colonna")    #Graph title
        plt.ylabel("Numero di celle mancanti")  #Name of y label
        plt.xticks( #Define strings on x label
            rotation = 45,  #Rotate strings by 45° 
            ha='right') #Horizontal Alignment: align strings on the right
        plt.tight_layout()  #Define margins

        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph    
        return fig  #Return the figure

    def plot_gender_comparison(self, mean_by_gender: pd.DataFrame, show=True):
        """Show the mean by gender calculated in the analyzer (for both method)"""
        if mean_by_gender.empty:
            self.warn("Non ci sono dati da visualizzare")   #Safe check
            return

        plt.figure(figsize=(8, 5))  #Create a figure
        mean_by_gender.plot(    #Create a graph
            kind='bar') #Graph type: vertical bars 
        plt.title("Media numerica per genere")  #Graph title
        plt.ylabel("Valore medio")  #Name of y label
        plt.xticks( #Define strings on x label
            rotation=0) #Rotate strings by 0° 
        plt.legend( #Define the legend
            bbox_to_anchor=(1.05,   #Legend will be 5% out of the graph (from the right side) 
                            1), #Legend will be at the same height of the graph
            loc='upper left')   #Legend anchor point  
        plt.tight_layout()  #Define margins

        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph 
        return fig  #Return the figure

    def plot_top_location (self, top_location: pd.Series, show=True):
        """Show the location with highest mean value calculated in the analyzer"""
        if top_location.empty:
            self.warn("Non ci sono dati da visualizzare")   #Safe check
            return

        plt.figure(figsize=(8, 5))  #Create a figure
        sns.barplot(    #Create a bar plot
            x=top_location.values,  #Numeric values of bars
            y=top_location.index,   #String index (name of the cities) 
            palette ="Blues_r") #Color scale: from lighter to darker (used "R" for reverse)
        plt.title("Top 5 luoghi per screen time")   #Graph title
        plt.xlabel("Tempo medio giornaliero in ore")    #Name of x label
        plt.ylabel("Luogo") #Name of y label
        plt.tight_layout()  #Define margins

        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph 
        return fig  #Return the figure

    def plot_scatter(self, col_x : str, col_y : str, show=True):
        """Show the relation between two numeric columns"""
        if not self.check_columns([col_x, col_y]):
            self.warn(f"Almeno una delle due colonne è assente")    #Safe check
            return

        if  not self.check_column_dtype([col_x, col_y]):
            self.warn(f"Entrambe le colonne devono essere numeriche")   #Safe check
            return

        clean_col_x = self.format_label(col_x)  #Clean name
        clean_col_y = self.format_label(col_y)  #Clean name

        plt.figure(figsize=(8, 5))  #Create a figure
        sns.scatterplot(    #Create a scatterplot
            x=self.df[col_x],   #X coordinates 
            y=self.df[col_y])   #Y coordinates
        plt.title(f"Relazione tra {clean_col_x} e {clean_col_y}")   #Graph title with clean names
        plt.xlabel(clean_col_x) #Name of x label with clean name
        plt.ylabel(clean_col_y) #name of y label with clean name
        plt.grid(   #Define grid
            axis="both",    #Show on both axes
            alpha=0.3)  #Set grid opacity
        plt.tight_layout()  #Define margins

        fig = plt.gcf() #Save last figure
        if show: plt.show() #If show is active, show the graph
        return fig  #Return the figure
            

