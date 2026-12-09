# RISys-Lab/sparrow-unipixel-3b

## Resumen

SPARROW-UniPixel-3B es un adaptador de ajuste fino (LoRA más cabezas auxiliares) sobre el modelo base PolyU-ChenLab/UniPixel-3B, orientado a segmentación de vídeo referida por lenguaje (referring video object segmentation) y grounding de vídeo. Lo desarrolla el grupo RISys-Lab y corresponde al método SPARROW, publicado en CVPR 2026, cuyo objetivo es mejorar la precisión espacial y la consistencia referencial temporal en modelos multimodales de vídeo con grounding a nivel de píxel.

El problema que aborda es la segmentación y localización de objetos en vídeo a partir de descripciones en lenguaje natural, un escenario donde los MLLM de vídeo suelen perder precisión espacial y coherencia entre fotogramas. SPARROW introduce un doble prompt (caja y máscara), una cabeza de filtración que selecciona la caja a partir de un token dedicado `[BOX]`, una cabeza `<seg>` y un decodificador SAM2, además de un proponedor D-DETR preentrenado.

Es relevante porque el repositorio contiene únicamente los componentes que SPARROW añade al modelo base, con un único checkpoint evaluado en varios benchmarks, y porque sus resultados mejoran de forma notable el grounding interrogativo (VidSTG mIoU 48,95 frente a 41,25 del base) y la generación de vídeo con grounding (VideoGCG mIoU 60,3 frente a 52,0). La licencia es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM de vídeo con grounding a nivel de píxel (base pixel_qwen2_5_vl) más LoRA, cabeza `<seg>`, decodificador SAM2, cabezas de caja y filtración, y embedding `[BOX]` |
| Parametros totales | 3B (modelo base UniPixel-3B); el adaptador añade LoRA y cabezas auxiliares |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre UniPixel-3B, un MLLM de vídeo de 3B parámetros etiquetado como `pixel_qwen2_5_vl`, es decir, una variante de Qwen2.5-VL orientada a grounding a nivel de píxel. SPARROW añade sobre ese base un adaptador LoRA, una cabeza `<seg>` para la predicción de máscaras, un decodificador SAM2 que refina las máscaras, cabezas de caja y de filtración, y un embedding dedicado para el token `[BOX]`. La caja del doble prompt se selecciona mediante la cabeza de filtración a partir de ese token `[BOX]`, tal como describe el artículo.

El repositorio contiene solo los componentes añadidos (0,1 GB), no los pesos completos. Para la inferencia se requiere el modelo base PolyU-ChenLab/UniPixel-3B, el proponedor D-DETR `checkpoint-360360` de RISys-Lab/sparrow-det-pretrain guardado como `ddetr_sam2`, y el código de `backbones/unipixel` del repositorio SPARROW. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el ajuste es de tipo supervisado sobre las tareas de segmentación y grounding de vídeo.

## Capacidades

- Segmentación de vídeo referida por lenguaje (referring video object segmentation) a partir de descripciones textuales.
- Grounding de vídeo: localización espacio-temporal de objetos descritos en lenguaje natural.
- Grounding interrogativo en vídeo (VidSTG), con predicción de cajas y máscaras.
- Generación de vídeo con grounding (VideoGCG), incluyendo métricas de texto como METEOR y CIDEr.
- Doble prompt caja-máscara con filtración automática de la caja mediante el token `[BOX]`.
- Refinamiento de máscaras mediante decodificador SAM2.
- Variante sin token `[BOX]` disponible con resultados equivalentes (RISys-Lab/sparrow-unipixel-3b-no-box-token).
- Soporte de tool calling, agentes, modo thinking, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Edición y postproducción de vídeo: el modelo permite aislar objetos descritos por texto a lo largo de un clip, generando máscaras coherentes temporalmente gracias al decodificador SAM2 y a la consistencia referencial de SPARROW.
- Anotación automática de datasets de vídeo: se puede emplear para preetiquetar máscaras y cajas en tareas de segmentación referida, reduciendo el coste de anotación manual en pipelines de datos.
- Vigilancia y análisis de escenas: localización de objetos o personas descritos en lenguaje natural en grabaciones, con grounding espacio-temporal para su posterior seguimiento.
- Robótica y percepción: segmentación de objetos referidos por instrucciones en flujos de vídeo, útil para tareas de manipulación guiada por lenguaje.
- Vídeo interactivo y búsqueda: localización de momentos y regiones concretas descritas por el usuario, aprovechando las capacidades de grounding interrogativo (VidSTG).
- Generación de descripciones con grounding: producción de texto descriptivo anclado a regiones del vídeo (VideoGCG), útil para accesibilidad y subtitulado enriquecido.
- Investigación en MLLM de vídeo: el adaptador sirve como referencia reproducible para estudiar doble prompting y filtración de cajas sobre un base de 3B.

## Benchmarks y rendimiento

| Benchmark | UniPixel-3B (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 74,2 | 76,4 | 74,89 |
| MeViS valid_u J&F | 59,7 | 60,7 | 60,19 |
| Ref-YouTube-VOS val J&F | 70,5 | 70,7 | 69,82 |
| VidSTG interrogative mIoU | 41,25 | 46,74 | 48,95 |
| VideoGCG mIoU | 52,0 | 54,5 | 60,3 |

Notas del autor: VidSTG se evalúa sobre una de cada cinco muestras de test (2.061 de 10.303) con cajas ground-truth corregidas; VideoGCG combina mevis_gcg y vidstg_gcg, con METEOR 0,169 y CIDEr 1,036; Ref-YouTube-VOS se puntúa localmente contra las anotaciones válidas y no en el servidor oficial; MeViS val no se ejecutó. Los ajustes de inferencia se eligieron sobre Ref-DAVIS17 y MeViS valid_u, que también se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un base de 3B parámetros más SAM2 y D-DETR, se requiere margen adicional sobre el del base.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, cabría esperar GPUs de gama alta de consumo, aunque no se confirma.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del base (3B) sugiere que sí en GPUs con suficiente VRAM, pero el decodificador SAM2 y el proponedor D-DETR añaden requisitos no especificados.
- Opciones de despliegue: el repositorio indica que el código de setup, evaluación y entrenamiento está en `backbones/unipixel` del repositorio SPARROW en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ref-DAVIS17 J&F | VidSTG mIoU | Licencia |
|---|---|---|---|---|---|
| SPARROW-UniPixel-3B (este) | 3B (base) | no disponible | 74,89 | 48,95 | BSD-3-Clause |
| UniPixel-3B (base) | 3B | no disponible | 74,2 | 41,25 | no disponible |
| SPARROW-UniPixel-3B sin token `[BOX]` | 3B (base) | no disponible | mismo resultado según el autor | mismo resultado según el autor | BSD-3-Clause |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador y las cabezas auxiliares (0,1 GB); no es un modelo autónomo y requiere el base UniPixel-3B, el proponedor D-DETR y el código del repositorio SPARROW.
- Los resultados de Ref-YouTube-VOS se puntúan localmente contra anotaciones válidas, no en el servidor oficial, por lo que no son directamente comparables con cifras publicadas en el leaderboard.
- VidSTG se evalúa sobre un subconjunto (una de cada cinco muestras) con cajas ground-truth corregidas, lo que afecta a la comparabilidad.
- MeViS val no se ejecutó; solo se reporta valid_u.
- Los ajustes de inferencia se eligieron sobre Ref-DAVIS17 y MeViS valid_u, que también se reportan, lo que puede introducir un sesgo de selección.
- No se especifican idiomas soportados, sesgos conocidos ni riesgo de alucinación en la información disponible.
- No se detallan restricciones adicionales de la licencia BSD-3-Clause para uso comercial más allá de las propias de esa licencia (atribución y aviso de copyright).
- No hay información sobre cuantizaciones, latencia ni requisitos de hardware, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
- Proponedor D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Variante sin token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b-no-box-token
- Código: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/unipixel
- Artículo (arXiv): https://arxiv.org/abs/2603.12382
