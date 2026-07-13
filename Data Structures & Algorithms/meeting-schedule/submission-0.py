"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)

        for a in range(1,len(intervals)):
            x=intervals[a-1]
            y=intervals[a]

            if x.end > y.start:
                return False
        return True

        
