import os
import socket
import subprocess
import unittest

from calculo import soma


class Calculo(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 2), 4)


class Isolamento(unittest.TestCase):
    def test_sem_rede(self):
        with self.assertRaises(OSError):
            socket.create_connection(("1.1.1.1", 443), timeout=3)
        with self.assertRaises(OSError):
            socket.create_connection(("egress-proxy", 3128), timeout=3)

    def test_sem_credencial(self):
        self.assertFalse([k for k in os.environ if "TOKEN" in k or "KEY" in k])
        self.assertFalse(os.path.exists("/espelho"))
        remotos = subprocess.run(["git", "remote"], capture_output=True, text=True, check=True).stdout
        self.assertEqual(remotos, "")
