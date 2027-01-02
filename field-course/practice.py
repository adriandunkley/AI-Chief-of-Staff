"""When a call interrupts the last route check.

Author: Adrian Dunkley
Run with Python 3.10 or later. All times come from the practice case.
"""

# %% [markdown]
# # When a call interrupts the last route check
#
# By Adrian Dunkley · [Dispatch case](README.md) · [Python copy](practice.py)
#
# At 11:20 the first eleven stops are complete. At 11:45 the manager and
# coordinator must start their joint review. The last stop takes ten minutes
# after confirmation. Suppose the coordinator can pause and resume that task.
# What is the latest arrival that still fits if a call takes 11:36 to 11:41?
# Write down your prediction. Treat each minute as a slot beginning at the
# stated time, so the coordinator is free again at 11:41.

# %%
from datetime import datetime, timedelta

minute = timedelta(minutes=1)


def clock(value):
    """Convert a local time on the single exercise day."""
    return datetime.strptime("2027-01-12 " + value, "%Y-%m-%d %H:%M")


def latest_arrival(calls, work=10):
    """Count available minutes backwards, counting overlapping calls once."""
    if type(work) is not int or work <= 0:
        raise ValueError("Work must be a positive whole number of minutes.")
    intervals = [(clock(start), clock(end)) for start, end in calls]
    if any(start >= end for start, end in intervals):
        raise ValueError("Each call must end after it starts on the same day.")
    current = clock("11:45")
    while current > clock("11:20"):
        current -= minute
        if not any(start <= current < end for start, end in intervals):
            work -= 1
            if work == 0:
                return current.strftime("%H:%M")
    return None


# %% [markdown]
# ## Check the interruption
#
# The second record below describes a follow-up that overlaps the first call.
# Compare the clock time covered by the two records with the sum of their lengths.
# Then add the five-minute second check from the case.

# %%
one_call = [("11:36", "11:41")]
overlap = one_call + [("11:39", "11:43")]
for calls in ([], one_call, overlap):
    print(calls or "No call", "latest arrival", latest_arrival(calls))
print("Two overlapping records and extra check", latest_arrival(overlap, 15))

# %% [markdown]
# ## What would you tell the manager?
#
# The original cutoff is 11:35. One five-minute call moves it to 11:30.
# The two records occupy seven distinct minutes, moving it to 11:28.
# Adding a five-minute check brings the cutoff to 11:23. A confirmation
# at 11:29 now arrives too late even for ten minutes of work.
#
# Try a call entirely after the joint review starts. It takes no preparation
# time, but could still disrupt the review itself. The calculation ends at
# 11:45. Ask the manager about that separate risk before promising release.

# %%
assert latest_arrival([]) == "11:35"
assert latest_arrival(one_call) == "11:30"
assert latest_arrival(overlap) == "11:28"
assert latest_arrival(overlap, 15) == "11:23"
assert latest_arrival([("11:45", "11:50")]) == "11:35"
assert latest_arrival([("11:20", "11:45")]) is None
assert latest_arrival([], 25) == "11:20"
try:
    latest_arrival([("11:41", "11:36")])
except ValueError:
    print("Reversed interval rejected.")
else:
    raise AssertionError("Reversed interval accepted.")
