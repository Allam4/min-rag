def calculate_average_price():
   
    total_price = float(input("Total Price: "))
    item_count = int(input("Item Count: "))
    
    average_price = total_price / item_count
    
    print(f"Average price per item: ${average_price:.2f}")
    #########################
    #########################
    
    
def format_sentence():

    sentence = input("Enter a sentence: ")
    
    cleaned_sentence = sentence.strip()
    print(cleaned_sentence.upper())
    
    print(f"Character count: {len(cleaned_sentence)}")
    
    
    #########################
    #########################
    
def check_truthy_falsy():
   
    user_input = input("Type anything: ")
    print(bool(user_input))
    
    #########################
    #########################
    
def clean_student_names():
   
    raw_students = [" Alice ", "Bob", "Alice ", " Charlie", "Bob", "David"]
   
    cleaned_students = {name.strip() for name in raw_students}
    print(cleaned_students)
    
    #########################
    #########################
    
def math_quiz():
   
    score = 0
    
    answer1 = int(input("What is 15 // 4? "))
    if answer1 == 15 // 4:
        score += 1
        
    answer2 = int(input("What is 15 % 4? "))
    if answer2 == 15 % 4:
        score += 1
        
    print(f"Your final score: {score}/2")
    
    #########################
    #########################
    
if __name__ == "__main__":
    calculate_average_price()
    format_sentence()
    check_truthy_falsy()
    clean_student_names()
    math_quiz()