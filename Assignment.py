def main():
    filename = input("enter filename: ")
    
    try:
        with open(filename,"r") as west:
            content = west.read()
            
        modified_content = content.upper()    
        
        new_filename = "modified_" + filename
        with open(new_filename,"w") as modified_west:
            modified_west.write(modified_content)
        
        print(f"file has been modified and saved as: {new_filename}")
    
    except FileNotFoundError:
        print("error!:this file does not exist")
    except PermissionError:
        print("error!:you dont have permission to read")
    except Exception as e:
        print(f"unexpected error!: {e}")
                        
if __name__ == "__main__":
    main()         