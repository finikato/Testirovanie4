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

int main() {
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
