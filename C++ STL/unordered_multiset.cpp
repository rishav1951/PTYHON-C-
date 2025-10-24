#include <iostream>
#include <unordered_set>

int main() {
    std::unordered_multiset<int> ums;

    // 🔹 CREATE operations
    ums.insert(10);               // insert()
    ums.insert(20);
    ums.insert(10);               // duplicate allowed
    ums.emplace(30);              // emplace()

    std::cout << "After creation:\n";
    for (int val : ums)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 READ operations
    std::cout << "\nReading elements:\n";
    std::cout << "Count of 10: " << ums.count(10) << "\n";

    auto it = ums.find(20);
    if (it != ums.end())
        std::cout << "Found 20\n";

    std::cout << "All elements:\n";
    for (int val : ums)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 UPDATE operations (erase + insert)
    std::cout << "\nUpdating one 10 to 15:\n";
    it = ums.find(10);
    if (it != ums.end()) {
        ums.erase(it);        // remove one instance
        ums.insert(15);       // insert updated value
    }

    std::cout << "After update:\n";
    for (int val : ums)
        std::cout << val << " ";
    std::cout << "\n";

    // 🔹 DELETE operations
    std::cout << "\nDeleting all 20s:\n";
    ums.erase(20);            // removes all instances of 20

    std::cout << "After deletion:\n";
    for (int val : ums)
        std::cout << val << " ";
    std::cout << "\n";

    std::cout << "\nClearing unordered_multiset:\n";
    ums.clear();              // clear all elements

    std::cout << "Size after clear: " << ums.size() << "\n";

    return 0;
}