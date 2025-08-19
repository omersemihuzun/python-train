# mülakat sorusu cümle veya kelime index numarası çifte büyük harfe tekse küçük harfe dönüşsün 

def alternating(string):
    new_string = ""
    for string_index in range(len(string)):
        if string_index % 2 == 0:
            new_string += string[string_index].upper()
        else:
            new_string += string[string_index].lower()    
    return new_string
print(alternating("Türkiye ve Ankara"))
