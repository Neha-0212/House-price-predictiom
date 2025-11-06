import json
# to access the files of desired
import pickle
import numpy as np

__location = None
__data_columns = None
__models = None

def get_location_name():
    return __location

def get_estimated_price(location,sqft,BHK,bath):
    try:
        loc_index = __data_columns.index(location.lower())
    except:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = BHK
    if loc_index >= 0:
        x[loc_index] = 1

    return round(__models.predict([x])[0],2)
def load_saved_artificats():
    print("Loading SAved Artifacts .....")
    global __location
    global __data_columns

    with open("./artifacts/columns.json", 'r') as f:
        __data_columns = json.load(f)['data_columns']
        __location = __data_columns[3:]
        #slicing operation as out location start form 3 index and consider rest

    global __models

    with open("./artifacts/data.pickle", 'rb') as f:
        # as it is in binary format
        __models = pickle.load(f)
    print("Loading Saved Artifacts... Done")

if __name__ == '__main__':
    load_saved_artificats()
    print(get_location_name())
    print(get_estimated_price('abbigere', 1000, 2,2))
    print(get_estimated_price('abbigere', 1000, 4,2))
    print(get_estimated_price('abbigere', 1000, 7,2))
