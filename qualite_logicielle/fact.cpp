#include <iostream>
#include <cstdint>


std::uint64_t fact_rec( std::uint64_t n )
{
  return n < 2 ? 1 : n * fact_rec( n - 1 );
}


std::uint64_t fact( std::uint64_t n )
{
  std::uint64_t r = 1;

  for( std::uint64_t i = 2 ; i <= n ; ++i )
  {
    r *= i;
  }

  return r;
}


int main()
{
  std::cout << "fact_rec(8)=" << fact_rec( 8 ) << std::endl;
  std::cout << "fact(8)=" << fact( 8 ) << std::endl;

  return 0;
}
