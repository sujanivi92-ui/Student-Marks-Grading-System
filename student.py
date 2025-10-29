class InvalidMarksError(Exception):
    """Custom exception for invalid marks."""
    pass

def calculate_grade(marks):
    """Function to determine grade based on marks."""
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks should be between 0 and 100.")
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

def get_grade_description(grade):
    """Get description for each grade."""
    grade_descriptions = {
        'A': 'Excellent - Outstanding Performance! 🎉',
        'B': 'Very Good - Above Average! 👍',
        'C': 'Good - Average Performance! 👌',
        'D': 'Satisfactory - Needs Improvement! 📚',
        'F': 'Fail - Requires Remedial Classes! 🚨'
    }
    return grade_descriptions.get(grade, 'Unknown Grade')

def display_grade_card(name, marks, grade):
    """Display a beautiful grade card."""
    description = get_grade_description(grade)
    
    print("\n" + "="*50)
    print("🎓 STUDENT GRADE CARD")
    print("="*50)
    print(f"📛 Student Name: {name}")
    print(f"📊 Marks Obtained: {marks}/100")
    print(f"📈 Grade: {grade}")
    print(f"📝 Performance: {description}")
    print("="*50)

def main():
    """Main function to run the grading system."""
    print("\n" + "="*50)
    print("🏆 STUDENT MARKS GRADING SYSTEM")
    print("="*50)
    
    while True:
        print("\nOptions:")
        print("1. 📝 Enter Student Marks")
        print("2. 📊 View Grading Criteria")
        print("3. 🚪 Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            try:
                print("\n" + "-"*40)
                name = input("Enter student name: ").strip()
                if not name:
                    print("❌ Error: Student name cannot be empty!")
                    continue
                    
                marks_input = input("Enter student marks (0-100): ").strip()
                marks = float(marks_input)
                
                grade = calculate_grade(marks)
                display_grade_card(name, marks, grade)
                
            except ValueError:
                print("❌ Error: Please enter a valid number for marks.")
            except InvalidMarksError as e:
                print(f"❌ Error: {e}")
        
        elif choice == '2':
            print("\n" + "="*50)
            print("📚 GRADING CRITERIA")
            print("="*50)
            print("A: 90-100  → Excellent 🌟")
            print("B: 75-89   → Very Good 👍")
            print("C: 60-74   → Good 👌")
            print("D: 40-59   → Satisfactory 📖")
            print("F: 0-39    → Fail 🚨")
            print("="*50)
        
        elif choice == '3':
            print("\n" + "="*50)
            print("🙏 Thank you for using the Grading System!")
            print("👋 Goodbye! 🎓")
            print("="*50)
            break
        
        else:
            print("❌ Invalid choice! Please enter 1, 2, or 3.")

# Enhanced version with multiple students and statistics
class GradingSystem:
    def __init__(self):
        self.students = []
    
    def add_student(self, name, marks):
        """Add a student with calculated grade."""
        try:
            grade = calculate_grade(marks)
            description = get_grade_description(grade)
            
            student = {
                'name': name,
                'marks': marks,
                'grade': grade,
                'description': description
            }
            
            self.students.append(student)
            return student
            
        except (ValueError, InvalidMarksError) as e:
            raise e
    
    def display_class_report(self):
        """Display report for all students."""
        if not self.students:
            print("\n📭 No student records available.")
            return
        
        print("\n" + "="*70)
        print("📊 CLASS GRADE REPORT")
        print("="*70)
        print(f"{'Name':<20} {'Marks':<10} {'Grade':<8} {'Performance':<25}")
        print("-" * 70)
        
        for student in self.students:
            print(f"{student['name']:<20} {student['marks']:<10} {student['grade']:<8} {student['description']:<25}")
        
        print("=" * 70)
        
        # Statistics
        total_students = len(self.students)
        grade_count = {}
        for student in self.students:
            grade = student['grade']
            grade_count[grade] = grade_count.get(grade, 0) + 1
        
        print(f"📈 Statistics: Total Students: {total_students}")
        for grade in ['A', 'B', 'C', 'D', 'F']:
            count = grade_count.get(grade, 0)
            percentage = (count / total_students) * 100 if total_students > 0 else 0
            print(f"   {grade}: {count} students ({percentage:.1f}%)")
    
    def run_advanced_system(self):
        """Run the advanced grading system with multiple students."""
        print("\n" + "="*50)
        print("🏆 ADVANCED GRADING SYSTEM")
        print("="*50)
        
        while True:
            print("\nOptions:")
            print("1. ➕ Add Student")
            print("2. 📊 View Class Report")
            print("3. 🎯 Check Individual Grade")
            print("4. 📈 View Statistics")
            print("5. 🧹 Clear All Records")
            print("6. 🚪 Exit")
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                try:
                    print("\n" + "-" * 40)
                    name = input("Enter student name: ").strip()
                    if not name:
                        print("❌ Error: Student name cannot be empty!")
                        continue
                        
                    marks = float(input("Enter student marks (0-100): "))
                    student = self.add_student(name, marks)
                    
                    print(f"\n✅ Student added successfully!")
                    display_grade_card(student['name'], student['marks'], student['grade'])
                    
                except ValueError:
                    print("❌ Error: Please enter a valid number for marks.")
                except InvalidMarksError as e:
                    print(f"❌ Error: {e}")
            
            elif choice == '2':
                self.display_class_report()
            
            elif choice == '3':
                if not self.students:
                    print("📭 No students to display.")
                    continue
                    
                print("\n📋 Student List:")
                for i, student in enumerate(self.students, 1):
                    print(f"{i}. {student['name']} - {student['marks']} marks")
                
                try:
                    student_num = int(input("\nEnter student number to view details: ")) - 1
                    if 0 <= student_num < len(self.students):
                        student = self.students[student_num]
                        display_grade_card(student['name'], student['marks'], student['grade'])
                    else:
                        print("❌ Invalid student number!")
                except ValueError:
                    print("❌ Please enter a valid number!")
            
            elif choice == '4':
                if not self.students:
                    print("📭 No data for statistics.")
                    continue
                    
                self.display_class_report()
            
            elif choice == '5':
                if self.students:
                    confirm = input("❌ Are you sure you want to clear all records? (y/n): ").lower()
                    if confirm == 'y':
                        self.students.clear()
                        print("✅ All records cleared!")
                else:
                    print("📭 No records to clear.")
            
            elif choice == '6':
                print("\n" + "="*50)
                print("🙏 Thank you for using the Advanced Grading System!")
                print("👋 Goodbye! 🎓")
                print("="*50)
                break
            
            else:
                print("❌ Invalid choice! Please enter 1-6.")

# Test function to demonstrate the grading system
def test_grading_system():
    """Test the grading system with various inputs."""
    print("🧪 TESTING GRADING SYSTEM")
    print("=" * 40)
    
    test_cases = [
        ("Alice", 95),   # A
        ("Bob", 82),     # B
        ("Charlie", 67), # C
        ("Diana", 45),   # D
        ("Eve", 32),     # F
        ("Invalid1", -5), # Error
        ("Invalid2", 105) # Error
    ]
    
    grading_sys = GradingSystem()
    
    for name, marks in test_cases:
        print(f"\nTesting: {name} - {marks} marks")
        try:
            student = grading_sys.add_student(name, marks)
            print(f"✅ Result: Grade {student['grade']} - {student['description']}")
        except Exception as e:
            print(f"❌ {e}")

if __name__ == "__main__":
    print("Choose Grading System Mode:")
    print("1. 🔰 Simple Grading System")
    print("2. 🚀 Advanced Grading System")
    print("3. 🧪 Test System")
    
    try:
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            main()
        elif choice == '2':
            grading_sys = GradingSystem()
            grading_sys.run_advanced_system()
        elif choice == '3':
            test_grading_system()
        else:
            print("Invalid choice! Running simple system...")
            main()
            
    except KeyboardInterrupt:
        print("\n\n👋 Program terminated by user. Goodbye!")