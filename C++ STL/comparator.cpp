//Lets understand comparator first.
struct Compare {
    bool operator()(const pair<int, string>& a, const pair<int, string>& b) {
        return a.first > b.first;   // min-heap based on first       a.first < b.first;  max-heap
    }
};

What are a and b?
    a and b are two elements from the heap (i.e., from the priority_queue) that are being compared to decide their relative priority.
When are a and b passed?
    They are passed internally by the heap during operations like:
    push() — when inserting a new element.
    pop() — when removing the top element.
    top() — when accessing the highest-priority element.
   
The heap uses the comparator to maintain the correct order.

Example:
priority_queue<pair<int, string>, vector<pair<int, string>>, Compare> pq;
pq.push({5, "apple"});
pq.push({2, "banana"});
pq.push({8, "cherry"});

During these insertions, the heap will:
Compare {5, "apple"} and {2, "banana"} → since 5 > 2, {2, "banana"} has higher priority.
Compare {2, "banana"} and {8, "cherry"} → since 2 < 8, {2, "banana"} stays on top.
So pq.top() will return {2, "banana"}.

Min-Heap of Integers    priority_queue<int, vector<int>, greater<int>> pq;
Max-Heap of Integers    priority_queue<int, vector<int>> pq; //Default or priority_queue<int, vector<int>, less<int>> pq;

struct Comparator {
    bool operator()(const pair<int, string>& a, const pair<int, string>& b) const {
        if (a.first != b.first)
            return a.first < b.first;
        return a.second < b.second;
    }
};

priority_queue<pair<int, pair<int, string>>, vector<pair<int, pair<int, string>>>, Compare> pq;
e.g.
struct Compare {
    bool operator()(const pair<int, pair<int, string>>& a, const pair<int, pair<int, string>>& b) {
        return a.second.first > b.second.first; // min-heap based on second.first
      //return a.second.first < b.second.first; // max-heap based on second.first
    }
};

Note: Sequential container me sort ke time comparator pass karte hai, while jo associative hai declare ke time hi pass kar sakte hai q ki order to preserve nhi hota h.


// DECLARE
Standard Ways:
priority_queue<Type, Container, Comparator> pq;

priority_queue<Type> pq; // max-heap by default
priority_queue<Type, greater<int>> pq;  //min-Heap
std::priority_queue<int, std::vector<int>, std::greater<int>> minHeap;  //min-Heap

FUNCTION:
push(x)
pop()
top()
empty()
size()

//DEMONSTRATION
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    priority_queue<int, vector<int>, greater<int>> pq;

    pq.push(10);
    pq.push(30);
    pq.push(20);
    pq.push(5);
    pq.push(1);

    while (!pq.empty()) {
        cout << pq.top() << " "; // prints the smallest element
        pq.pop();
    }

    return 0;
}