def calculate_percentage(marks,total=500):
    return (marks/total)*100
     

def get_grade(percentage):
    if percentage < 0 or percentage > 100:
        return "Invalid Percentage"
    elif percentage >= 90:
        return "A+"
    
    elif percentage >= 80:
        return "A"
    
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"

    else:
        return "F"

    