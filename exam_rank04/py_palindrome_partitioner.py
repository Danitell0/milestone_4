def is_palindrome(s: str) -> bool:
    return s == s[::-1]

def palindrome_partitioner(s: str) -> int:
    n = len(s)
    if n <= 1:
        return 0
    
    pieces = [0] + [n] * n
    # if n == 4
    # pieces == [0, 4, 4, 4, 4]

    for end in range(1, n + 1):
        for start in range(end):
            if is_palindrome(s[start:end]):
                pieces[end] = min(pieces[end], pieces[start] + 1)
    return pieces[n] - 1

if __name__ == "__main__":
    print(palindrome_partitioner("aab"))  # Expected: 1
    print(palindrome_partitioner("aba"))  # Expected: 0
    print(palindrome_partitioner("abc"))  # Expected: 2
