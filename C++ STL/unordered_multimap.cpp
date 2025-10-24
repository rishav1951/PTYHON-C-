#include <iostream>
#include <unordered_map>
#include <string>

int main() {
    std::unordered_multimap<std::string, int> umm;

    // 🔹 CREATE operations
    umm.insert({"apple", 10});
    umm.insert({"banana", 20});
    umm.insert({"apple", 15}); // duplicate key
    umm.emplace("cherry", 30);

    std::cout << "After creation:\n";
    for (const auto& [key, value] : umm)
        std::cout << key << ": " << value << "\n";

    // 🔹 READ operations
    std::cout << "\nReading 'apple' entries:\n";
    auto range = umm.equal_range("apple");
    for (auto it = range.first; it != range.second; ++it)
        std::cout << it->first << ": " << it->second << "\n";

    std::cout << "\nCount of 'apple': " << umm.count("apple") << "\n";

    auto it = umm.find("banana");
    if (it != umm.end())
        std::cout << "\nFound 'banana': " << it->second << "\n";

    // 🔹 UPDATE operations (erase + insert)
    std::cout << "\nUpdating one 'apple' entry to 50:\n";
    it = umm.find("apple");
    if (it != umm.end()) {
        umm.erase(it); // remove one instance
        umm.insert({"apple", 50}); // insert updated value
    }

    std::cout << "After update:\n";
    for (const auto& [key, value] : umm)
        std::cout << key << ": " << value << "\n";

    // 🔹 DELETE operations
    std::cout << "\nDeleting all 'banana' entries:\n";
    umm.erase("banana"); // removes all instances of 'banana'

    std::cout << "After deletion:\n";
    for (const auto& [key, value] : umm)
        std::cout << key << ": " << value << "\n";

    std::cout << "\nClearing entire unordered_multimap...\n";
    umm.clear(); // clear all

    std::cout << "Size after clear: " << umm.size() << "\n";

    return 0;
}