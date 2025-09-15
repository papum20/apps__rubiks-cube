# pylint: disable=E1101

import pyray as pr
import configs
from rubik import Rubik


pr.init_window( configs.window_w, configs.window_h,
			   "Building a Rubik's Cube" )

rubik_cube = Rubik()


pr.set_target_fps( configs.fps )


while not pr.window_should_close():

	# update camera position, based on user input
	pr.update_camera(configs.camera, pr.CameraMode.CAMERA_ORBITAL)

	pr.begin_drawing()
	pr.clear_background(pr.RAYWHITE)

	pr.begin_mode_3d(configs.camera)
	pr.draw_grid(20, 1.0)

	# Draw each cublet of the Rubik's cube
	for i, cublet in enumerate(rubik_cube.cublets):
		print(f"Cublet {i}: ${cublet}")
		for cube_part in cublet:
			position = pr.Vector3(cublet[0].center[0], cublet[0].center[1], cublet[0].center[2])
			print(cublet[0].center)
			if cube_part.model:
				pr.draw_model(cube_part.model, position, 2, cube_part.face_color)

	pr.end_mode_3d()
	pr.end_drawing()

pr.close_window()
