from fastcs.launch import launch

from fastcs_tristan import __version__

from .controllers.odin.tristan_odin_controller import TristanOdinController
from .controllers.tristan_controller import TristanController

launch(
    controller_classes=[TristanController, TristanOdinController], version=__version__
)
