# pylint: disable=E1101

import pyray as pr
import numpy as np


class Cube:
	def __init__(self, size, center, face_color):
		self.size			= size
		self.center			= center
		self.face_color		= face_color
		self.orientation	= np.eye(3)  # Identity matrix representing initial rotation

		# Initialize empty lists for models and updated face colors
		self.model = None
		self.gen_meshe(size)
		# Create and position the meshes
		self.create_model()
	
	def gen_meshe(self, scale: tuple):
		#Create the central cube mesh
		self.mesh = pr.gen_mesh_cube(*scale)

	def create_model(self):
		self.model = pr.load_model_from_mesh(self.mesh)
		self.model.transform = pr.matrix_translate(self.center[0], self.center[1], self.center[2])


class Rubik:
	def __init__(self) -> None:
		# cublets with 6 stickers each
		self.cublets: list[list[Cube]] = []
		self.generate_rubik(2)

	def generate_rubik(self, size: float):
		colors = [pr.WHITE, pr.BLUE, pr.ORANGE, pr.RED, pr.YELLOW, pr.GREEN]
		offset = size - 0.7	# spacing between cubes
		size_z = size * 0.9, size * 0.9, size * 0.1
		size_x = size * 0.9, size * 0.1, size * 0.9
		size_y = size * 0.1, size * 0.9, size * 0.9

		for x in range(3):
			for y in range(3):
				for z in range(3):
					# color of a face: black if inside, otherwise assign one of the predefined colors
					face_colors = [
						pr.BLACK if z != 2 else colors[0],  # Front
						pr.BLACK if z != 0 else colors[1],  # Back
						pr.BLACK if x != 2 else colors[2],  # Right
						pr.BLACK if x != 0 else colors[3],  # Left
						pr.BLACK if y != 2 else colors[4],  # Top
						pr.BLACK if y != 0 else colors[5],  # Bottom
					]
					# Center
					center_position = np.array([
							(x - 1) * offset,
							(y - 1) * offset,
							(z - 1) * offset
						])
					center = Cube((size, size, size), center_position, pr.BLACK)

					# Position of each face, calculated relatively to the center
					front_pos	= np.array([center_position[0], center_position[1], center_position[2] + (size / 2)])
					front		= Cube(size_z, front_pos, face_colors[0])
					back_pos	= np.array([center_position[0], center_position[1], center_position[2] - (size / 2)])
					back		= Cube(size_z, back_pos, face_colors[1])
					right_pos	= np.array([center_position[0] + (size / 2), center_position[1], center_position[2]])
					right		= Cube(size_y, right_pos, face_colors[2])
					left_pos	= np.array([center_position[0] - (size / 2), center_position[1], center_position[2]])
					left		= Cube(size_y, left_pos, face_colors[3])
					top_pos		= np.array([center_position[0], center_position[1] + (size / 2), center_position[2]])
					top			= Cube(size_x, top_pos, face_colors[4])
					bottom_pos	= np.array([center_position[0], center_position[1] - (size / 2), center_position[2]])
					bottom		= Cube(size_x, bottom_pos, face_colors[5])

					self.cublets.append([center, front, back, right, left, top, bottom])

		return self.cublets
		