def rövarspråk(ord):
    konsonant = ["b","c","d","f","g","h","j","k","l","m","n","p","q","r","s","t","v","w","z"]
    eks = ["x"]
    ord = ord.lower()
    for i in range(len(konsonant)):
        ord = ord.replace(konsonant[i], str(konsonant[i]+"o"+konsonant[i]))
    for i in range(len(eks)):
        ord = ord.replace(eks[i], "koksos")
    print(ord)

rövarspråk("Superfragilisticexpialidocious")