# # print("krishnapal")
# # print("kp\a")

# # x = 5
# # y = 7
# # z = x+y



# # print(z)
# # print(id(x))
# # print("addition :",z)
# # print(f"adddition : {z}")


# # 1. Longest Substring Without Repeating Characters

# # Write a Python program to find the length of the longest substring that contains no repeating characters.

# # Example:
# # Input: abcabcbb
# # Output: 3

# # Explanation: "abc" is the longest substring.

# s = "abcabcbb"

# d = {}
# start = 0
# max_length = 0

# for i in range(len(s)):

#     if s[i] in d and d[s[i]] >= start:
#         start = d[s[i]] + 1

#     d[s[i]] = i
  
#     length = i - start + 1
 
#     if length > max_length:
#         max_length = length

# print(max_length)


# s = "listen"
# s2 = "silent"

# d1 = {}
# d2 = {}

# for i in s:
#     if i in d1:
#         d1[i] += 1

#     else:
#         d1[i] = 1

# for i in s2:
#     if i in d2:
#         d2[i] += 1

#     else:
#         d2[i] = 1

# print(d1)
# print(d2)


# if d1 == d2:
#     print("its anagram")
# else:
#     print("its not anagram")

# Q4. String Compression

# Write a program to compress a string by replacing consecutive repeated characters with the character followed by its frequency.
# Input: aaabbccccdaa

# Output: a3b2c4d1a2

# s = "aaabbccccdaa"
# result = ""
# count = 1

# for i in range(len(s)):

#     if s[i] == s[i+1]:
#         count += 1

#     else:
#         result += s[i] + str(result)
#         count = 1

#     result += s[-1] + str(count)

# print(result)

# s = "aaabbccccdaa"

# result = ""
# count = 1

# for i in range(len(s)-1):

#     if s[i] == s[i+1]:
#         count += 1

#     else:
#         result += s[i] + str(count)
#         count = 1

# result += s[-1] + str(count)

# print(result)