# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
from grpc_frame import DeviceProxy, register_device_proxy

from .async_client import AsyncImageStreamClient
from image_server.server_grpc.client import ImageStreamClient
from image_server.server_grpc.image_stream_grpc_service import ImageStreamGrpcService


DEVICE_PROXY_NAME = 'ImageStreamDeviceClass'
DEVICE_PROXY_ALIASES = ['image_server']

register_device_proxy(
    DEVICE_PROXY_NAME,
    async_client_cls=AsyncImageStreamClient,
    sync_client_cls=ImageStreamClient,
    default_async_mode=False,
    aliases=DEVICE_PROXY_ALIASES,
)


__all__ = [
    "DeviceProxy",
    "AsyncImageStreamClient",
    "ImageStreamClient",
    "ImageStreamGrpcService",
]
