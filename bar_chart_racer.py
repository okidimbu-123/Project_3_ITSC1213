from bar import Bar
from bar_chart import BarChart
K = 10
infile = open("football.txt", encoding="utf-8")


title = infile.readline().strip()
x_label= infile.readline().strip()
source = infile.readline().strip()

bars_by_year = {}


#print(title)
#print(x_label)
#print(source)

for line in infile:
    line = line.strip()
    if line == "":
        continue

    fields = line.split(",")
    date = fields[0]
    if not date.endswith("-01-01"):
        continue

    period = int(date[:4])
    name = fields[1]
    detail = fields[2]
    value = int(fields[3])
    category = fields[4]

    bar = Bar(name, value, category)

    if period not in bars_by_year:
        bars_by_year[period] = []

    bars_by_year[period].append(bar)

infile.close()
periods = sorted(bars_by_year.keys())
chart = BarChart(title, x_label, source)

for period in periods:
    ranked_bars = sorted(bars_by_year[period], reverse=True)
    top_bars = ranked_bars[:K]

    chart.reset()
    chart.set_caption(str(period))

    for bar in top_bars:
        chart.add(bar.get_name(), bar.get_value(),bar.get_category())


    chart.draw()
    chart.pause(0.1)

chart.leave_window_open()