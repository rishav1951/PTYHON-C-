#include <iostream>
#include <set>

int main() {
    std::multiset<int> ms;

    // 🔹 CREATE operations
    ms.insert(10);               // insert()
    ms.insert(20);
    ms.insert(10);               // duplicate allowed
    ms.emplace(30);              // emplace()

    std::cout << "After creation:\n";
    for (int val : ms)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 READ operations
    std::cout << "\nReading elements:\n";
    std::cout << "Count of 10: " << ms.count(10) << "\n";

    auto it = ms.find(20);
    if (it != ms.end())
        std::cout << "Found 20\n";

    std::cout << "All elements:\n";
    for (auto val : ms)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 UPDATE operations (erase + insert)
    std::cout << "\nUpdating one 10 to 15:\n";
    it = ms.find(10);
    if (it != ms.end()) {
        ms.erase(it);        // remove one instance
        ms.insert(15);       // insert updated value
    }

    std::cout << "After update:\n";
    for (int val : ms)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 DELETE operations
    std::cout << "\nDeleting all 20s:\n";
    ms.erase(20);            // removes all instances of 20

    std::cout << "After deletion:\n";
    for (int val : ms)
        std::cout << val << " ";
    std::cout << "\n";

    std::cout << "\nClearing multiset:\n";
    ms.clear();              // clear all elements

    std::cout << "Size after clear: " << ms.size() << "\n";

    return 0;
}