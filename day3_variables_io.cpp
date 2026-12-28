// Day 3: Variables, Data Types & Standard I/O (Challenge 21: TCS CodeVita)
#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

int main() {
    string participant = "Pradeep S";
    int a = 27, b = 4;
    double rate = 1.75;
    bool ready = true;

    cout << "====================================================" << endl;
    cout << "TCS CODEVITA WEEK 1 - DAY 3 I/O & DATA TYPES (C++)" << endl;
    cout << "====================================================" << endl;
    cout << "Participant : " << participant << endl;
    cout << "a + b = " << (a + b) << ", a - b = " << (a - b) << ", a * b = " << (a * b) << endl;
    cout << fixed << setprecision(3) << "a / b = " << (static_cast<double>(a) / b) << ", a % b = " << (a % b) << endl;
    cout << fixed << setprecision(2) << "Scaled Val  : " << (a * rate) << " | Ready: " << boolalpha << ready << endl;
    cout << "====================================================" << endl;
    return 0;
}
