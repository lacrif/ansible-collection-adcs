# Collection Lacrif Adcs

Ce dépôt contient la collection Ansible `lacrif.adcs`.

<!--start requires_ansible-->
<!--end requires_ansible-->

## Prérequis externes

Certains modules et plugins nécessitent des bibliothèques externes. Veuillez consulter
les prérequis pour chaque plugin ou module que vous utilisez dans la documentation.

## Contenu inclus

<!--start collection content-->
<!--end collection content-->

## Utilisation de cette collection

```bash
ansible-galaxy collection install lacrif.adcs
```

Vous pouvez également l'inclure dans un fichier `requirements.yml` et l'installer via
`ansible-galaxy collection install -r requirements.yml` en utilisant le format suivant :

```yaml
collections:
  - name: lacrif.adcs
```

Pour mettre à jour la collection vers la dernière version disponible, exécutez la commande suivante :

```bash
ansible-galaxy collection install lacrif.adcs --upgrade
```

Vous pouvez aussi installer une version spécifique de la collection, par exemple si vous
devez revenir à une version antérieure en cas de problème avec la dernière version
(merci de signaler tout problème dans ce dépôt). Utilisez la syntaxe suivante où `X.Y.Z`
peut être n'importe quelle [version disponible](https://galaxy.ansible.com/lacrif/adcs) :

```bash
ansible-galaxy collection install lacrif.adcs:==X.Y.Z
```

Consultez [Utilisation des collections Ansible](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html)
pour plus de détails.

## Notes de version

Consultez le [journal des modifications](https://github.com/ansible-collections/lacrif.adcs/tree/main/CHANGELOG.rst).

## Feuille de route

<!-- Optionnel. Incluez la feuille de route de cette collection et la stratégie de versionnement proposée. -->

## Plus d'informations

- [Forum de développement des collections Ansible](https://forum.ansible.com/c/project/collection-development/27)
- [Guide utilisateur Ansible](https://docs.ansible.com/ansible/devel/user_guide/index.html)
- [Guide développeur Ansible](https://docs.ansible.com/ansible/devel/dev_guide/index.html)
- [Liste de contrôle des collections Ansible](https://docs.ansible.com/ansible/devel/community/collection_contributors/collection_requirements.html)
- [Code de conduite de la communauté Ansible](https://docs.ansible.com/ansible/devel/community/code_of_conduct.html)
- [The Bullhorn (newsletter des contributeurs Ansible)](https://docs.ansible.com/ansible/devel/community/communication.html#the-bullhorn)
- [Actualités pour les mainteneurs](https://forum.ansible.com/tag/news-for-maintainers)

## Licence

GNU General Public License v3.0 ou ultérieure.

Consultez [LICENSE](https://www.gnu.org/licenses/gpl-3.0.txt) pour voir le texte complet.
