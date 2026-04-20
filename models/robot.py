from typing import Annotated, Optional, Union

from pydantic import BaseModel, Field


class RobotRequestBase(BaseModel):
    type: str


class RobotResponseBase(BaseModel):
    type: str


class PanTiltRequest(RobotRequestBase):
    type = "pan-tilt-req"
    pan: Optional[float] = None
    tilt: Optional[float] = None


class CameraPhotoRequest(RobotRequestBase):
    type = "camera-photo-req"


class CameraPhotoResponse(RobotResponseBase):
    type = "camera-photo-res"


RobotRequest = Annotated[
    Union[
        PanTiltRequest,
        CameraPhotoRequest,
    ],
    Field(discriminator="type"),
]

RobotResponse = Annotated[Union[CameraPhotoResponse,], Field(discriminator="type")]
