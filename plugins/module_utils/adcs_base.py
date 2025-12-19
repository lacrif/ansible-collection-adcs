# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import requests
from requests.auth import HTTPBasicAuth
import urllib3
import re

from ansible.errors import AnsibleError

class ADCSBase:
    def __init__(self, url, username, password):
        self.url = url
        self.username = username
        self.password = password
        self.disable_ssl_warnings()

    def disable_ssl_warnings(self):
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    def get_auth(self):
        return HTTPBasicAuth(self.username, self.password)

    def get_certfnsh(self, mode, certrequest, certattrib, targetstoreflags, savecert, verify=False):
        response = requests.post(
            url=self.url + "/certfnsh.asp",
            auth=self.get_auth(),
            verify=verify,
            data={
                'Mode': mode,
                'CertRequest': certrequest,
                'CertAttrib': certattrib,
                'TargetStoreFlags': targetstoreflags,
                'SaveCert': savecert
            }
        )
        return response

    def search_reqid(self, content):
        reqid = 0
        search_template = r"certnew.cer.ReqID=\d+&amp;Enc=b64"
        resultat = re.search(search_template, content)

        if resultat:
            reqid = resultat.group(0).split('=')[1].split('&')[0]

        return reqid

    def get_certnew(self, reqid, verify=False):
        response = requests.get(
            url=self.url + "/certnew.cer?ReqID=" + reqid + "&amp;Enc=b64",
            auth=self.get_auth(),
            verify=verify
        )
        return response