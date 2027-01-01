import time

# Adjustable Parameters
work_time = 25
rest_short_time = 5
rest_long_time = 30
pomo_cycles = 4

def timer(timer_time_minutes):
    timer_duration = timer_time_minutes * 60 # Convert minutes to seconds
    timer = 0
    while (timer <= timer_duration):
        timer_m, timer_s = divmod(timer, 60)
        timer_display = '{:02d}:{:02d}'.format(timer_m, timer_s)
        print(timer_display, end='\r')
        time.sleep(1)
        timer += 1
    print("Ding Ding Ding! Timer done.")

def pomodoro_sequence():
    pomo_cycle = 0
    while pomo_cycle < pomo_cycles:
        print(f"Pomodoro Cycle {pomo_cycle}")
        timer(work_time)
        if (pomo_cycle < 3):
            timer(rest_short_time)
        elif (pomo_cycle == 3):
            timer(rest_long_time)
        pomo_cycle += 1

pomodoro_sequence()