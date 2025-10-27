from amadeus.client.decorator import Decorator
from amadeus.ordering.transfer_orders import Transfers


class TransferOrder(Decorator, object):
    def __init__(self, client, order_id):
        """TODO: Implement this function"""
        Decorator.__init__(self, client)
        self.order_id = order_id
