from carbon_intensity_functions import get_regions_for_carbon_intensity_intervals, low_intensity_window_duration

#Creating the lists for the test sample
regions = (["East England"]*4 + ["North Scotland"]*4 + ["South Wales"]*4 + ["West Midlands"]*4)
target = ["high", "very high"]
time = (["08:00", "08:30", "09:00", "09:30"]*4)
intensitiy_index = ['moderate', 'high', 'low', 'very high', 'high', 'high', 'low', 'moderate', 'low', 'very high', 'high', 'low', 'low', 'very low', 'moderate', 'moderate']

def test_high_regions_with_empty_list():
  assert get_regions_for_carbon_intensity_intervals([],[],["high"]) == []

def test_regions_with_moderate_intensity():
  assert get_regions_for_carbon_intensity_intervals(regions, intensitiy_index, ["moderate"]) == ["East England", "North Scotland", "West Midlands"]

def test_low_and_very_low_hours_per_region():
  assert low_intensity_window_duration(regions, intensitiy_index, time) == {"East England": 0.5, "North Scotland": 0.5, "South Wales": 1.0, "West Midlands": 1.0}

def test_low_hours_single_slot_is_half_an_hour():
  assert low_intensity_window_duration(["London"], ["low"], ["00:00"]) == {"London": 0.5}
