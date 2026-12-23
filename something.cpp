Q1) Define a class 'Date' such that following specifications are met: a. Private integers to represent date, month, year b. 3 argument public constructor to initialize the date object. Performs suitable validations c. Public member functions to change value of date, month, and year components d. Public function that prints date as: MONTH_NAME DD, YYYY. e. Public function that returns whether two date objects have same value or not.

#include <iostream>
using namespace std;

class Date {
    int d, m, y;
    int days(int mo, int yr) {
        int a[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (mo == 2 && ((yr % 4 == 0 && yr % 100 != 0) || yr % 400 == 0)) return 29;
        return a[mo - 1];
    }

public:
    Date(int dd, int mm, int yy) {
        y = yy > 0 ? yy : 1;
        m = (mm >= 1 && mm <= 12) ? mm : 1;
        d = (dd >= 1 && dd <= days(m, y)) ? dd : 1;
    }

    void setDate(int x) { if (x >= 1 && x <= days(m, y)) d = x; }
    void setMonth(int x) { if (x >= 1 && x <= 12) m = x; }
    void setYear(int x) { if (x > 0) y = x; }

    void print() {
        const char* n[] = {
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        };
        cout << n[m - 1] << " " << d << ", " << y << endl;
    }

    bool isEqual(Date o) { return d == o.d && m == o.m && y == o.y; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Date a(6, 8, 2026), b(6, 8, 2026);
    a.print();
    b.print();
    cout << (a.isEqual(b) ? "Same" : "Different") << endl;
    b.setMonth(9);
    b.setDate(10);
    b.print();
    cout << (a.isEqual(b) ? "Same" : "Different") << endl;
    return 0;
}

----------------------------------------

Q2) Write a C++ program to perform various arithmetic operations such as addition, subtraction, multiplication, division and modulus using inline function.

#include <iostream>
using namespace std;

inline int add(int a, int b) { return a + b; }
inline int sub(int a, int b) { return a - b; }
inline int mul(int a, int b) { return a * b; }
inline float divide(int a, int b) { return (float)a / b; }
inline int mod(int a, int b) { return a % b; }

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    int a, b;
    cout << "Enter two numbers: ";
    cin >> a >> b;
    cout << "Addition: " << add(a, b) << endl;
    cout << "Subtraction: " << sub(a, b) << endl;
    cout << "Multiplication: " << mul(a, b) << endl;
    if (b != 0) {
        cout << "Division: " << divide(a, b) << endl;
        cout << "Modulus: " << mod(a, b) << endl;
    } else {
        cout << "Division and modulus not possible" << endl;
    }
    return 0;
}

----------------------------------------

Q3) Create a class BankAccount with private member: accountNumber, balance. Provide public methods deposit(), withdraw(), and getBalance() to access and modify the balance securely.

#include <iostream>
using namespace std;

class BankAccount {
    int accountNumber;
    double balance;

public:
    BankAccount(int a, double b) {
        accountNumber = a;
        balance = b;
    }

    void deposit(double amt) {
        if (amt > 0) {
            balance += amt;
            cout << "Deposited: " << amt << endl;
        } else {
            cout << "Invalid amount" << endl;
        }
    }

    void withdraw(double amt) {
        if (amt > 0 && amt <= balance) {
            balance -= amt;
            cout << "Withdrawn: " << amt << endl;
        } else {
            cout << "Insufficient balance or invalid amount" << endl;
        }
    }

    double getBalance() { return balance; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    BankAccount acc(1001, 5000);
    cout << "Balance: " << acc.getBalance() << endl;
    acc.deposit(2000);
    acc.withdraw(1500);
    acc.withdraw(10000);
    cout << "Balance: " << acc.getBalance() << endl;
    return 0;
}

----------------------------------------

Q4) Create a class called TIME that has integer data elements for hours, minutes, and seconds. The constructors should initialize these data elements to specified value, if given and otherwise to 0. A member function should display it, in 11:50:45 format. The final member function should add two objects of type Time passed as arguments.

#include <iostream>
using namespace std;

class Time {
    int h, m, s;

public:
    Time(int hh = 0, int mm = 0, int ss = 0) {
        h = hh;
        m = mm;
        s = ss;
    }

    void display() {
        cout << (h < 10 ? "0" : "") << h << ":"
             << (m < 10 ? "0" : "") << m << ":"
             << (s < 10 ? "0" : "") << s << endl;
    }

    Time add(Time a, Time b) {
        int total = (a.h + b.h) * 3600 + (a.m + b.m) * 60 + a.s + b.s;
        return Time(total / 3600, (total % 3600) / 60, total % 60);
    }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Time t1(11, 50, 45), t2(2, 15, 30), t3, r;
    t1.display();
    t2.display();
    t3.display();
    r = r.add(t1, t2);
    r.display();
    return 0;
}

----------------------------------------

Q5) Create a class for counting the number of object created and destroyed within various block using constructor and destructor.

#include <iostream>
using namespace std;

class Counter {
public:
    static int created, destroyed;

    Counter() {
        created++;
        cout << "Object created. Total created: " << created << endl;
    }

    ~Counter() {
        destroyed++;
        cout << "Object destroyed. Total destroyed: " << destroyed << endl;
    }
};

int Counter::created = 0;
int Counter::destroyed = 0;

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    cout << "Main block" << endl;
    Counter a;
    {
        cout << "Block 1" << endl;
        Counter b, c;
        {
            cout << "Block 2" << endl;
            Counter d;
        }
    }
    cout << "Back in main" << endl;
    return 0;
}

----------------------------------------

Q6) Write a C++ program to overload +, ==, [] and = operator to concatenate, compare and copy two strings.

#include <iostream>
#include <cstring>
using namespace std;

class MyString {
    char* s;

public:
    MyString(const char* t = "") {
        s = new char[strlen(t) + 1];
        strcpy(s, t);
    }

    MyString(const MyString& o) {
        s = new char[strlen(o.s) + 1];
        strcpy(s, o.s);
    }

    ~MyString() { delete[] s; }

    MyString operator+(const MyString& o) {
        char* t = new char[strlen(s) + strlen(o.s) + 1];
        strcpy(t, s);
        strcat(t, o.s);
        MyString r(t);
        delete[] t;
        return r;
    }

    bool operator==(const MyString& o) { return strcmp(s, o.s) == 0; }

    char& operator[](int i) { return s[i]; }

    MyString& operator=(const MyString& o) {
        if (this != &o) {
            delete[] s;
            s = new char[strlen(o.s) + 1];
            strcpy(s, o.s);
        }
        return *this;
    }

    void show() { cout << s << endl; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    MyString a("Hello "), b("World"), c;
    c = a + b;
    cout << "Concatenated: ";
    c.show();
    cout << "a == b: " << (a == b ? "True" : "False") << endl;
    MyString d;
    d = c;
    cout << "Copied: ";
    d.show();
    cout << "c == d: " << (c == d ? "True" : "False") << endl;
    cout << "Character at index 4 of c: " << c[4] << endl;
    return 0;
}

----------------------------------------

Q7) Write a menu driven C++ program to add, subtract and multiply two matrices of order m*n defined in a class, using operator overloading.

#include <iostream>
using namespace std;

class Matrix {
public:
    int r, c, a[10][10];

    void input() {
        cout << "Enter rows and columns: ";
        cin >> r >> c;
        cout << "Enter elements:" << endl;
        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                cin >> a[i][j];
    }

    void show() {
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++)
                cout << a[i][j] << "\t";
            cout << endl;
        }
    }

    Matrix operator+(Matrix o) {
        Matrix t;
        t.r = r;
        t.c = c;
        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                t.a[i][j] = a[i][j] + o.a[i][j];
        return t;
    }

    Matrix operator-(Matrix o) {
        Matrix t;
        t.r = r;
        t.c = c;
        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                t.a[i][j] = a[i][j] - o.a[i][j];
        return t;
    }

    Matrix operator*(Matrix o) {
        Matrix t;
        t.r = r;
        t.c = o.c;
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < o.c; j++) {
                t.a[i][j] = 0;
                for (int k = 0; k < c; k++)
                    t.a[i][j] += a[i][k] * o.a[k][j];
            }
        }
        return t;
    }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Matrix A, B, R;
    cout << "Matrix A" << endl;
    A.input();
    cout << "Matrix B" << endl;
    B.input();
    int ch;
    do {
        cout << "\n1. Add\n2. Subtract\n3. Multiply\n4. Exit\nChoice: ";
        cin >> ch;
        if (ch == 1 || ch == 2) {
            if (A.r != B.r || A.c != B.c) {
                cout << "Orders must be same" << endl;
                continue;
            }
            R = (ch == 1) ? A + B : A - B;
            R.show();
        } else if (ch == 3) {
            if (A.c != B.r) {
                cout << "Multiplication not possible" << endl;
                continue;
            }
            R = A * B;
            R.show();
        }
    } while (ch != 4);
    return 0;
}

----------------------------------------

Q8) Write a C++ program to overload << and >> operators to display objects.

#include <iostream>
#include <string>
using namespace std;

class Student {
    string name;
    int roll;
    float marks;

public:
    friend istream& operator>>(istream& in, Student& s) {
        cout << "Enter name: ";
        in >> s.name;
        cout << "Enter roll no: ";
        in >> s.roll;
        cout << "Enter marks: ";
        in >> s.marks;
        return in;
    }

    friend ostream& operator<<(ostream& out, const Student& s) {
        out << "Name: " << s.name << ", Roll No: " << s.roll << ", Marks: " << s.marks << endl;
        return out;
    }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Student s;
    cin >> s;
    cout << "\nStudent Details" << endl;
    cout << s;
    return 0;
}

----------------------------------------

Q9) Write a C++ program to implement the concept of virtual function.

#include <iostream>
using namespace std;

class Animal {
public:
    virtual void sound() { cout << "Animal makes a sound" << endl; }
};

class Dog : public Animal {
public:
    void sound() { cout << "Dog barks" << endl; }
};

class Cat : public Animal {
public:
    void sound() { cout << "Cat meows" << endl; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Animal a;
    Dog d;
    Cat c;
    Animal* p;
    p = &a;
    p->sound();
    p = &d;
    p->sound();
    p = &c;
    p->sound();
    return 0;
}

----------------------------------------

Q10) Write a C++ program to implement the concept of virtual base class.

#include <iostream>
#include <string>
using namespace std;

class Person {
public:
    string name;
};

class Student : virtual public Person {
public:
    int roll;
};

class Employee : virtual public Person {
public:
    int salary;
};

class Intern : public Student, public Employee {
public:
    void show() {
        cout << "Name: " << name << endl;
        cout << "Roll No: " << roll << endl;
        cout << "Stipend: " << salary << endl;
    }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Intern i;
    i.name = "Mohammed Mohtashim Shaikh";
    i.roll = 48;
    i.salary = 10000;
    i.show();
    return 0;
}

----------------------------------------

Q11) Write a C++ program to create classes triangle, rectangle, and circle and inherit from class Shapes. Overload function display_area() and implement runtime polymorphism (virtual function) to display area of respective objects.

#include <iostream>
#include <string>
using namespace std;

class Shape {
public:
    virtual void display_area() { cout << "Area not defined" << endl; }
    void display_area(string label) {
        cout << label << " - ";
        display_area();
    }
};

class Triangle : public Shape {
    float b, h;

public:
    Triangle(float x, float y) { b = x; h = y; }
    void display_area() { cout << "Area = " << 0.5 * b * h << endl; }
};

class Rectangle : public Shape {
    float l, w;

public:
    Rectangle(float x, float y) { l = x; w = y; }
    void display_area() { cout << "Area = " << l * w << endl; }
};

class Circle : public Shape {
    float r;

public:
    Circle(float x) { r = x; }
    void display_area() { cout << "Area = " << 3.14159 * r * r << endl; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Triangle t(4, 5);
    Rectangle r(4, 6);
    Circle c(3);
    Shape* p;
    p = &t;
    p->display_area("Triangle");
    p = &r;
    p->display_area("Rectangle");
    p = &c;
    p->display_area("Circle");
    return 0;
}

----------------------------------------

Q12) Create an abstract class Vehicle with pure virtual functions start() and stop(). Implement these in derived classes like Car, Bike, and Bus.

#include <iostream>
using namespace std;

class Vehicle {
public:
    virtual void start() = 0;
    virtual void stop() = 0;
};

class Car : public Vehicle {
public:
    void start() { cout << "Car started with key" << endl; }
    void stop() { cout << "Car stopped" << endl; }
};

class Bike : public Vehicle {
public:
    void start() { cout << "Bike started with kick" << endl; }
    void stop() { cout << "Bike stopped" << endl; }
};

class Bus : public Vehicle {
public:
    void start() { cout << "Bus started" << endl; }
    void stop() { cout << "Bus stopped at the bus stop" << endl; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Car c;
    Bike b;
    Bus u;
    Vehicle* v[] = {&c, &b, &u};
    for (int i = 0; i < 3; i++) {
        v[i]->start();
        v[i]->stop();
    }
    return 0;
}

----------------------------------------

Q13) Create an abstract class Shape with a pure virtual function area(). Derive classes Circle, Rectangle, and Triangle from it and override the area() function in each.

#include <iostream>
using namespace std;

class Shape {
public:
    virtual double area() = 0;
};

class Circle : public Shape {
    double r;

public:
    Circle(double x) { r = x; }
    double area() { return 3.14159 * r * r; }
};

class Rectangle : public Shape {
    double l, w;

public:
    Rectangle(double x, double y) { l = x; w = y; }
    double area() { return l * w; }
};

class Triangle : public Shape {
    double b, h;

public:
    Triangle(double x, double y) { b = x; h = y; }
    double area() { return 0.5 * b * h; }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Circle c(5);
    Rectangle r(4, 7);
    Triangle t(6, 3);
    Shape* s[] = {&c, &r, &t};
    const char* n[] = {"Circle", "Rectangle", "Triangle"};
    for (int i = 0; i < 3; i++)
        cout << n[i] << " area: " << s[i]->area() << endl;
    return 0;
}

----------------------------------------

Q14) Create a class Address that stores details like street, city, and zipCode. Create another class Person that contain name, age, and an Address object. Create objects of Person and show how data is set and displayed using composition.

#include <iostream>
#include <string>
using namespace std;

class Address {
    string street, city;
    int zipCode;

public:
    void setAddress(string s, string c, int z) {
        street = s;
        city = c;
        zipCode = z;
    }

    void display() {
        cout << "Address: " << street << ", " << city << " - " << zipCode << endl;
    }
};

class Person {
    string name;
    int age;
    Address addr;

public:
    void setPerson(string n, int a, Address ad) {
        name = n;
        age = a;
        addr = ad;
    }

    void display() {
        cout << "Name: " << name << endl;
        cout << "Age: " << age << endl;
        addr.display();
    }
};

int main() {
    cout << "Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n\n";
    Address a;
    a.setAddress("Jamia Nagar", "New Delhi", 110025);
    Person p;
    p.setPerson("Mohammed Mohtashim Shaikh", 20, a);
    p.display();
    return 0;
}

----------------------------------------

Q15) Write a program to implement the concept of run time polymorphism in Java using abstract class.

abstract class Shape {
    abstract void area();
}

class Circle extends Shape {
    double r;
    Circle(double r) { this.r = r; }
    void area() { System.out.println("Area of Circle: " + 3.14159 * r * r); }
}

class Rectangle extends Shape {
    double l, w;
    Rectangle(double l, double w) { this.l = l; this.w = w; }
    void area() { System.out.println("Area of Rectangle: " + l * w); }
}

public class Q15 {
    public static void main(String[] args) {
        System.out.println("Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n");
        Shape s;
        s = new Circle(5);
        s.area();
        s = new Rectangle(4, 6);
        s.area();
    }
}

----------------------------------------

Q16) Write a program to implement the concept of run time polymorphism in Java using interface.

interface Animal {
    void sound();
}

class Dog implements Animal {
    public void sound() { System.out.println("Dog barks"); }
}

class Cat implements Animal {
    public void sound() { System.out.println("Cat meows"); }
}

public class Q16 {
    public static void main(String[] args) {
        System.out.println("Name: Mohammed Mohtashim Shaikh\nRoll No: 24BCD048\n");
        Animal a;
        a = new Dog();
        a.sound();
        a = new Cat();
        a.sound();
    }
}
