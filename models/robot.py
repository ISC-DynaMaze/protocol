from typing import Annotated, Optional, Union

from pydantic import Field

from models.base import RequestBase, ResponseBase


class RobotRequestBase(RequestBase):
    type: str


class RobotResponseBase(ResponseBase):
    type: str


class PanTiltRequest(RobotRequestBase):
    type = "bot-pan-tilt-req"
    pan: Optional[float] = None
    tilt: Optional[float] = None


class CameraPhotoRequest(RobotRequestBase):
    type = "bot-cam-photo-req"


class CameraPhotoResponse(RobotResponseBase):
    type = "bot-cam-photo-res"


RobotRequest = Annotated[
    Union[
        PanTiltRequest,
        CameraPhotoRequest,
    ],
    Field(discriminator="type"),
]

RobotResponse = Annotated[Union[CameraPhotoResponse,], Field(discriminator="type")]
