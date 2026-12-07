# Each python file is called a module. All is exported by default.
# Each module has a internal variable called __name__ that is set to the name of the module.
# If the module is being run directly, __name__ is set to "__main__".


# import data_types # Import all
# from data_types import data_type # Import specific functions
# from data_types import data_type as dt # Import with alias

# from my_collections import sets, dicts
from operations import division_operations as div_ops
def main():
#     # sets()
#     dicts()
    div_ops()

# # Standard industry pattern 
if __name__ == "__main__":
    main()