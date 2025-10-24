#include <iostream>
#include <map>
#include <string>

int main() {
    std::multimap<std::string, int> mm;

    // 🔹 CREATE operations
    mm.insert({"apple", 10});               // insert()
    mm.insert(std::make_pair("banana", 20)); // insert with make_pair
    mm.emplace("apple", 15);                // emplace()

    std::cout << "After creation:\n";
    for (const auto& [key, value] : mm)
        std::cout << key << ": " << value << "\n";

    // 🔹 READ operations
    std::cout << "\nReading 'apple' entries using equal_range:\n";
    auto range = mm.equal_range("apple");
    for (auto it = range.first; it != range.second; ++it)
        std::cout << it->first << ": " << it->second << "\n";

    std::cout << "\nCount of 'apple': " << mm.count("apple") << "\n";

    auto it = mm.find("banana");
    if (it != mm.end())
        std::cout << "\nFound 'banana': " << it->second << "\n";

    // 🔹 UPDATE operations (erase + insert)
    std::cout << "\nUpdating one 'apple' entry to 50:\n";
    it = mm.find("apple");
    if (it != mm.end()) {
        mm.erase(it); // remove one instance
        mm.insert({"apple", 50}); // insert updated value
    }

    std::cout << "After update:\n";
    for (const auto& [key, value] : mm)
        std::cout << key << ": " << value << "\n";

    // 🔹 DELETE operations
    std::cout << "\nDeleting all 'banana' entries:\n";
    mm.erase("banana"); // erase by key

    std::cout << "After deletion:\n";
    for (const auto& [key, value] : mm)
        std::cout << key << ": " << value << "\n";

    std::cout << "\nDeleting by iterator (first 'apple'):\n";
    it = mm.find("apple");
    if (it != mm.end())
        mm.erase(it); // erase by iterator

    std::cout << "After iterator deletion:\n";
    for (const auto& [key, value] : mm)
        std::cout << key << ": " << value << "\n";

    std::cout << "\nClearing entire multimap...\n";
    mm.clear(); // clear all

    std::cout << "Size after clear: " << mm.size() << "\n";

    return 0;
}