#include <iostream>
#include <vector>
#include <string>

struct Entry {
    double a, b, result;
    char op;
};

class Calculator {
public:
    double compute(double a, double b, char op) {
        switch (op) {
            case '+': return a + b;
            case '-': return a - b;
            case '*': return a * b;
            case '/': return a / b;
            default:  return 0;
        }
    }

    void addEntry(double a, double b, char op, double r) {
        Entry* e = new Entry{a, b, r, op};
        history.push_back(*e);
        delete e;
    }

    void printHistory() {
        for (size_t i = 0; i < history.size(); ++i)
            std::cout << history[i].a << " " << history[i].op << " "
                      << history[i].b << " = " << history[i].result << "\n";
    }

private:
    std::vector<Entry> history;
};

//Внесённые ошибки

void bad_array() {
    int arr[10];
    arr[100] = 1; //1. выход за границы
}

void leak() {
    char* p = new char[10]; //2. утечка (нет delete[])
}

bool bad_cond(int a, int b) {
    if (a = b) return true; //3. присваивание в условии
    return false;
}

void null_deref() {
    int* p = nullptr;
    *p = 5; //4. разыменование nullptr
}

int div_zero_int() {
    int x = 0;
    return 10 / x; //5. целочисленное деление на ноль 
}

int main(int argc, char** argv) {
    std::string mode = argc > 1 ? argv[1] : "";

    if (mode == "array") { bad_array(); return 0; }
    if (mode == "leak")  { leak();      return 0; }
    if (mode == "cond")  { bad_cond(1, 2); return 0; }
    if (mode == "null")  { null_deref(); return 0; }
    if (mode == "div")   { div_zero_int(); return 0; }

    // штатный режим
    Calculator calc;
    double a, b; char op;
    while (std::cin >> a >> op >> b) {
        double r = calc.compute(a, b, op);
        calc.addEntry(a, b, op, r);
        std::cout << "= " << r << "\n";
    }
    calc.printHistory();
    return 0;
}
