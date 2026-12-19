extends SceneTree

func _init() -> void:
	var scene: PackedScene = load("res://scenes/main/main.tscn")
	var main: Node = scene.instantiate()
	root.add_child(main)
	for i in range(90):
		await physics_frame
	assert(main.player != null)
	assert(main.money == 50)
	main.player.position = Vector3(2.6, 0.1, 2.6)
	main._interact()
	assert(main.brewing > 0.0)
	for i in range(150):
		await physics_frame
	assert(main.has_coffee)
	main.player.position = Vector3(0.6, 0.1, 4.6)
	main._interact()
	assert(main.served == 1)
	assert(main.money == 62)
	print("CAFE SIM SMOKE TEST PASSED")
	quit()
