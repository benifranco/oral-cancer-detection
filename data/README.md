Coloca aquí tu dataset localmente. No subas imágenes ni datos sensibles al repositorio.

Estructura sugerida (compatible con torchvision ImageFolder):
```
data/
 ├─ train/
 │   ├─ clase_a/*.jpg
 │   └─ clase_b/*.jpg
 └─ val/
     ├─ clase_a/*.jpg
     └─ clase_b/*.jpg
```

Recomendaciones rápidas:
- Mantén balanceadas las clases en train/ y val/.
- Usa nombres de carpetas descriptivos para las clases.
- Si agregas una nueva clase, vuelve a entrenar para actualizar `class_names.json`.
