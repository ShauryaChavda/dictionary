sdata={"id1":{"name":["Alex"], "class":["7"],"sintegration":["english","math","science"]},"id2":{"name":["bob"], "class":["7"],"sintegration":["english","math","science"]},"id3":{"name":["Alex"], "class":["7"],"sintegration":["english","math","science"]},"id4":{"name":["Ryan"], "class":["7"],"sintegration":["english","math","science"]}}
a={}
for key,values in sdata.items():
    if values not in a.values():
        a[key]= values
print(a)
