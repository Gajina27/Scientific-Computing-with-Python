def add_time(start, duration, day=None):
    start_time, period = start.split()
    start_hour, start_minute = map(int, start_time.split(':'))
    duration_hour, duration_minute = map(int, duration.split(':'))

    if period == 'PM' and start_hour != 12:
        start_hour += 12
    elif period == 'AM' and start_hour == 12:
        start_hour = 0

    total_minutes = start_hour * 60 + start_minute
    total_minutes += duration_hour * 60 + duration_minute

    days_later = total_minutes // 1440
    remaining_minutes = total_minutes % 1440

    new_hour = remaining_minutes // 60
    new_minute = remaining_minutes % 60

    new_period = 'AM'
    if new_hour >= 12:
        new_period = 'PM'

    display_hour = new_hour % 12
    if display_hour == 0:
        display_hour = 12

    new_time = f"{display_hour}:{new_minute:02d} {new_period}"

    if day:
        weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
                    'Friday', 'Saturday', 'Sunday']
        day_index = weekdays.index(day.capitalize())
        new_day = weekdays[(day_index + days_later) % 7]
        new_time += f", {new_day}"

    if days_later == 1:
        new_time += " (next day)"
    elif days_later > 1:
        new_time += f" ({days_later} days later)"

    return new_time