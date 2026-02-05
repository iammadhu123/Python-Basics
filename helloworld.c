// #include<stdio.h>
// void main {
//     printf("Hello World!");
// }

// #include <stdio.h>

// int main() {
//     printf("Hello World!");
//     return 0;
// }


#include <stdio.h>

int main() {
    printf("%c\n", '5');
    printf("%s\n", "8");
    printf("%d\n", 5 / 0);
    return 0;
}

// /tmp/SDZmC9qH9M/main.c: In function 'main':
// /tmp/SDZmC9qH9M/main.c:7:22: warning: division by zero [-Wdiv-by-zero]
//     7 |     printf("%d\n", 5 / 0);
//       |                      ^
// 5
// 8
// Floating point exception

