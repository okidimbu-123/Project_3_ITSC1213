from bar_chart import BarChart

from bar_chart import BarChart

chart = BarChart("Game popularity", "Average active players", "Source: Fictional practice data")
chart.set_caption(str(2024))
chart.add("Space Builders", 1500, "Sandbox")
chart.add("Apex Arena", 1200, "Action")
chart.add("Turbo Track", 1000, "Racing")
chart.draw()
chart.leave_window_open()