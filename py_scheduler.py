# Python meeting scheduler
from datetime import time

# functions:
# a meeting is a tuple (datetime, datetime)
# a timeslot is a tuple (datetime, datetime)


# create schedule - orders the schedule by time and merges any overlapping or adjacent meetings
def create_schedule(meetings):
    if len(meetings) <= 1:
        return meetings

    sorted_meetings = sorted(meetings)

    schedule = [sorted_meetings[0]]

    for meeting in sorted_meetings[1:]:
        last_start, last_end = schedule[-1]

        current_start, current_end = meeting

        if current_start <= last_end:
            schedule[-1] = last_start, current_end
        else:
            schedule.append(meeting)

    return schedule

# get free time - returns a list of tuples representing all free time blocks
def get_free_time(meetings):
    schedule = create_schedule(meetings)
    if len(schedule) == 0:
        return [(None, None)]
    elif len(schedule) == 1:
        return [(schedule[0][1], None)]

    free_time = []

    for i, meeting in enumerate(schedule):
        j = i + 1 if i + 1 < len(schedule) else -1

        if j < 0:
            end_time = None
        else:
            end_time = schedule[j][0]

        free_time.append((meeting[1], end_time))

    return free_time


