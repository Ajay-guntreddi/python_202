dictionary = {}

while True:
    print("\n dictionary management system")
    print("1.add a word")
    print("2.search for meaning")
    print("3.dispaly all words")
    print("4.update meaning")
    print("5.delete word")
    print("6.exizt")
    choice = input("Enter your choice: ")
    
    if choice == "1":
        word = input("Enter word: ").lower()
        meaning = input("enter meanning: ")
        dictionary[word] = meaning
        print("word added succesfully")
    elif choice == "2":
        word = input("Enter word:")
        if word in dictionary:
            print("meaning:",dictionary[word])
        else:
            print("word not found")
    elif choice == "3":
        if dictionary:
            print("words and their meamings")
            for word, meaning in dictionary.items():
          
                print(f"{word} : {meaning}")
        else:
            print("dictionary is empty")
      
    elif choice == "4":
        word = input("Enter the word to update meaning: ").lower()
        if word in dictionary:
            new_meaning = input("Enter the new meaning: ")
            dictionary[word] = new_meaning
            print("Meaning updated successfully!")
            print("Updated Meaning:", dictionary[word])
        else:
            print("Word not found in the dictionary.")
    elif choice == "5":
        word = input("Enter the word to delete: ").lower()
        if word in dictionary:
            del dictionary[word]
            print("Word deleted successfully!")
        else:
            print("Word not found in the dictionary.")
    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please enter a valid option.")
    

            
        
        
        
        
        
        
        
        
        
        
        
        

