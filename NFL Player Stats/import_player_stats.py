import nflreadpy as nfl
import pandas as pd 

year =2000

while year<=2025:
    stats=nfl.load_player_stats([year])    
    stats.write_csv("nfl_player_stats" + "_" + str(year)+".csv")
    year+=1
    
#stats.reset_index(drop=True, inplace=True)
    
stats_pks = ['season']
stats_csv_file = 'player_stats.csv'