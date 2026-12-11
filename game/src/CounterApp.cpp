#include "CounterApp.h"
#include "WaveshareTouch.h"
#include <cstdio>

void CounterApp::Start() {
    counter_.Reset();
    auto* control = button.Get();
    if (control) {
        control->AddOnClickCallback([this]() {
            counter_.Increment();
            Refresh();
        });
    }
    Refresh();
    WaveshareTouch::Start();
}

void CounterApp::Update() {
    WaveshareTouch::Update();
}

void CounterApp::Refresh() {
    auto* label = readout.Get();
    if (!label) return;
    char value[16];
    std::snprintf(value, sizeof(value), "%lu",
                  static_cast<unsigned long>(counter_.Value()));
    label->SetText(value);
}
