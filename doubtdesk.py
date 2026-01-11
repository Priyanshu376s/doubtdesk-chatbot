"""
Doubtdesk - Student Doubt Routing Chatbot

This is a simple rule-based chatbot built as part of AI Internship Week 1 task.

The goal of this bot is not to answer doubts,
but to categorize student queries into the correct type 
such as academics, exams , assignments or administration.

"""

def detect_doubt_type(student_message):           #This function analyzes the student's message and returns the category of the doubt based on keywords.
   
    
    student_message= student_message.lower()      #converting message to lowercase so keyword matching works consistently
    words = student_message.split()
    



    if "bye" in words or "exit" in words: # exit condition 
        return "exit"
    
    if "hi" in words or "hello"  in words or "hey" in words : # greeting condition
        return "greeting"
    
    academic_keywords=["concept","explain","doubt","topic","understand","theory","academics" ]

    exam_keywords=["exam","test","marks","result","syllabus","midterm","final" ]

    assignment_keywords=["assignments","homework","submission","deadline","project","task"]

    admin_keywords=["fees","attendance","timetable","office","administration"]


    #keyword matching 
    for word in academic_keywords:
        if word in words:
            return "academic"
           
          
    for word in exam_keywords:
        if word in words:
            return "exam"

    for word in assignment_keywords:
        if word in words:
            return "assignment"
        
    for word in admin_keywords:
        if word in words:
            return "admin"
            
        
    # fallback when no category matches 
    return "unknown"


# chatbot starts 
print("Doubtdesk: Hello!! I am here to help you route your doubt.")
print("Doubtdesk: Type 'bye' anytime to exit.\n")

#Main conversational loop
while True:
    student_input=input("You: ")

    detected_type= detect_doubt_type(student_input)

    if detected_type == "greeting":
        print("Doubtdesk: Hi! Please tell me your doubt. ")

    elif detected_type == "academic":
        print("Doubtdesk: This seems like an academic doubt.")
        print("Doubtdesk: Please mention the subject and topic clearly.")

    elif detected_type == "exam":
        print("Doubt desk: This appears to be exam related.")
        print("Doubtdesk: Kindly check the official notice or contact your teacher")

    elif detected_type == "assignment":
        print("Doubtdesk: This looks like an assignment query.")
        print("Doubtdesk: Please verify the deadline on learning portal.")

    elif detected_type == "admin":
        print("Doubtdesk: This seems to be an administrative issue.")
        print("Doubtdesk: You may want to check with college office.")

    elif detected_type == "exit":
        print("Doubtdesk: Goodbye!!")
        break

    else:
        print("Doubtdesk: I am not sure which category this doubt belongs to.")
        print("Doubtdesk: Is it related to academics,exams,assignments or administration")

    

    
