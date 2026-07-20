# product-manager

Enterprise / multi-project **Product Manager (PM)** skill suite for AI coding agents.

Independent project skill pack — **not** part of `solaris-skill-hub`.  
Install as an AionUI **external skill repository**, then enable per agent via matrix / symlink.

## Skills

| Skill | Role |
|-------|------|
| `pm` | Router — intent → sub-skill |
| `pm-init` | Enterprise-root tree init / migration |
| `pm-sub-init` | Nested platform/vehicle project init |
| `pm-update` | Write SSOT at current layer |
| `pm-sub-update` | Child update + parent summary + conflict gate |
| `pm-sum` | Fragment extract (confirm before SSOT) |
| `pm-risk` | Cross-domain adversarial risk review |
| `pm-sync` | Cheap consistency lint |
| `pm-status` | Read-only context load |

## Layout

```
skills/
  pm/
  pm-init/
  ...
```

`skill_roots: ["skills"]` for AionUI external install.

## AionUI registration (example)

```json
{
  "id": "product-manager",
  "name": "Solaris-star/product-manager",
  "url": "https://github.com/Solaris-star/product-manager",
  "skill_roots": ["skills"],
  "default_install_dir": "product-manager",
  "skill_names": [
    "pm", "pm-init", "pm-risk", "pm-status",
    "pm-sub-init", "pm-sub-update", "pm-sum", "pm-sync", "pm-update"
  ]
}
```

Then update the external repo and symlink agent dirs, e.g.:

```bash
ln -sfn ~/.aionui-web/skills/product-manager/pm ~/.hermes/skills/pm
```

## Design notes

- **SSOT**: each layer’s `project_status.md` is the only truth source.
- **Write discipline**: source tag → changelog → git commit.
- **pm-sum ≠ write**: confirm first, then `pm-update` / `pm-sub-update`.
- Industry adversarial cards (ADAS, …) ship under `pm-init/references/industries/`.

## License

MIT
