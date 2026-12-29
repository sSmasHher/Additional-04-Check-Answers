#include <cmath>
#include <iomanip>
#include <iostream>
using namespace std;
int main() {
  double firstSide, secondSide, thirdSide;
  double half, area;
  cin >> firstSide >> secondSide >> thirdSide;
  half = (firstSide + secondSide + thirdSide) / 2;
  area = sqrt(half * (half - firstSide) *
      (half - secondSide) * (half - thirdSide));
  cout << fixed << setprecision(6)
      << 2 * area / firstSide << " "
      << 2 * area / secondSide << " "
      << 2 * area / thirdSide << endl;
}

