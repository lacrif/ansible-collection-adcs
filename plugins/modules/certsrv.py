# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible_collections.lacrif.adcs.plugins.module_utils.adcs_base import ADCSBase

DOCUMENTATION = r'''
---
module: certsrv

short_description: Generate Certificate Request Template in ADCS

description: 
  - Generate a Certificate Request Template in Active Directory Certificate Services (ADCS).

options:
    url: 
        description: Url of ADCS server
        default: '*'
        required: true
        type: str
    username: 
        description: Username to connect to ADCS server
        default: '*'
        required: true
        type: str
    password: 
        description: Password to connect to ADCS server
        default: '*'
        required: true
        type: str
        no_log: true
    certrequest: 
        description: Certificate request data
        required: true
        type: str
        no_log: true
    mode: 
        description: Mode of the request
        required: false
        type: str
        default: 'newreq'
    certattrib: 
        description: Certificate attributes
        required: false
        type: str
        default: 'CertificateTemplate:ServerWeb'
    targetstoreflags: 
        description: Target store flags
        required: false
        type: str
        default: '0'
    savecert: 
        description: Save certificate flag
        required: false
        type: str
        default: 'yes'
author:
  - Lacrif
'''

EXAMPLES = r'''
- name: 'Create first configuration items'
  lacrif.adcs.certsrv:
    url: "https://localhost/certsrv"
    username: "DOMAIN\\srv_adcs"
    password: "P@ssw0rd!"
    mode: "newreq"
    certrequest: "-----BEGIN CERTIFICATE REQUEST-----MIIC2zCCAcMCAQAwSzELMAkGA1U-----END CERTIFICATE REQUEST-----\n"
    certattrib: "CertificateTemplate:ServerWeb"
    targetstoreflags: "0"
    savecert: "yes"
'''

from ansible.errors import AnsibleError
from ansible.module_utils.basic import AnsibleModule

def run_module(params=None):
    # define available arguments/parameters a user can pass to the module
    argument_spec = dict(
        url=dict(type='str', required=True),
        username=dict(type='str', required=True),
        password=dict(type='str', required=True, no_log=True),
        certrequest=dict(type='str', required=True, no_log=True),
        mode=dict(type='str', required=False, default='newreq'),
        certattrib=dict(type='str', required=False, default='CertificateTemplate:ServerWeb'),
        targetstoreflags=dict(type='str', required=False, default='0'),
        savecert=dict(type='str', required=False, default='yes'),
    )
    # the AnsibleModule object will be our abstraction working with Ansible
    is_direct_call = params is not None
    if not is_direct_call:
        module = AnsibleModule(
            argument_spec=argument_spec,
            supports_check_mode=False
        )

    result = dict(
        reqid='',
        certificate=''
    )

    try:
        if is_direct_call:
            module_params = params
        else:
            module_params = module.params

        adcs = ADCSBase(module_params['url'], module_params['username'], module_params['password'])

        response = adcs.get_certfnsh(
            mode=module_params['mode'], 
            certrequest=module_params['certrequest'], 
            certattrib=module_params['certattrib'], 
            targetstoreflags=module_params['targetstoreflags'], 
            savecert=module_params['savecert'],
            verify=False
        )
        
        if response.status_code != 200:
            raise AnsibleError(f"Erreur lors de la requête HTTP : {response.status_code} - {response.reason}")
        
        result['reqid'] = adcs.search_reqid(response.content.decode('utf-8'))
        
        if result['reqid'] != 0:
            response = adcs.get_certnew(   
                reqid=result['reqid'],
                verify=False
            )

            if response.status_code != 200:
                raise AnsibleError(f"Erreur lors de la requête HTTP : {response.status_code} - {response.reason}")
            
            result['certificate'] = response.content.decode('utf-8')
            if is_direct_call:
                return result
            module.exit_json(changed=True, objects=result)
        else:
            raise AnsibleError("Erreur : Impossible de trouver le modèle de certificat dans la page HTML.")
                
    except AnsibleError as e:
        if is_direct_call:
            raise
        module.fail_json(msg=str(e))

def main():
    run_module()

if __name__ == '__main__':
    main()