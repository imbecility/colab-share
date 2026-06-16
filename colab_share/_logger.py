"""
Централизованный логгер для библиотеки colab_share.

Управление детализацией:

import logging
logging.getLogger('colab_share').setLevel(logging.DEBUG)
"""
import logging

logger = logging.getLogger('colab_share')

if not logger.handlers:
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter('[%(name)s] %(levelname)s: %(message)s'))
    logger.addHandler(_handler)
    logger.setLevel(logging.WARNING)
