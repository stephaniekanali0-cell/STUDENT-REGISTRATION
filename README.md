My project aims at registering new students to a school.
MODELS
Here we have the necessary classes that is student,course and person.
student inherits from person.
DATA
Contains the list of students,courses and registration
Main 
Here is where the work is , it loads student and courses data from the JSON file,stores them in the registration system , and displays a menu for the user to interact with the program.
SERVICES
Handles the main logic of the system .
They connect students and courses ,manage registrations and make sure rules are followed
(like preventing duplicate registtrations or checking if a course exists).
Instead of writting logic everywhere, services keep everything organized in one place.
