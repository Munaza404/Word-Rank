import math
from collections import Counter


def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def word_rank(word):
    rank = 1
    n = len(word)
    
    
    freq = Counter(word)
    
   
    for i in range(n):
        current_char = word[i]
        
        
        for char in sorted(freq):
            if char < current_char:
              
                freq[char] -= 1
                
                perm_count = factorial(n - i - 1)
                for f in freq.values():
                    perm_count //= factorial(f)
                rank += perm_count
                freq[char] += 1  
        freq[current_char] -= 1
        if freq[current_char] == 0:
            del freq[current_char]   
    return rank



word = input()
print(word_rank(word))