extends Node3D
## Cafe Sim foundation: first-person village, cafe terrace, coffee machine
## interaction, one customer. Built from the approved GLB assets.

const MODELS := {
	"cafe": "res://assets/models/cafe_building.glb",
	"house": "res://assets/models/village_house.glb",
	"tree": "res://assets/models/tree.glb",
	"machine": "res://assets/models/coffee_machine.glb",
	"counter": "res://assets/models/counter_register.glb",
	"table": "res://assets/models/table_chair.glb",
	"cup": "res://assets/models/coffee_cup.glb",
	"customer": "res://assets/models/customer.glb",
}

var player: CharacterBody3D
var camera: Camera3D
var yaw := 0.0
var pitch := -0.08
var money := 50
var has_coffee := false
var brewing := 0.0
var served := 0

var hud_label: Label
var prompt_label: Label
var joy_base: ColorRect
var joy_knob: ColorRect
var joy_touch := -1
var look_touch := -1
var joy_origin := Vector2.ZERO
var joy_vector := Vector2.ZERO
var running := false

var machine_pos := Vector3(2.6, 0, 1.2)
var customer_pos := Vector3(0.6, 0, 3.4)
var cup_node: Node3D


func _ready() -> void:
	_build_environment()
	_build_village()
	_build_player()
	_build_hud()
	_update_hud("Selamat datang di Cafe Sim! Dekati mesin kopi, lalu tekan INTERACT.")


func _mat(color: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.roughness = 0.9
	return m


func _box(parent: Node, pos: Vector3, size: Vector3, color: Color, collide := false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = size
	mesh.material = _mat(color)
	mi.mesh = mesh
	mi.position = pos
	parent.add_child(mi)
	if collide:
		var body := StaticBody3D.new()
		var shape := CollisionShape3D.new()
		var box := BoxShape3D.new()
		box.size = size
		shape.shape = box
		body.position = pos
		body.add_child(shape)
		parent.add_child(body)
	return mi


func _place(key: String, pos: Vector3, rot_y := 0.0, scale := 1.0) -> Node3D:
	var scene: PackedScene = load(MODELS[key])
	var node: Node3D = scene.instantiate()
	node.position = pos
	node.rotation.y = rot_y
	node.scale = Vector3.ONE * scale
	add_child(node)
	return node


func _blocker(pos: Vector3, size: Vector3) -> void:
	var body := StaticBody3D.new()
	var shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = size
	shape.shape = box
	body.position = pos
	body.add_child(shape)
	add_child(body)


func _build_environment() -> void:
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.light_energy = 1.15
	sun.shadow_enabled = true
	add_child(sun)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.45, 0.75, 0.95)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.85, 1.0)
	e.ambient_light_energy = 0.65
	env.environment = e
	add_child(env)


func _build_village() -> void:
	# Ground, road, hills
	_box(self, Vector3(0, -0.1, 0), Vector3(60, 0.2, 44), Color(0.36, 0.72, 0.30), true)
	_box(self, Vector3(0, 0.01, 6.5), Vector3(60, 0.04, 3.4), Color(0.85, 0.78, 0.62))
	_box(self, Vector3(0, 0.02, 2.6), Vector3(9, 0.05, 5.5), Color(0.90, 0.82, 0.66))
	for i in range(5):
		var hill := MeshInstance3D.new()
		var cone := CylinderMesh.new()
		cone.top_radius = 0.0
		cone.bottom_radius = 7.0 + i * 1.5
		cone.height = 5.0 + i
		cone.radial_segments = 9
		cone.material = _mat(Color(0.30, 0.62, 0.34))
		hill.mesh = cone
		hill.position = Vector3(-24 + i * 12, 2.2, -20)
		add_child(hill)

	# Cafe, house, trees (approved assets)
	_place("cafe", Vector3(-2.5, 0, -2.5))
	_blocker(Vector3(-2.5, 1.5, -2.5), Vector3(6.2, 3.2, 5.2))
	_place("house", Vector3(8.5, 0, -3.5), -0.15, 0.95)
	_blocker(Vector3(8.5, 1.2, -3.5), Vector3(3.6, 2.6, 3.2))
	_place("house", Vector3(-11, 0, -4), 0.2, 0.85)
	_blocker(Vector3(-11, 1.1, -4), Vector3(3.2, 2.4, 2.8))
	for pos in [Vector3(-7.5, 0, 1), Vector3(4.5, 0, -5.5), Vector3(12, 0, 1.5),
			Vector3(-13, 0, 3), Vector3(14, 0, -6), Vector3(-5, 0, -8)]:
		_place("tree", pos, randf() * TAU, randf_range(0.9, 1.3))
		_blocker(pos + Vector3(0, 0.6, 0), Vector3(0.5, 1.2, 0.5))

	# Terrace: counter with register + coffee machine, tables, customer
	_place("counter", Vector3(2.6, 0, 0.2), PI)
	_blocker(Vector3(2.6, 0.6, 0.2), Vector3(2.6, 1.2, 1.0))
	_place("machine", machine_pos + Vector3(0, 1.19, -0.55), PI, 0.9)
	_place("table", Vector3(-0.6, 0, 3.2), 0.4)
	_place("table", Vector3(3.8, 0, 3.6), -0.7)
	_place("customer", customer_pos, PI)
	cup_node = _place("cup", machine_pos + Vector3(-0.55, 1.19, -0.35))
	cup_node.visible = false


func _build_player() -> void:
	player = CharacterBody3D.new()
	player.position = Vector3(0, 0.1, 8.5)
	var shape := CollisionShape3D.new()
	var capsule := CapsuleShape3D.new()
	capsule.radius = 0.35
	capsule.height = 1.7
	shape.shape = capsule
	shape.position.y = 0.9
	player.add_child(shape)
	camera = Camera3D.new()
	camera.position.y = 1.62
	camera.fov = 72
	player.add_child(camera)
	add_child(player)
	yaw = 0.15


func _build_hud() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	hud_label = Label.new()
	hud_label.position = Vector2(18, 14)
	hud_label.add_theme_font_size_override("font_size", 30)
	hud_label.add_theme_color_override("font_color", Color.WHITE)
	hud_label.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.6))
	hud_label.add_theme_constant_override("shadow_offset_x", 2)
	hud_label.add_theme_constant_override("shadow_offset_y", 2)
	layer.add_child(hud_label)

	prompt_label = Label.new()
	prompt_label.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	prompt_label.position = Vector2(-400, -150)
	prompt_label.size = Vector2(800, 50)
	prompt_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	prompt_label.add_theme_font_size_override("font_size", 28)
	prompt_label.add_theme_color_override("font_color", Color(1, 0.95, 0.75))
	layer.add_child(prompt_label)

	joy_base = ColorRect.new()
	joy_base.color = Color(1, 1, 1, 0.18)
	joy_base.size = Vector2(170, 170)
	joy_base.visible = false
	layer.add_child(joy_base)
	joy_knob = ColorRect.new()
	joy_knob.color = Color(1, 1, 1, 0.45)
	joy_knob.size = Vector2(70, 70)
	joy_knob.visible = false
	layer.add_child(joy_knob)

	var interact := Button.new()
	interact.text = "INTERACT"
	interact.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	interact.position = Vector2(-230, -170)
	interact.size = Vector2(200, 90)
	interact.add_theme_font_size_override("font_size", 30)
	interact.pressed.connect(_interact)
	layer.add_child(interact)

	var run := Button.new()
	run.text = "RUN"
	run.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	run.position = Vector2(-230, -280)
	run.size = Vector2(200, 80)
	run.add_theme_font_size_override("font_size", 28)
	run.button_down.connect(func() -> void: running = true)
	run.button_up.connect(func() -> void: running = false)
	layer.add_child(run)


func _update_hud(message: String) -> void:
	hud_label.text = "Cafe Sim   Uang: $%d   Pelanggan dilayani: %d" % [money, served]
	prompt_label.text = message


func _near(pos: Vector3, dist: float) -> bool:
	var flat_player := Vector2(player.position.x, player.position.z)
	return flat_player.distance_to(Vector2(pos.x, pos.z)) < dist


func _interact() -> void:
	if brewing > 0.0:
		return
	if has_coffee and _near(customer_pos, 2.4):
		has_coffee = false
		money += 12
		served += 1
		_update_hud("Pelanggan senang! +$12. Buat kopi lagi di mesin kopi.")
	elif not has_coffee and _near(machine_pos, 2.6):
		brewing = 2.0
		_update_hud("Mesin kopi menyeduh...")
	elif has_coffee:
		_update_hud("Kamu membawa kopi. Dekati pelanggan, lalu tekan INTERACT.")
	else:
		_update_hud("Dekati mesin kopi di meja kasir, lalu tekan INTERACT.")


func _unhandled_input(event: InputEvent) -> void:
	var vp := get_viewport().get_visible_rect().size
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed:
			if t.position.x < vp.x * 0.45 and joy_touch == -1:
				joy_touch = t.index
				joy_origin = t.position
				joy_vector = Vector2.ZERO
				joy_base.position = joy_origin - joy_base.size / 2
				joy_knob.position = joy_origin - joy_knob.size / 2
				joy_base.visible = true
				joy_knob.visible = true
			elif look_touch == -1:
				look_touch = t.index
		else:
			if t.index == joy_touch:
				joy_touch = -1
				joy_vector = Vector2.ZERO
				joy_base.visible = false
				joy_knob.visible = false
			if t.index == look_touch:
				look_touch = -1
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if d.index == joy_touch:
			var offset := d.position - joy_origin
			if offset.length() > 70.0:
				offset = offset.normalized() * 70.0
			joy_vector = offset / 70.0
			joy_knob.position = joy_origin + offset - joy_knob.size / 2
		elif d.index == look_touch:
			yaw -= d.relative.x * 0.005
			pitch = clamp(pitch - d.relative.y * 0.005, -1.2, 1.2)
	elif event is InputEventKey and event.pressed and not event.echo:
		if event.keycode == KEY_E:
			_interact()


func _physics_process(delta: float) -> void:
	if brewing > 0.0:
		brewing -= delta
		if brewing <= 0.0:
			has_coffee = true
			cup_node.visible = true
			_update_hud("Kopi jadi! Antarkan ke pelanggan di depan kafe.")

	var input_vec := joy_vector
	if Input.is_key_pressed(KEY_A):
		input_vec.x -= 1.0
	if Input.is_key_pressed(KEY_D):
		input_vec.x += 1.0
	if Input.is_key_pressed(KEY_W):
		input_vec.y -= 1.0
	if Input.is_key_pressed(KEY_S):
		input_vec.y += 1.0
	if Input.is_key_pressed(KEY_LEFT):
		yaw += delta * 1.8
	if Input.is_key_pressed(KEY_RIGHT):
		yaw -= delta * 1.8
	if input_vec.length() > 1.0:
		input_vec = input_vec.normalized()

	var speed := 7.0 if (running or Input.is_key_pressed(KEY_SHIFT)) else 4.2
	var basis_yaw := Basis(Vector3.UP, yaw)
	var dir := (basis_yaw * Vector3(input_vec.x, 0, input_vec.y))
	player.velocity.x = dir.x * speed
	player.velocity.z = dir.z * speed
	player.velocity.y = -9.8 if not player.is_on_floor() else -0.5
	player.move_and_slide()
	player.position.x = clamp(player.position.x, -16, 16)
	player.position.z = clamp(player.position.z, -10, 12)
	player.rotation.y = yaw
	camera.rotation.x = pitch
