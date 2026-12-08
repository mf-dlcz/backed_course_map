"""

FIX THE RAINFALL REPORT:

Fix rainfall_shortfalls. 

It takes a dictionary that maps weather station names to rainfall totals in whole millimeters, plus 
a rainfall target in millimeters.

Use a for loop to visit each station name and look up its rainfall total. 

Return a new dictionary containing only the stations that fell below the target. 

Each value in the result should be the number of millimeters that station needed to reach the 
target, not the rainfall it recorded.

Leave out stations that met or exceeded the target. 

If no stations fell short, return an empty dictionary.

Do not change the input dictionary.

"""

def rainfall_shortfalls(rainfall_by_station, target):
    shortfalls = {}
    for station in rainfall_by_station:
        rainfall = rainfall_by_station[station]
        if rainfall < target:
            rainfall = target - rainfall
            shortfalls[station] = rainfall
    return shortfalls