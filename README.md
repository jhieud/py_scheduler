# py_scheduler

## Description
A simple python-based meeting scheduler that merges overlapping and adjacent meetings into a single block.

## Features
`create_schedule`: given an unsorted list of meetings (a `tuple(datetime, datetime)`), returns a sorted list of merged meetings.

`get_free_time`: given an unsorted list of meetings, returns the list of non-meeting time blocks in ascending order. This list is bounded by the earliest and latest meeting times.
