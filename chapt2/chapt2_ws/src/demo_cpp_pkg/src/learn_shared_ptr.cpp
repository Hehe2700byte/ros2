#include <iostream>
#include <memory>

int main()
{
    auto p1 = std::make_shared<std::string>("This is a str");
    std::cout << "p1_num:" << p1.use_count() << "address:" << p1.get() << std::endl;
    auto p2 = p1;
    std::cout << "p1_num:" << p1.use_count() << "address:" << p1.get() << std::endl;
    std::cout << "p2_num:" << p2.use_count() << "address:" << p2.get() << std::endl;
    p1.reset();
    std::cout << "p1_num:" << p1.use_count() << "address:" << p1.get() << std::endl;
    std::cout << "p2_num:" << p2.use_count() << "address:" << p2.get() << std::endl;
    return 0;
}