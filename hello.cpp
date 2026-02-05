// #include <iostream>
// using namespace std;

// int main() {
//     cout << "Hello World!" << endl;
//     return 0;
// }

#include <iostream>
using namespace std;

int main() {
    cout << "Hello World!" << endl;
    cout << '5' << endl;   // character
    cout << "4" << endl;   // string
    cout << 5 / 0 << endl; // ❌ runtime error
    return 0;
}

// /tmp/XiEu5Dvgp8/main.cpp: In function 'int main()':
// /tmp/XiEu5Dvgp8/main.cpp:9:15: warning: division by zero [-Wdiv-by-zero]
//     9 |     cout << 5 / 0 << endl; // ❌ runtime error
//       |             ~~^~~
// Hello World!
// 5
// 4
// Floating point exception
