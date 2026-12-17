# W751747834/z2probe-mic3-lung-bm-weights

## Resumen

Z² Probe es un conjunto de pesos de adaptadores LoRA y decodificadores entrenados para la segmentación de la membrana basal alveolar en micrografías de microscopía electrónica de un pulmón humano. Lo desarrolla el equipo Z² Probe de la Universidad de Okayama en el marco del MIC Hackathon 3 (Challenge 1.11), y se publica bajo licencia MIT junto con su repositorio de código de entrenamiento y evaluación.

El modelo no es un modelo de lenguaje, sino un pipeline de visión por computador que parte del backbone congelado `facebook/dinov2-base` (Apache-2.0) y añade adaptadores LoRA con pérdida nnPU (positive–unlabelled) y decodificadores multi-escala con strides 1/2/4. El repositorio contiene 23 checkpoints `.pt` originales (328 MB) que cubren validación cruzada 2D sobre TEM, validación espacial y propagación 3D sobre SBF-SEM, y perturbaciones de grosor de pincel. Su relevancia es metodológica: documenta de forma explícita el techo de sus afirmaciones científicas, incluyendo un test prospectivo de invarianza al pincel que quedó sin resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT congelado `facebook/dinov2-base` + adaptadores LoRA + decodificador multi-escala (strides 1/2/4) |
| Parametros totales | no disponible (el repo pesa 0,3 GB; solo se publican los pesos LoRA y del decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (tarea de segmentación de imagen) |
| Licencia | MIT (`Copyright (c) 2026 Okayama University`), limitada estrictamente a los 23 checkpoints `.pt` listados en `SHA256SUMS.txt` |
| Formato de pesos | PyTorch `.pt` (LoRA y decodificadores); el backbone se descarga aparte desde Hugging Face |

## Arquitectura y entrenamiento

El pipeline utiliza `facebook/dinov2-base` (Apache-2.0, fijado al commit `f9e44c814b77203eaa57a6bdbbd535f21ede1415`) como extractor de características congelado, sobre el que se entrenan adaptadores LoRA y un decodificador multi-escala con strides 1, 2 y 4. La función de pérdida es nnPU (non-negative positive–unlabelled), adecuada para escenarios con etiquetado parcial donde solo una fracción de las membranas está anotada. El entrenamiento se organiza en validación cruzada agrupada de 4 folds (`F0..F3`) por 3 semillas (`42`, `137`, `2026`), lo que da 12 checkpoints para TEM 2D.

Los 23 checkpoints se reparten en cuatro grupos: `tem_c2_nnpu/` (12 checkpoints, adaptadores nnPU y decodificador multi-escala), `sbfsem_m3_part_a/` (3 checkpoints de validación espacial 3D sobre la slice etiquetada `0031` con banda de guarda de 1.008 nm), `sbfsem_m3_part_b/` (3 checkpoints de propagación de 7 slices, `0031 -> 0025`) y `tem_h1_2b_widths/` (5 checkpoints de perturbación de grosor de pincel en 44, 65, 90, 120 y 144 nm, fold `F0`, semilla `42`). Cada checkpoint está verificado por SHA-256 en `SHA256SUMS.txt` y fijado por commit SHA de 40 caracteres en `artifacts/manifest.json` del repositorio de código. Los datos provienen del dataset `Os80_IIb` (CC-BY-4.0, Charité y Humboldt-Universität zu Berlin, NOMAD `NE1mfyAZTMGXYMzBg_bhCQ`), cuyas micrografías crudas no se redistribuyen.

## Capacidades

- Segmentación semántica de membranas basales alveolares en micrografías de microscopía electrónica de transmisión (TEM) 2D.
- Validación espacial y propagación 3D sobre volúmenes SBF-SEM (7 slices, `0031 -> 0025`).
- Aprendizaje con etiquetado parcial mediante pérdida nnPU (positive–unlabelled), útil cuando solo parte de las membranas está anotada.
- Inferencia multi-escala mediante decodificador con strides 1/2/4.
- Evaluación de robustez frente a variación en el grosor del pincel de anotación (44–144 nm).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modalidades distintas de la imagen.

## Casos de uso

- Segmentación de membranas basales en estudios de histología pulmonar: el pipeline permite obtener máscaras de membrana basal a partir de micrografías TEM 2D usando los adaptadores nnPU entrenados sobre `Os80_IIb`, reduciendo el trabajo manual de anotación con pincel.
- Anotación asistida en pipelines de microscopía: los checkpoints de validación cruzada (4 folds × 3 semillas) permiten estimar la variabilidad del modelo y priorizar regiones para revisión humana antes de fijar anotaciones definitivas.
- Propagación 3D sobre volúmenes SBF-SEM: los checkpoints `sbfsem_m3_part_b` propagan la segmentación desde la slice etiquetada `0031` hacia `0025` en 7 slices, lo que sirve para reconstruir la membrana basal a lo largo del eje z con un pitch axial dual de 50 y 70 nm.
- Análisis de sensibilidad al grosor de anotación: los 5 checkpoints `tem_h1_2b_widths` permiten cuantificar cómo cambia la anchura aparente estimada al variar el pincel entre 44 y 144 nm, útil para diseñar protocolos de anotación reproducibles.
- Comparación metodológica con segmentadores zero-shot: el repositorio incluye `facebook/sam2.1-hiera-small` como comparador externo zero-shot, lo que permite contrastar el rendimiento del adaptador LoRA frente a un modelo generalista en la misma tarea.
- Reproducibilidad de experimentos: los SHA-256 y los commits fijados en `manifest.json` permiten reconstruir exactamente el entorno de evaluación con `python scripts/fetch_artifacts.py --tier eval --verify`, adecuado para auditorías de resultados en publicaciones.
- Investigación en aprendizaje con etiquetado parcial: la combinación DINOv2 + LoRA + nnPU sirve como referencia para otros problemas de segmentación con anotaciones incompletas en imagen biomédica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas de Dice, IoU ni comparativas cuantitativas frente a los comparadores externos; solo declara el estado del test prospectivo `H1-2b = UNRESOLVED` (0 de 8 frames reservados superaron el umbral de nitidez pre-registrado para slabs planos sintéticos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo de pesos ocupa 0,3 GB (328 MB de checkpoints `.pt`), pero la inferencia requiere además cargar `facebook/dinov2-base` como backbone, lo que incrementa el consumo.
- GPU recomendadas: no disponible. Al tratarse de un ViT-base con decodificador multi-escala, el requisito es modesto; cualquier GPU con suficiente VRAM para DINOv2-base debería ser suficiente.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone (ViT-base) y de los adaptadores LoRA, aunque no se publican cifras de VRAM.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp no aplican). El flujo previsto es PyTorch con el repositorio de código `wong-ziyi/z2probe-mic3-lung-bm` y el script `scripts/fetch_artifacts.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Z² Probe (este) | LoRA + decoder sobre DINOv2-base | MIT (solo checkpoints `.pt`) | Hugging Face + GitHub | Entrenado sobre un único espécimen (`Os80_IIb`) |
| `facebook/dinov2-base` | Backbone ViT | Apache-2.0 | Hugging Face | Usado como extractor congelado, no segmenta por sí solo |
| `facebook/sam2.1-hiera-small` | Segmentador zero-shot | Apache-2.0 | Hugging Face | Comparador externo zero-shot incluido en la evaluación |
| `EM-DINO` | Segmentador de microscopía electrónica | Sin licencia | Excluido del estudio | No se usa por falta de licencia |
| `ultralytics` | Framework de detección/segmentación | AGPL-3.0 | Excluido del estudio | Descartado por licencia AGPL-3.0 |
| `BM3D` | Denoising | No comercial | Excluido del estudio | Descartado por restricción no comercial |

No se dispone de comparativas cuantitativas publicadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre un único espécimen humano (`Os80_IIb`); no se hace ninguna afirmación de generalización entre donantes ni clínica.
- Las anotaciones de referencia son pinceladas aproximadas hechas a mano, no segmentaciones expertas de precisión.
- Las anchuras reportadas son anchuras aparentes, nunca espesor físico corregido por sección oblicua; el pitch axial SBF-SEM se reporta de forma dual (50 y 70 nm).
- El test prospectivo de invarianza al pincel (`H1-2b`) quedó sin resolver: 0 de 8 frames reservados superaron el umbral de nitidez pre-registrado, y no se reajustó el modelo a posteriori.
- La licencia MIT aplica estrictamente a los 23 checkpoints `.pt` listados en `SHA256SUMS.txt`; el backbone DINOv2 y el comparador SAM2.1 se rigen por Apache-2.0 y no se incluyen en el repositorio.
- Las micrografías crudas del dataset `Os80_IIb` no se redistribuyen; su uso está sujeto a CC-BY-4.0 y a la atribución a Charité y Humboldt-Universität zu Berlin.
- Riesgo de alucinación no aplica como tal (no es un modelo generativo de texto), pero sí existe riesgo de falsos positivos y negativos en la segmentación, especialmente en membranas con anotación parcial.
- No se documentan sesgos conocidos más allá de la limitación de un único donante y de la variabilidad del grosor de pincel.

## Enlaces

- Hugging Face: https://huggingface.co/W751747834/z2probe-mic3-lung-bm-weights
- Repositorio de código: https://github.com/wong-ziyi/z2probe-mic3-lung-bm
- Backbone DINOv2: https://huggingface.co/facebook/dinov2-base
- Comparador SAM2.1: https://huggingface.co/facebook/sam2.1-hiera-small
- Dataset `Os80_IIb` (NOMAD): `NE1mfyAZTMGXYMzBg_bhCQ`
