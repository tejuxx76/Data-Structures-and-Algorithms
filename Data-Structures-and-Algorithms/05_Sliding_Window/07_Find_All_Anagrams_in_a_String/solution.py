from collections import Counter

s = input("Enter first string: ")
p = input("Enter second string: ")

result = []
window = Counter()
target = Counter(p)

for right in range(len(s)):

    window[s[right]] += 1

    if right >= len(p):
        left = right - len(p)
        window[s[left]] -= 1

        if window[s[left]] == 0:
            del window[s[left]]

    if window == target:
        result.append(right - len(p) + 1)

print("Starting indices:", result)