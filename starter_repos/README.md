# Starter Repositories

To (re)generate Project Alpha in any checkout that includes the MADAR template and recipe, run:

```bash
./scripts/create-project-alpha.sh
```

If `starter_repos/project-alpha` already exists and you want to recreate it:

```bash
FORCE=1 ./scripts/create-project-alpha.sh
```

You can also create to a custom path:

```bash
./scripts/create-project-alpha.sh /tmp/project-alpha
```
