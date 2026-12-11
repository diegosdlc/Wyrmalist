#include "WaveshareTouch.h"

#if defined(WYRMALIST_WAVESHARE) && !defined(DEKI_EDITOR)
#include <deki/Engine.h>
#include <deki/Time.h>
#include <deki/providers/IInputSystem.h>
#include <deki/LogSystem.h>
#include "DekiI2C.h"
#include "DekiGPIO.h"

namespace WaveshareTouch {
namespace {
constexpr uint8_t address = 0x5A;
constexpr int resetPin = 40;
constexpr int interruptPin = 11;
constexpr int resolution = 466;
DekiI2c::IDekiI2C* bus = nullptr;
bool initialized = false;
bool pressed = false;
int x = 0, y = 0;
uint32_t lastPoll = 0;

bool readRegister(uint16_t reg, uint8_t* data, size_t count) {
    const uint8_t selector[] = {static_cast<uint8_t>(reg >> 8),
                               static_cast<uint8_t>(reg)};
    return bus->WriteRead(address, selector, sizeof(selector), data, count);
}
}

void Start() {
    if (initialized) return;
    bus = DekiI2c::DekiI2C::GetBus(0);
    auto* gpio = DekiGpio::DekiGPIO::GetCurrent();
    if (!bus || !gpio) {
        DEKI_LOG_ERROR("Wyrmalist CST9217: no I2C bus or GPIO");
        return;
    }
    gpio->SetOutput(resetPin, false);
    Deki::Time::Delay(10);
    gpio->Write(resetPin, true);
    Deki::Time::Delay(50);
    gpio->SetInput(interruptPin, DekiGpio::Pull::Up);

    // Waveshare CST9217 reference uses command 0xD101 then reads chip info.
    const uint8_t command[] = {0xD1, 0x01};
    if (!bus->WriteRaw(address, command, sizeof(command))) {
        DEKI_LOG_ERROR("Wyrmalist CST9217: command failed");
        return;
    }
    Deki::Time::Delay(10);
    uint8_t info[4] = {};
    if (!readRegister(0xD204, info, sizeof(info))) {
        DEKI_LOG_ERROR("Wyrmalist CST9217: no chip response");
        return;
    }
    const unsigned chip = (unsigned(info[3]) << 8) | info[2];
    if (chip != 0x9217) {
        DEKI_LOG_ERROR("Wyrmalist CST9217: unexpected chip 0x%04x", chip);
        return;
    }
    initialized = true;
    DEKI_LOG_INFO("Wyrmalist CST9217: chip 0x%04x ready", chip);
}

void Update() {
    if (!initialized) return;
    const auto now = Deki::Time::GetTime();
    if (now - lastPoll < 20) return;
    lastPoll = now;
    uint8_t report[10] = {};
    // 16-bit register and one-finger report, per Waveshare's driver.
    // Keep the previous pointer state on an invalid ACK, as the BSP does.
    if (!readRegister(0xD000, report, sizeof(report)) || report[6] != 0xAB)
        return;
    auto* input = Deki::Engine::GetInstance().GetInputSystem();
    if (!input) return;
    const bool down = (report[5] & 0x7F) != 0 && (report[0] & 0x0F) == 0x06;
    if (down) {
        const int nextX = (int(report[1]) << 4) | (report[3] >> 4);
        const int nextY = (int(report[2]) << 4) | (report[3] & 0x0F);
        if (nextX >= resolution || nextY >= resolution) return;
        input->DispatchPointer(nextX, nextY, !pressed,
                               pressed && (nextX != x || nextY != y), false);
        x = nextX;
        y = nextY;
    } else if (pressed) {
        input->DispatchPointer(x, y, false, false, true);
    }
    pressed = down;
}
}
#else
namespace WaveshareTouch {
void Start() {}
void Update() {}
}
#endif
