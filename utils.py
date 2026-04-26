def clean_list(my_list):
    cleaned_list = []
    for element in my_list:
        clean_element = element.strip()
        cleaned_list.append(clean_element)
    return cleaned_list
