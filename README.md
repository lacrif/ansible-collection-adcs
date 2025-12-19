# Collection Lacrif Adcs

Ce dépôt contient la collection Ansible `lacrif.adcs`.

## Prérequis externes

Certains modules et plugins nécessitent des bibliothèques externes. Veuillez consulter
les prérequis pour chaque plugin ou module que vous utilisez dans la documentation.

## Contenu inclus

### Modules

- **certsrv** - Génère une demande de certificat dans ADCS
- **certsrv_info** - Récupère un certificat depuis ADCS

## Installation depuis GitHub

Pour installer cette collection directement depuis GitHub :

```bash
ansible-galaxy collection install git+https://github.com/lacrif/ansible-collection-adcs.git
```

Vous pouvez également l'inclure dans un fichier `requirements.yml` et l'installer via
`ansible-galaxy collection install -r requirements.yml` en utilisant le format suivant :

```yaml
collections:
  - name: https://github.com/lacrif/ansible-collection-adcs.git
    type: git
    version: main
```

Consultez [Utilisation des collections Ansible](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html)
pour plus de détails.

## Exemples d'utilisation

### Module certsrv

Le module `certsrv` permet de soumettre une demande de certificat à un serveur ADCS.

#### Variables disponibles

| Variable | Type | Requis | Défaut | Description |
|----------|------|--------|--------|-------------|
| `url` | string | Oui | - | URL du serveur ADCS (ex: `https://serveur/certsrv`) |
| `username` | string | Oui | - | Nom d'utilisateur pour l'authentification (format: `DOMAINE\utilisateur`) |
| `password` | string | Oui | - | Mot de passe de l'utilisateur |
| `certrequest` | string | Oui | - | Données de la demande de certificat au format PEM (CSR) |
| `mode` | string | Non | `newreq` | Mode de la requête |
| `certattrib` | string | Non | `CertificateTemplate:ServerWeb` | Attributs du certificat, notamment le modèle à utiliser |
| `targetstoreflags` | string | Non | `0` | Drapeaux du magasin cible |
| `savecert` | string | Non | `yes` | Indicateur pour sauvegarder le certificat |

#### Exemple de playbook

```yaml
---
- name: Demander un certificat auprès d'ADCS
  hosts: localhost
  gather_facts: false
  
  tasks:
    - name: Soumettre une demande de certificat
      lacrif.adcs.certsrv:
        url: "https://ca.exemple.local/certsrv"
        username: "DOMAINE\\srv_adcs"
        password: "MotDePasseSecurise!"
        certrequest: |
          -----BEGIN CERTIFICATE REQUEST-----
          MIIC2zCCAcMCAQAwSzELMAkGA1UEBhMCRlIxDzANBgNVBAgMBkZyYW5jZTEPMA0G
          A1UEBwwGUGFyaXMxGjAYBgNVBAMMEXNlcnZldXIuZXhlbXBsZS5mcg==
          -----END CERTIFICATE REQUEST-----
        mode: "newreq"
        certattrib: "CertificateTemplate:WebServer"
        targetstoreflags: "0"
        savecert: "yes"
      register: cert_result

    - name: Afficher l'ID de la requête
      debug:
        msg: "ID de la requête : {{ cert_result.objects.reqid }}"

    - name: Afficher le certificat obtenu
      debug:
        msg: "{{ cert_result.objects.certificate }}"
```

#### Valeurs de retour

- `reqid` : L'identifiant de la requête de certificat dans ADCS
- `certificate` : Le certificat émis au format PEM

### Module certsrv_info

Le module `certsrv_info` permet de récupérer un certificat déjà émis depuis le serveur ADCS en utilisant son ID de requête.

#### Variables disponibles

| Variable | Type | Requis | Défaut | Description |
|----------|------|--------|--------|-------------|
| `url` | string | Oui | - | URL du serveur ADCS (ex: `https://serveur/certsrv`) |
| `username` | string | Oui | - | Nom d'utilisateur pour l'authentification (format: `DOMAINE\utilisateur`) |
| `password` | string | Oui | - | Mot de passe de l'utilisateur |
| `reqid` | string | Oui | - | Identifiant de la requête de certificat |

#### Exemple de playbook

```yaml
---
- name: Récupérer un certificat depuis ADCS
  hosts: localhost
  gather_facts: false
  
  tasks:
    - name: Obtenir un certificat existant
      lacrif.adcs.certsrv_info:
        url: "https://ca.exemple.local/certsrv"
        username: "DOMAINE\\srv_adcs"
        password: "MotDePasseSecurise!"
        reqid: "10408"
      register: cert_info

    - name: Afficher le certificat
      debug:
        msg: "{{ cert_info.objects.certificate }}"

    - name: Sauvegarder le certificat dans un fichier
      copy:
        content: "{{ cert_info.objects.certificate }}"
        dest: "/tmp/certificat_{{ cert_info.objects.reqid }}.cer"
```

#### Valeurs de retour

- `reqid` : L'identifiant de la requête de certificat
- `certificate` : Le certificat au format PEM

### Exemple complet : Workflow de génération de certificat

```yaml
---
- name: Workflow complet de génération de certificat
  hosts: localhost
  gather_facts: false
  
  vars:
    adcs_url: "https://ca.exemple.local/certsrv"
    adcs_username: "DOMAINE\\srv_adcs"
    adcs_password: "{{ vault_adcs_password }}"
    cert_common_name: "application.exemple.local"
    
  tasks:
    - name: Générer une clé privée
      community.crypto.openssl_privatekey:
        path: "/tmp/{{ cert_common_name }}.key"
        size: 2048
        type: RSA

    - name: Générer une CSR
      community.crypto.openssl_csr:
        path: "/tmp/{{ cert_common_name }}.csr"
        privatekey_path: "/tmp/{{ cert_common_name }}.key"
        common_name: "{{ cert_common_name }}"
        country_name: "FR"
        state_or_province_name: "Ile-de-France"
        locality_name: "Paris"
        organization_name: "MonEntreprise"
        organizational_unit_name: "IT"

    - name: Lire le contenu de la CSR
      slurp:
        src: "/tmp/{{ cert_common_name }}.csr"
      register: csr_content

    - name: Soumettre la demande de certificat à ADCS
      lacrif.adcs.certsrv:
        url: "{{ adcs_url }}"
        username: "{{ adcs_username }}"
        password: "{{ adcs_password }}"
        certrequest: "{{ csr_content.content | b64decode }}"
        certattrib: "CertificateTemplate:WebServer"
      register: cert_request

    - name: Sauvegarder le certificat
      copy:
        content: "{{ cert_request.objects.certificate }}"
        dest: "/tmp/{{ cert_common_name }}.crt"

    - name: Afficher l'ID de la requête
      debug:
        msg: "Certificat généré avec succès. ID de requête : {{ cert_request.objects.reqid }}"
```

## Licence

GNU General Public License v3.0 ou ultérieure.

Consultez [LICENSE](https://www.gnu.org/licenses/gpl-3.0.txt) pour voir le texte complet.
