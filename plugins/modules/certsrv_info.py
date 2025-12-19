# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible_collections.lacrif.adcs.plugins.module_utils.adcs_base import ADCSBase

DOCUMENTATION = r'''
---
module: certsrv_info

short_description: Get Certificate in ADCS

description: 
  - Get a Certificate in Active Directory Certificate Services (ADCS).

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
    reqid: 
        description: Request ID of the certificate
        required: true
        type: str
author:
  - Lacrif
'''

EXAMPLES = r'''
- name: 'Get certificate information'
  lacrif.adcs.certsrv_info:
    url: "https://localhost/certsrv"
    username: "DOMAIN\\srv_adcs"
    password: "P@ssw0rd!"
    reqid: "10408"
'''

from ansible.errors import AnsibleError
from ansible.module_utils.basic import AnsibleModule

def run_module(params=None):
    # define available arguments/parameters a user can pass to the module
    argument_spec = dict(
        url=dict(type='str', required=True),
        username=dict(type='str', required=True),
        password=dict(type='str', required=True, no_log=True),
        reqid=dict(type='str', required=True),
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

        result['reqid'] = module_params['reqid']

        response = adcs.get_certnew(   
            reqid=result['reqid'],
            verify=False
        )

        if response.status_code != 200:
            raise AnsibleError(f"Erreur lors de la requête HTTP : {response.status_code} - {response.reason}")
        
        result['certificate'] = response.content.decode('utf-8')
        if is_direct_call:
            return result
        
        module.exit_json(changed=False, objects=result)

                
    except AnsibleError as e:
        if is_direct_call:
            raise
        module.fail_json(msg=str(e))

def main():
    run_module()

if __name__ == '__main__':
    main()