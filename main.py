# Each python file is called a module. All is exported by default.
# Each module has a internal variable called __name__ that is set to the name of the module.
# If the module is being run directly, __name__ is set to "__main__".


# import data_types # Import all
# from data_types import show_data_types # Import specific function
# from data_types import show_data_types as sdt # Import with alias

from my_collections import sets, dicts

def main():
    # sets()
    dicts()

# Standard industry pattern 
if __name__ == "__main__":
    main()