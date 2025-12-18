def list_info(data_list):
    """Print the length and type of list"""
    print(f'Data info: Length = {data_list}, Type: = {type(data_list)}')
    
if __name__ == '__main__':
    print("\n--- utils.py EXECUTED DIRECTLY ---")
    sample_list = [1, 2, 3, 4, 5, 6]
    list_info(sample_list)  
    print("-----------\n")  