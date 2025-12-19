"""Unit tests for lacrif.adcs."""

import unittest
from unittest.mock import patch, MagicMock
from plugins.modules.certsrv import run_module
from plugins.modules.certsrv_info import run_module as run_module_info

class TestCertsrv(unittest.TestCase):

    @patch("plugins.modules.certsrv.ADCSBase")
    def test_run_module(self, mock_adcs_class):
        with open("tests/certfnsh.asp", "r", encoding="utf-8") as f:
            content = f.read()
        
        # Mock l'instance ADCSBase
        mock_adcs = MagicMock()
        mock_adcs_class.return_value = mock_adcs
        
        # Mock la réponse de get_certfnsh
        mock_response_certfnsh = MagicMock()
        mock_response_certfnsh.status_code = 200
        mock_response_certfnsh.content = content.encode('utf-8')
        mock_adcs.get_certfnsh.return_value = mock_response_certfnsh
        
        # Mock search_reqid
        mock_adcs.search_reqid.return_value = '10408'
        
        # Mock la réponse de get_certnew
        mock_response_certnew = MagicMock()
        mock_response_certnew.status_code = 200
        mock_response_certnew.content = b"-----BEGIN CERTIFICATE-----\nMIIDXTCCAkWgAwIBAgIQC\n-----END CERTIFICATE-----"
        mock_adcs.get_certnew.return_value = mock_response_certnew

        result = run_module(
            params={
                'url': "https://localhost/certsrv",
                'username': "DOMAIN\\srv_adcs",
                'password': "P@ssw0rd!",
                'mode': "newreq",
                'certrequest': "-----BEGIN CERTIFICATE REQUEST-----MIIC2zCCAcMCAQAwSzELMAkGA1U-----END CERTIFICATE REQUEST-----\n",
                'certattrib': "CertificateTemplate:ServerWeb",
                'targetstoreflags': "0",
                'savecert': "yes"
            }
        )

        self.assertEqual(result['reqid'], '10408')
        self.assertIn("-----BEGIN CERTIFICATE-----", result['certificate'])
        self.assertIn("-----END CERTIFICATE-----", result['certificate'])

class TestCertsrvInfo(unittest.TestCase):

    @patch("plugins.modules.certsrv_info.ADCSBase")
    def test_run_module(self, mock_adcs_class):
        # Mock l'instance ADCSBase
        mock_adcs = MagicMock()
        mock_adcs_class.return_value = mock_adcs
        
        # Mock la réponse de get_certnew
        mock_response_certnew = MagicMock()
        mock_response_certnew.status_code = 200
        mock_response_certnew.content = b"-----BEGIN CERTIFICATE-----\nMIIDXTCCAkWgAwIBAgIQC\n-----END CERTIFICATE-----"
        mock_adcs.get_certnew.return_value = mock_response_certnew

        result = run_module_info(
            params={
                'url': "https://localhost/certsrv",
                'username': "DOMAIN\\srv_adcs",
                'password': "P@ssw0rd!",
                'reqid': "10408"
            }
        )

        self.assertEqual(result['reqid'], '10408')
        self.assertIn("-----BEGIN CERTIFICATE-----", result['certificate'])
        self.assertIn("-----END CERTIFICATE-----", result['certificate'])

if __name__ == '__main__':
    unittest.main()