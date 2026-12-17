# VBoussot/ImpactSeg

## Resumen
ImpactSeg es un modelo de segmentación anatómica corporal multimodal desarrollado por VBoussot y construido sobre el framework KonfAI. Resuelve la tarea de segmentar 11 estructuras anatómicas del cuerpo en volúmenes médicos, y su rasgo diferencial es que un único modelo procesa tres modalidades de imagen: CBCT, RM y TC.

Arquitectónicamente es una UNet con encoder residual y enfoque 2.5D, con parches de `[1, 192, 192]` remuestreados a 3 mm de resolución. Se distribuye bajo licencia Apache 2.0 con un tamaño de repositorio de 5,0 GB y se integra mediante la librería `konfai` y el paquete `impact_seg_konfai`.

Es relevante porque unifica la segmentación de cuerpo completo en múltiples modalidades sin modelos separados, y está diseñado para ejecutarse en GPUs de consumo con gestión automática de batch según la VRAM libre. La model card advierte de que el modelo ha sido reemplazado por `HCedric/IMPACTSeg` (app `coarse-3d`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 2.5D con encoder residual |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (segmentación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería `konfai`) |

Otros datos técnicos: tamaño de parche `[1, 192, 192]`, remuestreo a 3 mm, 11 etiquetas de salida, 1 modelo en el ensemble, tamaño del repo 5,0 GB.

## Arquitectura y entrenamiento
El modelo emplea una UNet 2.5D con encoder residual que opera sobre parches 2D extraídos de volúmenes 3D, con un tamaño de parche de `[1, 192, 192]` y remuestreo a 3 mm. La naturaleza 2.5D implica procesar cortes individuales del volumen, lo que mantiene el uso de VRAM bajo y permite inferencia en GPUs de consumo.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de técnicas de alineación como RLHF o DPO. La model card cita el paper arXiv:2510.21358 como referencia técnica, y la imagen de ejemplo proviene del conjunto SAROS body regions (Cancer Imaging Archive, CC BY 3.0/4.0).

## Capacidades
- Segmentación anatómica corporal de 11 estructuras en volúmenes médicos.
- Soporte multimodal único para CBCT (tomografía computarizada de haz cónico), RM (resonancia magnética) y TC (tomografía computarizada).
- Procesamiento de volúmenes 3D de cuerpo completo mediante parches 2.5D.
- Gestión automática de batch en función de la VRAM libre del GPU.
- Ejecución mediante CLI (`impact-seg-konfai segment body`) y runner genérico (`konfai-apps infer`).
- Integración interactiva con 3D Slicer a través de SlicerKonfAI, con diálogo avanzado para ajustar tamaño de parche y batch.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio (es un modelo exclusivamente de imagen).

## Casos de uso
- Segmentación de cuerpo completo en TC: el modelo procesa un volumen TC completo (por ejemplo, 295 × 259 × 219 a 2 mm) en aproximadamente 7 segundos en una RTX PRO 5000, lo que lo hace adecuado para flujos clínicos o de investigación que requieren segmentación rápida de cuerpo entero.
- Planificación de radioterapia: la segmentación de 11 estructuras anatómicas sirve de base para delimitar órganos de riesgo y volúmenes objetivo, reutilizando un mismo modelo para TC y CBCT en el mismo pipeline.
- Análisis de resonancia magnética: al soportar RM además de TC, permite segmentar estudios de RM dentro de un flujo unificado sin cambiar de modelo ni de pipeline.
- Investigación con CBCT: la modalidad CBCT (habitual en planificación dental y de cabeza y cuello) puede segmentarse con el mismo modelo que TC y RM, simplificando estudios comparativos entre modalidades.
- Integración en 3D Slicer: mediante SlicerKonfAI, el modelo puede usarse de forma interactiva en el entorno de segmentación médica, ajustando tamaño de parche y batch desde el diálogo avanzado.
- Procesado por lotes en GPUs de consumo: con gestión automática de batch (hasta 160 en 8 GB de VRAM libre, 320 en 16 GB y 512 en 24 GB), es viable ejecutar segmentaciones en estaciones de trabajo con RTX 4090 o similares.
- Pipelines de investigación en imagen médica: el paquete `impact_seg_konfai` y el runner `konfai-apps` permiten automatizar la segmentación de volúmenes NIfTI en scripts reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (Dice, IoU, etc.) en la información disponible. La model card solo reporta datos de rendimiento de inferencia:

| VRAM libre | Batch (auto) | VRAM pico | Tiempo por caso |
|---|---|---|---|
| 8 GB | 160 | ~7 GB | no disponible |
| 16 GB | 320 | ~14 GB | no disponible |
| 24 GB | 512 | ~10 GB | ~7 s |

La medición se realizó sobre una NVIDIA RTX PRO 5000 (24 GB) con un TC de cuerpo completo de 295 × 259 × 219 a 2 mm. El consumo de RAM del sistema es de ~1,6 GB. La inferencia es compute-bound y el tiempo es en gran medida independiente del batch.

## Requisitos de hardware
- VRAM estimada: entre ~7 GB (8 GB libres, batch 160) y ~14 GB (16 GB libres, batch 320); con 24 GB libres el pico medido es ~10 GB con batch 512.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) es la referencia de benchmark; el modelo cabe en GPUs de consumo con 8 GB o más de VRAM libre.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM libre ya funciona con batch automático de 160.
- RAM del sistema: ~1,6 GB para la segmentación de cuerpo con un solo modelo.
- Opciones de despliegue: CLI `impact-seg-konfai`, runner genérico `konfai-apps infer VBoussot/ImpactSeg:body`, e integración interactiva con 3D Slicer mediante SlicerKonfAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: ~7 segundos por caso de TC de cuerpo completo en RTX PRO 5000; el tiempo es en gran medida independiente del batch.
- Parámetros ajustables: `--patch-size` y `--batch-size`.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card indica únicamente que este modelo ha sido reemplazado por `HCedric/IMPACTSeg` (app `coarse-3d`), que sería la alternativa directa del mismo autor.

| Modelo | Modalidades | Estructuras | Licencia | Estado |
|---|---|---|---|---|
| VBoussot/ImpactSeg | CBCT, RM, TC | 11 | Apache 2.0 | Reemplazado por HCedric/IMPACTSeg |
| HCedric/IMPACTSeg (`coarse-3d`) | no disponible | no disponible | no disponible | Activo (sustituto) |

## Limitaciones y advertencias
- Modelo reemplazado: la model card indica explícitamente que ha sido sustituido por `HCedric/IMPACTSeg` (app `coarse-3d`); este app sigue funcionando por su referencia pero ya no está listado.
- No se han publicado métricas de precisión (Dice, IoU, sensibilidad) en la información disponible, por lo que no es posible evaluar su calidad de segmentación frente a alternativas.
- No se dispone de información sobre sesgos del dataset de entrenamiento, composición demográfica ni posibles sesgos por modalidad o fabricante de escáner.
- No hay información sobre el número de parámetros ni sobre el coste computacional de entrenamiento.
- La resolución de trabajo está fijada a 3 mm con parches `[1, 192, 192]`; estructuras pequeñas podrían verse afectadas por ese remuestreo, aunque no se documenta el impacto.
- No se indican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- La imagen de ejemplo proviene de SAROS (Cancer Imaging Archive) bajo CC BY 3.0 o CC BY 4.0, con requisitos de atribución para ese dato concreto.

## Enlaces
- Hugging Face: https://huggingface.co/VBoussot/ImpactSeg
- Modelo sustituto: https://huggingface.co/HCedric/IMPACTSeg
- KonfAI (GitHub): https://github.com/vboussot/KonfAI
- SlicerKonfAI (GitHub): https://github.com/vboussot/SlicerKonfAI
- PyPI `impact_seg_konfai`: https://pypi.org/project/impact_seg_konfai/
- Paper (arXiv): https://arxiv.org/abs/2510.21358
- SAROS body regions (Cancer Imaging Archive): https://www.cancerimagingarchive.net/analysis-result/saros/
