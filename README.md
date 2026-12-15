# New-Research-Project-2

Weather Studio is a Python-based tool developed for Autodesk Maya that allows artists to create, customize, and animate weather and environmental effects.

My goal for Research Project 2 was to expand my original Assignment 2 weather tool into something more comprehensive and interactive. I wanted to give artists more creative control over their environments while reducing the amount of manual work required in Maya.

I switched from my animation tool to Weather Studio because it aligns more closely with my interests and is something I can see myself using in future projects. After experimenting with AI-assisted animation and experiencing its limitations, I realized that I much prefer animating manually as it gives me greater creative control. I wanted to focus on developing a tool that supports my creative process rather than replaces It.

What I Added:

Wind can now interact with objects in the scene, with adjustable settings that determine how they move and respond.

Reworked the entire GUI with a more organized layout, improved navigation, and a wider range of controls.

Added a selection of customizable sky presets to establish different moods and atmospheres.

Introduced different particle presets with adjustable colors and appearance settings to accommodate various artistic styles.

Developed a system that automatically animates the time of day based on the user's preferences, eliminating the need to manually animate sky transitions.

How to Run It?

Because the tool contains a large amount of code and embedded assets, pasting the entire script into Maya's Script Editor may cause freezing or performance issues.
Download the weather_studio.py file from this repository.

Installation

Download the Weather_Studio_Maya_Launch.zip file.

Extract the ZIP file to any location on your computer.

Make sure launch_weather_studio.py and weather_studio_full.py are in the same folder.

Open Autodesk Maya.

Go to Windows > General Editors > Script Editor.

Switch to the Python tab.

Paste the following code:

import runpy
import os

folder = r"C:\Path\To\Weather_Studio_Maya_Launch"

runpy.run_path(
    os.path.join(folder, "launch_weather_studio.py")
)

Replace C:\Path\To\Weather_Studio_Maya_Launch with the location where you extracted the files.

Execute the code to launch Weather Studio.

Example

If the folder is located in your Downloads directory, the path might look like this:

folder = r"C:\Users\YourUsername\Downloads\Weather_Studio_Maya_Launch"

Replace YourUsername with your Windows username.

Important Notes

Do not paste the entire Weather Studio script into Maya's Script Editor.

Keep the launcher and main Python script in the same folder.

You can extract the files anywhere on your computer, as long as the folder path in the code matches their location.

The launcher avoids pasting the large script directly into Maya, but performance may still depend on the complexity of your scene and the effects being generated.




One of the biggest things I learned throughout this project is that AI is not as intelligent. While it can be a helpful tool, it often struggles to follow specific instructions and understand artistic intentions. This experience also helped me understand the difference between using technology to support creativity and relying on it to replace creativity. With Weather Studio, I wanted to develop something that simplifies technical tasks while allowing artists to maintain full creative control over their work. I also learned that developing a tool is not only about adding functionality but also about considering how users interact with it. As the number of features increased, I realized the importance of organizing the interface in a way that remains accessible but also detailed.

What doesn't work yet:

The wind interaction system could benefit from more advanced physical behavior, particularly when working with complex objects. I would also like to test the tool across larger and more detailed scenes to better understand its performance and limitations.

What I Would Do Next:

A feature I would like to develop is character interaction with weather effects. For example, characters could leave footprints in accumulated snow, displace snow as they walk through it, or create splashes and ripples when stepping into puddles. I would also like rain particles to respond to contact with characters and objects.
