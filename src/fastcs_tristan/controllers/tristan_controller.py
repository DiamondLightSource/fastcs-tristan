import asyncio

from fastcs_odin.controllers import OdinController
from fastcs_odin.util import (
    create_odin_parameters,
)
from fastcs_tristan.controllers.odin.tristan_odin_controller import (
    TristanOdinController,
)

from fastcs_tristan.controllers.tristan_adapter_controller import (
    TristanAdapterController,
)
from fastcs_tristan.controllers.tristan_detector_controller import (
    TristanDetectorController,
)
from fastcs_tristan.controllers.zmq_connection_settings import ZeroMQConnectionSettings


class TristanController(OdinController):
    """A root ``Controller`` for an tristan control server."""

    def __init__(self, settings: ZeroMQConnectionSettings):
        super().__init__(settings)
        self.OD = TristanOdinController(settings)

    async def initialise(self):
        self.connection.open()
        response = await self.connection.get(f"{self.API_PREFIX}/tristan")
        trst_adapter_controller = TristanAdapterController(
            self.connection,
            create_odin_parameters(response),
            f"{self.API_PREFIX}/tristan",
            self._ios,
        )
        self.add_sub_controller("tristan", trst_adapter_controller)
        await asyncio.gather(self.OD.initialise(), trst_adapter_controller.initialise())
