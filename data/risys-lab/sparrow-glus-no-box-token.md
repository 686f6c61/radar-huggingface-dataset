# RISys-Lab/sparrow-glus-no-box-token

## Resumen

SPARROW-GLUS (variante sin token `[BOX]`) es un modelo de segmentación de vídeo referida (referring video object segmentation) construido sobre GLUS-A mediante un adaptador LoRA. Lo desarrolla RISys-Lab y se presenta en el artículo SPARROW (CVPR 2026), centrado en precisión espacial y consistencia referencial temporal en modelos MLLM de vídeo con grounding a nivel de píxel. El repositorio contiene únicamente los componentes que SPARROW añade al modelo base: el adaptador LoRA, la proyección del token `[SEG]`, el proyector y las cabezas de caja y filtración; el decodificador SAM2 de GLUS-A se conserva.

El modelo resuelve la tarea de localizar y segmentar en vídeo el objeto descrito por una expresión en lenguaje natural, combinando un prompt dual (caja y máscara) donde la caja se selecciona mediante la cabeza de filtración a partir del token `[SEG]`, en lugar de emplear un token `[BOX]` dedicado. Según la model card, esta variante obtiene resultados equivalentes a la versión con token `[BOX]` (RISys-Lab/sparrow-glus).

Es relevante porque un único checkpoint cubre todos los benchmarks reportados y porque el diseño elimina la necesidad de un token específico para la caja, simplificando el prompt dual. El repositorio es pequeño (0,1 GB) al contener solo los pesos añadidos, y requiere el modelo base GLUS-A, un proponente D-DETR y el código del repositorio SPARROW para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLLM de vídeo con grounding a nivel de píxel sobre GLUS-A; adaptador LoRA, proyección `[SEG]`, proyector, cabezas de caja y filtración, decodificador SAM2 |
| Parámetros totales | no disponible (el repo contiene solo el adaptador y cabezas; el total depende de GLUS-A) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB con adaptador LoRA y componentes; formato concreto no especificado) |

## Arquitectura y entrenamiento

El modelo parte de GLUS-A, un MLLM de vídeo con grounding a nivel de píxel que incorpora un decodificador SAM2 para la generación de máscaras. SPARROW añade sobre esta base un adaptador LoRA, una proyección para el token `[SEG]`, un proyector y dos cabezas: una de caja y otra de filtración. El prompt dual combina una caja y una máscara; en esta variante, la caja se elige mediante la cabeza de filtración a partir del token `[SEG]`, sin token `[BOX]` dedicado. Además, se emplea un proponente D-DETR externo (checkpoint-360360 de RISys-Lab/sparrow-det-pretrain, guardado como `ddetr_sam2`).

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El artículo SPARROW se centra en aprender precisión espacial y consistencia referencial temporal; la model card no aporta más detalles sobre el procedimiento de entrenamiento. La configuración de inferencia (usar la caja cuando su puntuación de filtración es al menos 0,2) se seleccionó sobre Ref-DAVIS17.

## Capacidades

- Segmentación de vídeo referida (RVOS): genera máscaras por fotograma para el objeto descrito por una expresión lingüística.
- Grounding de vídeo: localización espacio-temporal del objeto referido.
- Prompt dual caja + máscara, con selección de caja mediante cabeza de filtración a partir del token `[SEG]`.
- Integración con proponente D-DETR para la generación de propuestas de caja.
- Decodificación de máscaras mediante SAM2 heredado de GLUS-A.
- Evaluación sobre múltiples benchmarks con un único checkpoint (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG, VideoGCG).
- No se documentan en la información disponible capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Edición y postproducción de vídeo: el modelo permite aislar por fotograma un objeto descrito por texto (por ejemplo, "el ciclista de la camiseta roja") para aplicar efectos o corrección de color, aprovechando la consistencia temporal que persigue SPARROW.
- Anotación automática de datasets de vídeo: generación de máscaras de referencia para acelerar el etiquetado en proyectos de visión por computador, usando un único checkpoint para distintos conjuntos.
- Vigilancia y análisis de escenas: seguimiento de un objeto concreto descrito verbalmente en secuencias largas, apoyándose en el grounding espacio-temporal del modelo.
- Robótica y percepción: segmentación de objetos referidos en flujos de vídeo para tareas de manipulación o navegación asistida por lenguaje natural.
- Análisis deportivo: extracción de máscaras de jugadores o elementos del juego a partir de descripciones textuales para métricas y repeticiones.
- Investigación en RVOS: punto de partida reproducible (adaptador y cabezas sobre GLUS-A) para experimentar con variantes del prompt dual y de la cabeza de filtración.
- Vídeo interactivo y realidad aumentada: segmentación en tiempo de ejecución de objetos referidos para superponer información o efectos, condicionada a los requisitos de hardware del modelo base.

## Benchmarks y rendimiento

| Benchmark | GLUS-A (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 72,9 | 75,5 | 73,75 |
| MeViS valid_u J&F | 59,8 | 61,9 | 59,65 |
| Ref-YouTube-VOS val J&F | 67,3 | 69,1 | 66,74 |
| VidSTG interrogative mIoU | 29,92 | 35,17 | 35,13 |
| VideoGCG mIoU | - | - | 76,25 (protocolo propio) |

Notas de la model card: en VidSTG se evalúa cada quinto ejemplo de test (2.061 de 10.303) con cajas de referencia corregidas; en VideoGCG, como GLUS no genera descripciones, cada frase de referencia se introduce como expresión referida (GLUS-A obtiene 76,29 de esta forma), por lo que no es comparable con el protocolo del paper (GLUS-A 45,86; + SPARROW 47,91); Ref-YouTube-VOS se puntúa localmente contra las anotaciones válidas, no en el servidor oficial; MeViS val no se ejecutó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base GLUS-A, del proponente D-DETR y del decodificador SAM2.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio SPARROW (backbones/glus) cubre configuración, evaluación y entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Ref-DAVIS17 val J&F) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW-GLUS (sin token `[BOX]`) | no disponible (adaptador sobre GLUS-A) | no disponible | 73,75 | Apache 2.0 | Hugging Face (requiere GLUS-A y D-DETR) |
| SPARROW-GLUS (con token `[BOX]`) | no disponible | no disponible | mismo resultado según la model card | Apache 2.0 | Hugging Face (RISys-Lab/sparrow-glus) |
| GLUS-A (base) | no disponible | no disponible | 72,9 (paper) | no disponible en la información | Hugging Face (Swindl/GLUS-A) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es autónomo: requiere el modelo base Swindl/GLUS-A, el proponente D-DETR (checkpoint-360360) y el código del repositorio SPARROW.
- Los resultados de Ref-YouTube-VOS se puntúan localmente y no en el servidor oficial; MeViS val no se ejecutó.
- El resultado de VideoGCG usa un protocolo propio no comparable con el del paper.
- La configuración de inferencia (umbral de filtración 0,2) se eligió sobre Ref-DAVIS17, lo que puede introducir sesgo hacia ese benchmark.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las licencias del modelo base y del proponente D-DETR antes de producción.
- No se especifican requisitos de hardware, latencia ni formatos de cuantización, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/sparrow-glus-no-box-token
- Variante con token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-glus
- Modelo base GLUS-A: https://huggingface.co/Swindl/GLUS-A
- Proponente D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Código (backbones/glus): https://github.com/RISys-Lab/SPARROW/tree/main/backbones/glus
- Artículo SPARROW: https://arxiv.org/abs/2603.12382
