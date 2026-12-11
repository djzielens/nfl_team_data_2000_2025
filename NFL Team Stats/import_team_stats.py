import nflreadpy as nfl
import pandas as pd 

year =2000

while year<=2025:
    team_stats=nfl.load_team_stats([year])    
    team_stats.write_csv("nfl_team_stats" + "_" + str(year)+".csv")
    year+=1
    
#stats.reset_index(drop=True, inplace=True)
    
stats_pks = ['season']
stats_csv_file = 'team_stats.csv'
