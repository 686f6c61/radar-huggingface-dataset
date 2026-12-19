# Ztx2437/cvpj-ground-cover-checkpoints

## Resumen

`Ztx2437/cvpj-ground-cover-checkpoints` es un repositorio de checkpoints de segmentación de cobertura del suelo (ground cover) entrenados desde inicialización aleatoria (sin pesos preentrenados) por el usuario Ztx2437. El objetivo es la segmentación semántica de imágenes aéreas en cuatro clases: `other`, `buildings`, `water` y `trees`, con entrenamiento exclusivo sobre el dataset sintético `emiliiia/SyntheWorld-Ground-Cover-4Class` (24.080 imágenes de entrenamiento y 6.020 de validación) y evaluación zero-shot sobre 946 imágenes aéreas reales del reto de Kaggle Ground Cover Segmentation Challenge.

El repositorio no contiene un único modelo, sino una familia de checkpoints (V1, V4-B, V5-A, V5-B y V5-C) con arquitecturas de segmentación tipo U-Net con módulos axiales y de atención, en el rango de 18,9 M a 23,2 M de parámetros. La propuesta técnica más destacable es el enfoque sim-to-real: modelos entrenados únicamente con datos sintéticos que logran una puntuación pública de 0,67508 en el leaderboard de Kaggle mediante un ensemble con routing por clase y test-time augmentation.

Es relevante ahora porque demuestra que es posible obtener segmentación aérea competitiva sin datos reales etiquetados, lo que reduce drásticamente el coste de anotación en teledetección y aplicaciones de cartografía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentación semántica; variantes `v5_strip_axial`, `v5_convnext_axial`, `ibn_strip_unet`, `res_aspp` (width `w48`) |
| Parametros totales | 18,90 M (V4-B) a 23,24 M (V5-B y V5-C) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; el ensemble usa logits en FP16) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con fichero `SHA256SUMS.txt` para verificación de integridad |

## Arquitectura y entrenamiento

Los checkpoints emplean arquitecturas de segmentación semántica tipo encoder-decoder con bloques axiales (`v5_strip_axial`, `v5_convnext_axial`), U-Net con Instance Batch Normalization (`ibn_strip_unet`) y un backbone residual con ASPP (`res_aspp`). Todos los modelos se entrenaron desde cero, sin inicialización preentrenada, sobre el dataset sintético `emiliiia/SyntheWorld-Ground-Cover-4Class` (revisión `809a459`), con 24.080 imágenes de entrenamiento y 6.020 de validación, y cuatro clases (`0=other`, `1=buildings`, `2=water`, `3=trees`) más una clase de ignorado (`255`).

Las recetas de entrenamiento incorporan técnicas de sim-to-real: `sim2real_v3`, `class_radiometry_v2`, Copy-Paste específico para la clase agua (`p=0.50`), `water_crop=0.35`, aumentos de escala, Mosaic, FACT, EMA y SWA (Stochastic Weight Averaging). El ensemble final (`T5`) combina `v5b_best`, `v5b_swa`, `v4b_best`, `v4b_swa` y `v1_best` con `--adaptive-scales --tta 8`, routing por clase con `--logit-norm std`, pesos por modelo y reglas de post-procesado (`--class-bias`, `--min-area-bldg 100`, `--min-area-water 40`).

## Capacidades

- Segmentación semántica de imágenes aéreas en 4 clases: `other`, `buildings`, `water` y `trees`.
- Generalización zero-shot desde dominio sintético a imágenes aéreas reales (sim-to-real).
- Inferencia con test-time augmentation (`tta 8`) y escalas adaptativas (`--adaptive-scales`).
- Soporte de ensemble con routing por clase y logits normalizados (`--logit-norm std`).
- Post-procesado con sesgos por clase y filtrado por área mínima de edificios y agua.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Cartografía automática de cobertura del suelo: el modelo clasifica píxeles en edificios, agua, árboles y otras categorías sobre ortofotos aéreas, lo que permite generar mapas de uso del suelo sin anotación manual previa.
- Monitorización de masas de agua: la clase `water` se refuerza con Copy-Paste y recorte específico (`water_crop=0.35`), lo que resulta útil para seguimiento de embalses, inundaciones o cambios en riberas.
- Detección de edificaciones en zonas en desarrollo: la clase `buildings` con filtrado por área mínima (`--min-area-bldg 100`) permite descartar falsos positivos pequeños en inventarios de construcción.
- Inventario forestal y cobertura arbórea: la clase `trees` permite estimar superficie arbolada en entornos urbanos y periurbanos para planificación ambiental.
- Pipeline de sim-to-real en teledetección: sirve como referencia reproducible para entrenar modelos de segmentación únicamente con datos sintéticos y evaluarlos sobre imágenes reales, reduciendo el coste de etiquetado.
- Participación en competiciones o benchmarks de segmentación aérea: el ensemble documentado (`T5`) alcanza 0,67508 público en el leaderboard de Kaggle, por lo que puede usarse como punto de partida o baseline competitivo.
- Análisis de cambios multitemporales: al ser un modelo ligero (18,9-23,2 M de parámetros), puede ejecutarse en lotes sobre series temporales de ortofotos para detectar variaciones en cobertura.

## Benchmarks y rendimiento

Resultados publicados en la model card (Dice sobre SyntheWorld 6.020 `clean` / media 9 vistas, y leaderboard de Kaggle, público / privado):

| Checkpoint | Familia | Parametros | SyntheWorld clean / 9-view | Kaggle Public / Private |
|---|---|---:|---:|---:|
| `v5c_best.pt`, `v5c_swa.pt` | V5-C | 23,24 M | 0,9729 / 0,9476 | 0,66958 / 0,65882 |
| `v5b_best.pt`, `v5b_swa.pt` | V5-B | 23,24 M | 0,9735 / 0,9465 | 0,65137 / 0,63760 |
| `v5a_best.pt` | V5-A | 22,06 M | 0,9685 / 0,9414 | 0,59879 / 0,61018 |
| `v4b_best.pt`, `v4b_swa.pt` | V4-B | 18,90 M | 0,9713 / 0,9486 | 0,62294 / 0,61460 |
| `v1_best.pt` | V1 | 19,09 M | 0,9763 / — | 0,45308 / 0,46054 |

Ensemble `T5` (`#59963641`): público 0,67508 / privado 0,66624, lo que supone +9,75 / +8,85 puntos porcentuales sobre el mejor V4 (`0,57760 / 0,57777`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,9-23,2 M de parámetros en FP32 los pesos ocupan aproximadamente 75-93 MB, y en FP16 unos 38-46 MB, por lo que la memoria dominante será la de las activaciones según la resolución de entrada.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: PyTorch (los checkpoints son `.pt`); no se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia interna del propio repositorio, la comparativa entre checkpoints (V1, V4-B, V5-A, V5-B, V5-C) se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; el rendimiento en dominios reales distintos al del reto de Kaggle puede degradarse (el salto de 0,9763 en validación sintética a 0,45308 en Kaggle de V1 ilustra la brecha sim-to-real).
- Las métricas de Kaggle corresponden a un reto concreto con 946 imágenes de test; no hay garantía de generalización a otras regiones, sensores o resoluciones.
- No se especifica la resolución de entrada ni los detalles de preprocesado, lo que dificulta reproducir la inferencia fuera del pipeline del autor.
- El ensemble `T5` depende de routing por clase, sesgos y filtros de área ajustados al leaderboard, por lo que puede estar sobreajustado a la distribución del reto.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni soporte.
- No hay información sobre sesgos geográficos, temporalidad de las imágenes ni clases no representadas (solo 4 clases).
- La clase `water` recibe tratamiento específico (Copy-Paste, recorte y sesgo), lo que puede introducir desequilibrios en escenarios donde el agua no sea relevante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ztx2437/cvpj-ground-cover-checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/emiliiia/SyntheWorld-Ground-Cover-4Class
- Competición de Kaggle: https://www.kaggle.com/competitions/ground-cover-segmentation-challenge-by-duality-ai-lunate-ai
