from time import perf_counter
from contextlib import contextmanager
from os import devnull
import sys

# Timer class to track the start and end time, as well as the calculated result (self.time)
class Timer:
    def __init__(self):
        self.start_time = -1
        self.end_time = -1
        self.time = -1

    def start_timer(self):
        self.start_time = perf_counter()

    def end_timer(self):
        self.end_time = perf_counter() - self.start_time
        self.time = self.end_time
    
    def out_time(self, short=False):
        if not short: return self.time
        return f"{self.time:.2e}"

def output_table(title,times,results):
    """
    Outputs a table of times and results for the timed library
    Variables:
    title: the title of the section being outputted
        no default, must be inputted
        example input:
            'TestFunction' - Outputs something like '----- TestFunction -----'
    times: A list of the times recorded by measure() as a string
        no default, must be inputted
    results: A list of the outputs returned by the function when it was ran
        no default, must be inputted
    """
    dashLen = (75 - len(title)) // 2
    if dashLen < 10:
        dashLen = 10
    print(f"{'-' * dashLen} {title} {'-' * dashLen}")
    for index in range(len(times)):
        print(f"Time: {times[index]:<20}Output: {results[index]}")

# Recreation of timeit.repeat but better
def measure(func, args=None, repeat=1,short=True,output=True,canPrint=False):
    """
    Measures the time it takes a function to run.
    Variables:
        func: the function reference to run
            no default, must be added every time
            example input:
            'func(a,b,c)' - func would be 'func'
        args: a tuple of each argument to pass in order
            default=None
            example input:
            'func(a,b,c)' - args would be '(1,2,3)'
        repeat: how many times the process occurs
            default=1
            example input:
            5 - runs the function and times it 5 times
        short: whether to output shortened to 3 digits
        (scientific notation regardless, can convert to float manually)
            default=True
            example input:
            True - may output something like 3.64214647442e-05
            False - will output in a shorter format like 3.64e-05
        output: whether to output a table of results afterwards
            default=True
        canPrint: toggles whether stdout is suppressed during the function call
            default=False
    """
    times = []
    results = [[] for _ in range(repeat)]
    with suppress_stdout(canPrint):
        for i in range(repeat):
            ti = Timer()
            if not args:
                ti.start_timer()
                try:
                    results[i] += func()
                except TypeError: pass # NoneType was returned
            else: 
                try:
                    ti.start_timer()
                    try:
                        results[i] += func(*args) # Unpack the tuple into multiple arguments   
                    except TypeError: pass # NoneType was returned
                except TypeError: # Starred arguments drop a TypeError if only one argument is present
                    ti.start_timer()
                    try:
                        results[i] += func(args) # Pass one argument instead
                    except TypeError: pass # NoneType was returned
            ti.end_timer()
            times.append(ti.out_time(short))
    # Optionally output results in a table format
    if output:
        output_table(func.__name__,times,results)
    return times,results

# Temporarily suppress print statements
@contextmanager
def suppress_stdout(canPrint):
    """
    Temporarily stops stdout from working by redirecting it to dnull,
    used by measure to stop print statements in functions causing clutter
    Use:
        Put anything you need suppressed in a 'with suppress_stdout():' block
    """
    if not canPrint:
        with open(devnull,"w") as dnull:
            old_stdout = sys.stdout
            try:
                sys.stdout = dnull
                yield
            finally:
                sys.stdout = old_stdout
    else:
        yield

if __name__ == "__main__":
    #measure(print,"Hello World",3,canPrint=True)
    print("Do not run this directly, import it in your own function - timed.py")
