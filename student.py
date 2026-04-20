from collections import deque

# Initialize the student queue
student_queue = deque()

# Enqueue: Add student names to the end
student_queue.append("Mohit")
student_queue.append("Sonu")
student_queue.append("Charry+")

# Dequeue: Remove the first student in line
first_student = student_queue.popleft() 
print(f"Removed student: {first_student}") # Output: Alice