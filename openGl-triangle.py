#Q7: Write an OpenGL program using GLFW to draw a colored triangle using shaders and vertex buffers.

#solution
import glfw                     # Library used to create window and manage OpenGL context
from OpenGL.GL import *         # Import all OpenGL functions
import numpy as np              # Used for handling vertex data arrays


# -----------------------------
# Vertex data (triangle points)
# -----------------------------
# Three vertices representing a triangle (x , y , z)
vertices = np.array([
    -0.5, -0.5, 0.0,   # Left bottom vertex
     0.5, -0.5, 0.0,   # Right bottom vertex
     0.0,  0.5, 0.0    # Top vertex
], dtype=np.float32)   # Data type used by OpenGL


# -----------------------------
# Vertex Shader Source Code
# -----------------------------
# Responsible for processing vertex positions
vertex_shader_source = """
#version 330 core
layout (location = 0) in vec3 aPos;   // Input vertex position

void main()
{
    gl_Position = vec4(aPos, 1.0);    // Convert vertex to clip space
}
"""


# -----------------------------
# Fragment Shader Source Code
# -----------------------------
# Responsible for coloring pixels
fragment_shader_source = """
#version 330 core
out vec4 FragColor;                   // Output color

void main()
{
    FragColor = vec4(1.0, 0.5, 0.2, 1.0);   // Orange color
}
"""


# ---------------------------------------------------------
# Function to compile shader (vertex or fragment)
# ---------------------------------------------------------
def compile_shader(source, shader_type):

    shader = glCreateShader(shader_type)     # Create shader object
    glShaderSource(shader, source)           # Attach shader source code
    glCompileShader(shader)                  # Compile shader

    return shader                            # Return compiled shader


# ---------------------------------------------------------
# Function to create shader program
# ---------------------------------------------------------
def create_shader_program():

    # Compile vertex shader
    vertex_shader = compile_shader(vertex_shader_source, GL_VERTEX_SHADER)

    # Compile fragment shader
    fragment_shader = compile_shader(fragment_shader_source, GL_FRAGMENT_SHADER)

    program = glCreateProgram()               # Create shader program

    glAttachShader(program, vertex_shader)    # Attach vertex shader
    glAttachShader(program, fragment_shader)  # Attach fragment shader

    glLinkProgram(program)                    # Link shaders into one program

    glDeleteShader(vertex_shader)             # Delete vertex shader after linking
    glDeleteShader(fragment_shader)           # Delete fragment shader after linking

    return program                            # Return shader program


# ---------------------------------------------------------
# Main function
# ---------------------------------------------------------
def main():

    glfw.init()   # Initialize GLFW library

    # Set OpenGL version to 3.3
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)

    # Use OpenGL Core Profile
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)

    # Create window (width, height, title)
    window = glfw.create_window(800, 600, "First Triangle", None, None)

    # Make the OpenGL context current
    glfw.make_context_current(window)

    # Create shader program
    shader_program = create_shader_program()

    # Generate VAO (Vertex Array Object)
    VAO = glGenVertexArrays(1)

    # Generate VBO (Vertex Buffer Object)
    VBO = glGenBuffers(1)

    glBindVertexArray(VAO)                    # Bind VAO

    glBindBuffer(GL_ARRAY_BUFFER, VBO)        # Bind VBO to buffer target

    # Send vertex data to GPU
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    # Define vertex attribute layout
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 12, None)  #(location, 3values , Type, Normalize, Stride(float = 4 Bytes) , beginning)  

    # Enable vertex attribute
    glEnableVertexAttribArray(0)


    # -----------------------------------------------------
    # Rendering Loop
    # -----------------------------------------------------
    while not glfw.window_should_close(window):

        glClearColor(0.1, 0.2, 0.3, 1.0)      # Set background color
        glClear(GL_COLOR_BUFFER_BIT)          # Clear the screen

        glUseProgram(shader_program)          # Activate shader program

        glBindVertexArray(VAO)                # Bind VAO

        glDrawArrays(GL_TRIANGLES, 0, 3)      # Draw triangle
        # GL_TRIANGLES → drawing mode
        # 0 → starting index
        # 3 → number of vertices

        glfw.swap_buffers(window)             # Swap front/back buffers
        glfw.poll_events()                    # Process events

    glfw.terminate()                          # Terminate GLFW


# Run the program
main()