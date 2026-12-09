# py-timed
## Summary :
This is a simple python package designed as an alternative to timeit's repeat function.
## Contents :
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
