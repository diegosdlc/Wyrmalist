#pragma once
#include <deki/Engine.h>
#include <deki/reflection/ObjectRef.h>
#include "ButtonComponent.h"
#include "TextComponent.h"
#include "CounterState.h"

DEKI_CATEGORY("Wyrmalist")
DEKI_DESCRIPTION("A portable increment button and counter.")
class CounterApp : public Deki::Component {
public:
    DEKI_EXPORT
    Deki::ObjectRef<Deki2D::TextComponent> readout;
    DEKI_EXPORT
    Deki::ObjectRef<Deki2D::ButtonComponent> button;
    void Start() override;
    void Update() override;
private:
    void Refresh();
    CounterState counter_;
};
