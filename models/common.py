
from typing import Annotated, Union

from pydantic import Field

from models.robot import RobotRequest, RobotResponse


Request = Annotated[
    Union[
        RobotRequest,
    ],
    Field(discriminator="type")
]


Response = Annotated[
    Union[
        RobotResponse,
    ],
    Field(discriminator="type")
]
