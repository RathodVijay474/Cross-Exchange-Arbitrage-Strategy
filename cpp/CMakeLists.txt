cmake_minimum_required(VERSION 3.20)
project(cross_exchange_arb_cpp LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

include_directories(include)

add_library(arb_core
  src/arbitrage_detector.cpp
  src/risk_checks.cpp
)

add_executable(arb_gateway src/main.cpp)
target_link_libraries(arb_gateway PRIVATE arb_core)

add_executable(arb_tests tests/test_detector.cpp)
target_link_libraries(arb_tests PRIVATE arb_core)

add_executable(arb_benchmark benchmarks/benchmark.cpp)
target_link_libraries(arb_benchmark PRIVATE arb_core)

enable_testing()
add_test(NAME arb_tests COMMAND arb_tests)
