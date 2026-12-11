#include "../game/src/CounterState.h"
#include <cassert>
int main() {
    CounterState c;
    assert(c.Value() == 0);
    c.Increment();
    assert(c.Value() == 1);
    c.Increment();
    assert(c.Value() == 2);
    c.Reset();
    assert(c.Value() == 0);
}
