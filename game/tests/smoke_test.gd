extends SceneTree

const Counter = preload("res://scripts/counter.gd")
const Main = preload("res://scenes/main.tscn")

func _initialize() -> void:
	call_deferred("_run")

func _run() -> void:
	var model = Counter.new()
	model.increment()
	model.increment()
	if model.value != 2:
		_fail("Counter model increments")
		return
	model.reset()
	if model.value != 0:
		_fail("Counter model reset")
		return
	var scene = Main.instantiate()
	root.add_child(scene)
	await process_frame
	var label: Label = scene.get_node("%Readout")
	var button: Button = scene.get_node("%Increment")
	if label.text != "0":
		_fail("Initial readout")
		return
	button.pressed.emit()
	button.pressed.emit()
	if label.text != "2":
		_fail("Button signal increments readout")
		return
	scene.queue_free()
	await process_frame
	var restarted = Main.instantiate()
	root.add_child(restarted)
	await process_frame
	if restarted.get_node("%Readout").text != "0":
		_fail("Scene restart resets counter")
		return
	print("PASS: model, button wiring and scene restart")
	quit(0)

func _fail(message: String) -> void:
	push_error("FAIL: " + message)
	quit(1)
