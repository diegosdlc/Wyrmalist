extends Control

const Counter = preload("res://scripts/counter.gd")
var counter = Counter.new()

@onready var readout: Label = %Readout
@onready var increment_button: Button = %Increment

func _ready() -> void:
	counter.reset()
	increment_button.pressed.connect(_increment)
	_refresh()

func _increment() -> void:
	counter.increment()
	_refresh()

func _refresh() -> void:
	readout.text = str(counter.value)
