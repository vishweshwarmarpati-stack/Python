numbers=[1,2,2,3,3,4,4,4,4]
freq_dict={}

for num in numbers:
    freq_dict[num]=freq_dict.get(num,0)+1

print(freq_dict)


s="mississippi"
freq={}
for ch in s:
    if ch in freq:
     freq[ch]+=1
    else:
      freq[ch]=1
print(freq)