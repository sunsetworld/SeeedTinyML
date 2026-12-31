import time

# WORK_TIME = 25
# REST_SHORT = 5

work_time = 25
rest_short_time = 5

def timer(timer_time_minutes):
    timer_duration = timer_time_minutes * 60
    timer = 0
    while (timer <= timer_duration):
        timer_m, timer_s = divmod(timer, 60)
        timer_display = '{:02d}:{:02d}'.format(timer_m, timer_s)
        print(timer_display, end='\r')
        time.sleep(1)
        timer += 1

timer(work_time)