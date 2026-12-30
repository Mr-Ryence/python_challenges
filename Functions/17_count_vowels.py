def count_vowels(strs):
    lst=["a", "e", "i", "o", "u"]
    st=set()
    for i in lst: 
        for j in strs: 
            if i==j: 
                st.add(j)
            else: 
                pass
    return st

print("The vowels are: ", count_vowels("nice"))
