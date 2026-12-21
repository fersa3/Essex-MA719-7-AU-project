def get_regions_for_carbon_intensity_intervals(shortname, index, target):
    """
    Args:
      shortname (list): Names of the regions.
      index (list): Carbon intensity index.
      target (list or str): The carbon intensity indexes to be matched.
    Returns:
      list: The shortnames of the GSP regions with at least one
    carbon intensity index timestamp that matches the target.
    """
    matching_intensity_regions_dict = {}

    for reg, i in zip(shortname, index):
        if i in target:
          matching_intensity_regions_dict[reg] = i

    return list(matching_intensity_regions_dict.keys())


def low_intensity_window_duration(shortname, index, time):
  """
  Args:
    shortname (list): Names of the regions.
    index (list): Carbon intensity index.
    time (list): 30 minutes separated timestamps.
  Returns:
    dict: The shortnames of the GSP regions as keys and the
  number of hours with low carbon intensity emissions.
  """
  clean_hours_dict = {}
  clean_hours_counter = {}

  for reg, t, i in zip(shortname, time, index):
    if i == "low" or i == "very low":
      if reg not in clean_hours_dict:
        clean_hours_dict[reg] = []
      clean_hours_dict[reg].append(t)
      clean_hours_counter[reg] = len(clean_hours_dict[reg]) * 0.5

  return clean_hours_counter
