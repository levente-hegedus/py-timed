# py-timed
## Summary :
This is a simple python package designed as an alternative to timeit's repeat function.
## Usage:
- Terminal download via:
  ```powershell
  pip install -i https://test.pypi.org/simple/ py-timed
  ```
- Python file:
  ```python
  from py_timed import timed
  help(timed.measure)
  ```

## Example file:
```python
# For version 0.0.1, replace 'timed' with 'main'
from py_timed import timed

def test_func(count, toprint):                                                                                       
    for i in range(count):                                                                                           
        pass                                                                                                         
    print(toprint)                                                                                                   
    return 1,2,3                                                                                                     
                                   
def noargs_test():
    for i in range(10000):
        pass
    return 4,5,6

times,results = timed.measure(func=test_func, args=(10,"hello"), repeat=5, scientific=True,output=True)
times,results = timed.measure(func=range, args=(10), repeat=3, scientific=True,output=True)
times,results = timed.measure(func=noargs_test, repeat=3, scientific=True,output=True)
```

## Package Contents :
The package includes the following :

 - **class "Timer"** 
	 - Tracks a start and end time, as well as a third variable to hold the time between the two. This time is measured using **time.perf_counter()**.
 - **measure(func,args,repeat,scientific,output)** 
	 - Main function of the package. 
	 - Executes 'func' using the 'args' tuple passed repeatedly, and then returns the times + the return results of the function in two lists. 
	 - More details on how to use these can be found by calling *python's builtin **help()*** function.
 - **output_table(title,times,results)** 
	 - Formats the output of **measure()** into a clean table with a title.
	 - Toggled with the 'output' boolean in **measure()**.
 - **suppress_stdout()**
	 - Prevents stdout from receiving any inputs to *suppress print statements*.
	 - Does this by temporarily redirecting everything from stdout to null.
	 - This is so any functions passed into **measure()** don't fill the terminal with excessive output when many repeats are used.
## Note:
This was just a small afternoon project and will not be updated excessively. I will fix anything reported in 'Issues' however.
