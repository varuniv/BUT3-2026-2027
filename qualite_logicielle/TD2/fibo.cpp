#include <cstdint>
inline std::uint64_t fibo(std::uint64_t n)
{
    return n<2 ? n : fibo_aux(0,1,n-2);
}

inline std::uint64_t fibo_aux(std::uint64_t fn1, std::uint64_t fn2, std::uint64_t n)
{
    auto result= fn1+fn2;
    while (n--)
    {
        fn1 = fn2;
        fn2 = result;
        result = fn1 + fn2;
    }
    return result;
}