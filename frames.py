from PIL import Image
import streamlit as st


class Frames:

    def __init__(self, mainObj=None, MainWin=None,
                 wWidth=0, wHeight=0,
                 function=None, Object=None,
                 xAxis=0, yAxis=0):

        self.xAxis = xAxis
        self.yAxis = yAxis
        self.MainObj = mainObj
        self.callingObj = Object
        self.method = function
        self.image = None

    def setCallObject(self, obj):
        self.callingObj = obj

    def setMethod(self, function):
        self.method = function

    def quitProgram(self, window=None):
        st.warning("Close the browser tab to exit the application.")

    def getFrames(self):
        return self

    def unhide(self):
        pass

    def hide(self):
        pass

    def removeComponent(self):
        pass

    def readImage(self, img):
        self.image = img

    def displayImage(self, caption="MRI Image"):
        if self.image is not None:
            st.image(
                self.image,
                caption=caption,
                use_container_width=True
            )

    def NextWindow(self, methodToExecute=None):

        if methodToExecute:
            methodToExecute()

        elif self.method:
            self.method()

        if self.callingObj:

            try:
                img = self.callingObj.getImage()

                if img is not None:

                    if not isinstance(img, Image.Image):
                        img = Image.fromarray(img)

                    st.image(
                        img,
                        caption="Processed Image",
                        use_container_width=True
                    )

                    st.success("Processing completed successfully.")

            except Exception as e:
                st.error(f"Error: {e}")