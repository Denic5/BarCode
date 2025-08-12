from .base import router as base_router
from .barcode import router as barcode_router
from .data import router as data_router

__all__ = ['base_router', 'barcode_router', 'data_router']
routers = [base_router, barcode_router, data_router]
