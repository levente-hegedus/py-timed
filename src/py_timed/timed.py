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
    
    def out_time(self, scientific=False):
        if not scientific: return self.time
        return f"{self.time:.2e}"

def output_table(title,times,results):
    """
    Outputs a table of times and results for the timed library
    Variables:
    title: the title of the section being outputted
        default='Function'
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
def measure(func, args=None, repeat=3,scientific=True,output=True):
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
            default=3
            example input:
            5 - runs the function and times it 5 times
        scientific: whether to output in scientific notation
            default=True
            example input:
            True - may output something like 3.14e-05
            False - will output as a float in seconds
        output: whether to output a table of results afterwards
            default=True
            example input:
            True - outputs a table
            False - doesn't output a table
    """
    times = []
    results = [[] for _ in range(repeat)]
    with suppress_stdout():
        for i in range(repeat):
            ti = Timer()
            if not args:
                ti.start_timer()
                results[i] += func()
            else: 
                try:
                    ti.start_timer()
                    results[i] += func(*args) # Unpack the tuple into multiple arguments               
                except TypeError: # Starred arguments drop a TypeError if only one argument is present
                    ti.start_timer()
                    results[i] += func(args) # Pass one argument instead
            ti.end_timer()
            times.append(ti.out_time(scientific))
    # Optionally output results in a table format
    if output:
        output_table(func.__name__,times,results)
    return times,results

# Temporarily suppress print statements
@contextmanager
def suppress_stdout():
    """
    Temporarily stops stdout from working by redirecting it to dnull,
    used by measure to stop print statements in functions causing clutter
    Use:
        Put anything you need suppressed in a 'with suppress_stdout():' block
    """
    with open(devnull,"w") as dnull:
        old_stdout = sys.stdout
        try:
            sys.stdout = dnull
            yield
        finally:
            sys.stdout = old_stdout

if __name__ == "__main__":
    print("Do not run this directly, import it in your own function - timed.py")
