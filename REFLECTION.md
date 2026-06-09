Your REFLECTION.md file should answer the following questions:

1.What was the hardest part of this project?The hardest part of the code for me was the main part.It was challenging to make sure the program correctly connects all the classes and runs without breaking when invalid input is given. Expacially when handling the part of adding students,courses,registering someone.

2.Which classes did you create and why?Icreated three main classes:
Person class – to store shared attributes like name and ID.
Student class – inherits from Person and stores student-specific information.
Course class – stores course details like course name, capacity, and enrolled students.
This structure follows object-oriented programming principles, making the code reusable and organized.

3. How does your registration logic prevent duplicate registrations?
The system checks if a student is already registered in a course before adding them. It does this by verifying whether the student already exists in the course’s registration list. If the student is found, the system prevents adding them again.


4. How does your system check if a course is full?
Each course has a capacity attribute. Before registering a student, the system compares the number of enrolled students with the course capacity. If the course is full, the registration is blocked.


5.What bugs did you face and how did you fix them?I faced indentation errors, KeyError, and TypeError.
I fixed them by carefully reviewing my code structure, using debugging tools, and checking how data was being passed between functions and classes. I also used documentation and AI assistance to better understand the errors.


6.Which part of the code would you improve if you had more time?I would improve the student deletion feature by making it safer and more reliable. I would also improve error handling and possibly add a user-friendly menu system for easier navigation.