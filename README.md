# Essex-MA719-7-AU-project
Final project for MA719-7-AU module: A small data analysis.

A small data analysis with data from the GB Carbon Intensity API: https://carbonintensity.org.uk/

The analysis answers the question: "On 12 December 2026, which GB electric regions are forecast to reach "high" or "very high" carbon intensity at some point, and for how many hours that day are those same regions at "low" or "very low"?"

## What is in here?

<li><b>MA719_7_AU_project.ipynb:</b> Main notebook containing the data fetch, exploration, cleaning, analysis, testing and chart. </li>
<li><b>carbon_intensity.json:</b> Saved JSON file with the raw data fetched from the Carbon Intensity API. </li>
<li><b>carbon_intensity_functions.py:</b> Two functions I created for the analysis. Created and used in the main notebook. </li>
<li><b>test_functions.py:</b> Pytests tests for those functions. </li>


## Main finding
There are 9 regions that have at least one "high" or "very high" carbon intensity index forcasted on 12 December 2026. Those regions are Yorkshire, South Wales, West Midlands, East Midlands, East England, South West England, South England, London and South East England.

Only 4 of those regions also have hours with "low" or "very low" carbon intensity index. The number of low carbon intensity emissions for these four regions are 5.5 hours for Yorkshire, 4.5 hours for West Midlands, 1 hour for East Midlands and 3.5 hours for East England. 
