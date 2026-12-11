#!/usr/bin/env python3
"""Generate a fresh Deki project with the engine's own CLI and scene tools."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("editor", type=Path)
parser.add_argument("project", type=Path)
args = parser.parse_args()
editor = args.editor.resolve()
project = args.project.resolve()
root = Path(__file__).resolve().parents[1]
if project.exists():
    raise SystemExit(f"Refusing to overwrite existing project: {project}")
project.parent.mkdir(parents=True, exist_ok=True)

def run(*argv, capture=False):
    result = subprocess.run([str(editor), *map(str, argv)], check=True,
                            text=True, stdout=subprocess.PIPE if capture else None)
    if capture:
        print(result.stdout)
        return result.stdout

def tool(name, params=None):
    output = run("--headless", "--tool", name, "--args",
                 json.dumps(params or {}), project, capture=True)
    # Logs can precede JSON. Select the outer result object rather than
    # assuming stdout contains only JSON.
    decoder = json.JSONDecoder()
    for i, char in enumerate(output):
        if char == "{":
            try:
                value, _ = decoder.raw_decode(output[i:])
            except ValueError:
                continue
            if isinstance(value, dict) and ("objects" in value or "result" in value):
                return value.get("result", value)
    raise RuntimeError(f"No JSON object from {name}")

run("--new-project", project.name, project.parent)
shutil.copytree(root / "game/src", project / "src", dirs_exist_ok=True)
run("--build-code", project)

objects = tool("list_objects")["objects"]
hello = next(obj["id"] for obj in objects if obj["name"] == "Hello")
sky = next((obj["id"] for obj in objects if obj["name"] == "Sky"), None)
steps = []

def step(name, params=None, alias=None):
    value = {"tool": name, "args": params or {}}
    if alias:
        value["as"] = alias
    steps.append(value)

def ref(name):
    return "${" + name + ".id}"

def prop(obj, component, name, value):
    step("set_property", {"object_id": obj, "component_type": component,
                          "property_name": name, "value": value})

def add(obj, component):
    step("add_component", {"object_id": obj, "component_type": component})

def pos(obj, x, y):
    step("set_position", {"object_id": obj, "x": x, "y": y})

text = "Deki2D::TextComponent"
shape = "Deki2D::ShapeComponent"
collider = "DekiInput::InputCollider"
button = "Deki2D::ButtonComponent"
# Reuse the starter font at its original 16 px size. Deki 0.50.1 can
# retain its baked GUID when a different font size is set via scene tools.
# Keeping the original size avoids a dangling asset during export.
step("rename_object", {"object_id": hello, "name": "Readout"})
pos(hello, 0, 2.0)
for k, v in {"text": "0", "align": "Center", "width": 10, "height": 3,
             "fontSize": 16, "sortingOrder": 10, "color": "#FFFFFFFF"}.items():
    prop(hello, text, k, v)
step("duplicate_object", {"object_id": hello, "name": "Title", "x": 0, "y": 5}, "title")
prop(ref("title"), text, "text", "WYRMALIST")
prop(ref("title"), text, "fontSize", 16)
step("create_object", {"name": "Increment"}, "button")
pos(ref("button"), 0, -2.0)
add(ref("button"), shape)
for k, v in {"width": 9, "height": 3, "cornerRadius": 0.45,
             "color": "#356B56FF", "sortingOrder": 5}.items():
    prop(ref("button"), shape, k, v)
add(ref("button"), collider)
prop(ref("button"), collider, "width", 9)
prop(ref("button"), collider, "height", 3)
add(ref("button"), button)
prop(ref("button"), button, "inputCollider", ref("button"))
step("duplicate_object", {"object_id": hello, "name": "Button label",
                           "x": 0, "y": -2.0}, "label")
prop(ref("label"), text, "text", "+1")
prop(ref("label"), text, "fontSize", 16)
step("create_object", {"name": "CounterApp"}, "app")
add(ref("app"), "CounterApp")
prop(ref("app"), "CounterApp", "readout", hello)
prop(ref("app"), "CounterApp", "button", ref("button"))
step("save_scene")
script = project.parent / (project.name + "-scene-steps.json")
script.write_text(json.dumps(steps, indent=2), encoding="utf-8")
run("--headless", "--script", script, project)
run("--verify-scenes", project)
run("--render-scenes", project)
