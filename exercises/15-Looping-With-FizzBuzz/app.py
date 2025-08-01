def fizz_buzz():
    # ✅↓ Write your code here ↓✅
    for i in range(100):
        final_log = i + 1
        if (i + 1) % 3 == 0:
            final_log = "Fizz";
            
        if (i + 1) % 5 == 0:
            final_log = "Buzz";
        
        if (i + 1) % 5 == 0 and (i + 1) % 3 == 0:
            final_log = "FizzBuzz"
        
        print(final_log)
        


# ❌↓ DON'T CHANGE THE CODE BELOW ↓❌
fizz_buzz()
