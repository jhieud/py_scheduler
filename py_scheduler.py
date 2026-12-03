# Python meeting scheduler
from datetime import time

# functions:
# a meeting is a tuple (datetime, datetime)
# a timeslot is a tuple (datetime, datetime)


# create schedule - orders the schedule by time and merges any overlapping or adjacent meetings
def create_schedule(meetings):
    if len(meetings) <= 1:
        return meetings

    schedule = []

    # sort meetings by start time
    sorted_meetings = sorted(meetings)
    # print(time(3,0,0) < time(3,30,0))

    i = 0
    while i < len(sorted_meetings):
        # merge any overlapping meetings
        last_mergable_meeting_index = i
        current_start = sorted_meetings[i][0]
        current_end = sorted_meetings[i][1]

        for j, next_meeting in enumerate(sorted_meetings[i+1:]):
            # if any subsequent meetings overlap, merge them and jump to the next meeting
            if next_meeting[0] <= current_end < next_meeting[1]:
                current_end = next_meeting[1]
                last_mergable_meeting_index = j

        schedule.append((current_start, current_end))
        i = last_mergable_meeting_index + 1

    return schedule

# get free time - returns a list of tuples representing all free time blocks

def get_free_time(meetings):
    schedule = create_schedule(meetings)

    if len(schedule) == 0:
        return [(None, None)]
    elif len(schedule) == 1:
        return [(schedule[0][1], None)]

    free_time = []

    for i, m in enumerate(schedule):
        j = i + 1 if i + 1 < len(schedule) else -1

        if j < 0:
            end_time = None
        else:
            end_time = m[j][0]

        free_time.append((m[i][1], end_time))

    return schedule


sample_meetings = [(time(5,0,0), time(7,0,0))
    ,(time(1,0,0), time(2,0,0))
    ,(time(3,0,0), time(4,0,0))
    ,(time(3,30,0), time(6,0,0))]

print(create_schedule(sample_meetings))
# print(get_free_time(sample_meetings))