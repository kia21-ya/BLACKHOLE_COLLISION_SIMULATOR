
#ALL THE IMPORTS SECTION

import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
import sys


#DEFINING THE WINDOW SIZE

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

#MAIN FUNCTION

def compile_test_shaders():
    """Compiles a basic shader just to prove that everything is working"""
    vertex_shader = """
    #version 330 core
    layout (location = 0) in vec2 aPos;
    layout (location = 1) in vec2 aTexCoors:
    out vec2 TexCoords;
    void main() {
        gl_Position = vec4(aPos, 0.0, 1.0);
        TexCoords = aTexCoords;
    }
    """


    fragment_shader = """
    #version 330 core
    out vec4 FragColor;
    in vec2 TexCoords;
    void main() {
        //Output the gradient based on the UV coordinations
        FragColor = vec4(TexCoords.x, TexCoords.y, 0.5, 1.0);
        }
        """


    return compileProgram(
        compileShader(vertex_shader, GL_VERTEX_SHADER),
        compileShader(fragment_shader, GL_FRAGMENT_SHADER)
    )


def setup_quad():
    """Creates a full-screen rectangle using two triangles."""
    # X, Y (Positions)  |  U, V (Texture Coordinates)
    quad_vertices = np.array([
        -1.0,  1.0,       0.0, 1.0, # Top-left
        -1.0, -1.0,       0.0, 0.0, # Bottom-left
         1.0, -1.0,       1.0, 0.0, # Bottom-right

        -1.0,  1.0,       0.0, 1.0, # Top-left
         1.0, -1.0,       1.0, 0.0, # Bottom-right
         1.0,  1.0,       1.0, 1.0  # Top-right
    ], dtype=np.float32)


    vao = glGenVertexArrays(1)
    vbo = glGenBuffers(1)

    # YOU MUST BIND THE VAO FIRST!
    glBindVertexArray(vao)

    # NOW LOAD THE DATA
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, quad_vertices.nbytes, quad_vertices, GL_STATIC_DRAW)
    glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 4 * quad_vertices.itemsize, ctypes.c_void_p(0))
    glEnableVertexAttribArray(0)


    glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, 4 * quad_vertices, ctypes.c_void_p(2*quad_vertices.itemsize))
    glEnableVertexAttribArray(1)


    glBindBuffer(GL_ARRAY_BUFFER, 0)
    glBindVertexArray(0)


    return vao


def main():
    if not glfw.init():
        sys.exit()



    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)


    window = glfw.create_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Binary Black Hole -Block 2", None, None)
    if not window:
        glfw.terminate()
        sys.exit(1)

    glfw.make_context_current(window)


    shader_program = compile_test_shaders()
    quad_vao = setup_quad()
    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)


        glUseProgram(shader_program)
        glBindVertexArray(quad_vao)
        glDrawArrays(GL_TRIANGLES, 0, 6)
        glfw.swap_buffers(window)
        glfw.poll_vents()

    glfw.terminate()

if __name__ == "__main__":
    main()