#Q6: Write a Python OpenGL program using GLFW to create a window with a custom background color.


#solution
import glfw
from OpenGL.GL import *

def main():

    # Initialize GLFW
    if not glfw.init():
        print("Failed to initialize GLFW")
        return

    # Request OpenGL 3.3 Core Profile
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)     #OpenGL version 3
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)     #OpenGL 3.3
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)   #core profile

    # Create window
    window = glfw.create_window(800, 600, "OpenGL 3.3 Core (Python)", None, None)   #create_window(width, height, title, monitor, share)

    if not window:
        print("Failed to create window")
        glfw.terminate()
        return

    # Make OpenGL context current
    glfw.make_context_current(window)

    # Define viewport
    glViewport(0, 0, 800, 600)

    # Main render loop
    while not glfw.window_should_close(window):

        # Clear screen
        glClearColor(0.1, 0.2, 0.3, 1.0)   #Red .. Green .. Blue .. Alpha 
        glClear(GL_COLOR_BUFFER_BIT)       #Clear

        # Swap buffers
        glfw.swap_buffers(window)

        # Process events
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()