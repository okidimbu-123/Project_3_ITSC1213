# bar_chart_racer.py
# Reads a dataset of football clubs' Elo ratings and shows it as an animated
# bar chart. Each frame is one year, showing the top K clubs by rating.

from bar import Bar                # our own class: stores one bar's name, value, and category
from bar_chart import BarChart     # the provided helper that draws the chart window

K = 10                             # how many bars to show in each frame

# Open the dataset. utf-8 makes sure accented club names (like Atlético) read correctly.
infile = open("football.txt", encoding="utf-8")


# The first three lines of the file are the chart title, the x-axis label,
# and the data source. strip() removes the newline at the end of each line.
title = infile.readline().strip()
x_label= infile.readline().strip()
source = infile.readline().strip()

# Dictionary that will map each year to a list of that year's Bar objects.
bars_by_year = {}


# Checks I used earlier to confirm the header lines were read correctly.
#print(title)
#print(x_label)
#print(source)

# Read the rest of the file one line at a time. The loop picks up where the
# header reading stopped, and it also handles a last line with no newline.
for line in infile:
    line = line.strip()            # remove the newline at the end of the line
    if line == "":                 # skip the blank line after the header
        continue

    # Each record is: date,name,detail,value,category
    fields = line.split(",")
    date = fields[0]

    # The file has weekly snapshots, but we want one per year. Skip every
    # record except the ones dated January 1st, the first snapshot of each year.
    if not date.endswith("-01-01"):
        continue

    period = int(date[:4])         # "1960-01-01" -> 1960 (the first 4 characters)
    name = fields[1]               # the club's name
    detail = fields[2]             # the country; part of the file format, but not stored in a Bar
    value = int(fields[3])         # the Elo rating, converted from text to a number
    category = fields[4]           # the club's country, used to color the bar

    # Test: print each record to check it was read correctly.
    # Turned off so it doesn't print every record.
    #print(period, name, detail, value, category)


    # Build a Bar object for this record.
    bar = Bar(name, value, category)

    # The first time we see a year, create an empty list for it.
    if period not in bars_by_year:
        bars_by_year[period] = []

    # Add the bar to its year's list. This groups records correctly even
    # when records for the same year are far apart in the file.
    bars_by_year[period].append(bar)

infile.close()                     # done reading, so close the file

# A dictionary keeps keys in the order they were added, which may not be
# chronological. sorted() puts the years in order, oldest first.
periods = sorted(bars_by_year.keys())

# Create one chart window, reused for every frame.
chart = BarChart(title, x_label, source)

# Each pass through this loop draws one frame (one year).
for period in periods:
    # Rank this year's bars, largest value first. sorted() uses Bar.__lt__ to
    # compare them, and it returns a new list, so the dictionary isn't changed.
    # Clubs with equal ratings keep their original order from the file.
    ranked_bars = sorted(bars_by_year[period], reverse=True)

    # Keep only the first K bars. If a year has fewer than K, this keeps them all.
    top_bars = ranked_bars[:K]

    chart.reset()                    # clear the previous frame's bars and caption
    chart.set_caption(str(period))   # show the year (the helper needs text, not a number)

    # Add the bars in rank order. The helper draws them top to bottom in the
    # order they are added. The getters read each bar's stored data.
    for bar in top_bars:
        chart.add(bar.get_name(), bar.get_value(),bar.get_category())


    chart.draw()                     # draw this frame
    chart.pause(0.1)                 # wait before the next year (2.1 s while testing; use 0.1 for the final run)

# Keep the final frame on screen until the user closes the window.
chart.leave_window_open()