# RISys-Lab/sparrow-glus

## Resumen

SPARROW-GLUS es un adaptador LoRA para segmentación de vídeo referida (referring video object segmentation, RVOS) que añade el método SPARROW, presentado en CVPR 2026, sobre el modelo base GLUS-A. Lo desarrolla RISys-Lab y su objetivo es mejorar la precisión espacial y la consistencia referencial temporal en modelos de vídeo con fundamento a nivel de píxel. El repositorio no contiene un modelo completo, sino únicamente los componentes que SPARROW incorpora a GLUS-A: el adaptador LoRA, la proyección `[SEG]`, el proyector, las cabezas de caja (box) y de filtración, y el embedding del token `[BOX]`.

El modelo resuelve la tarea de localizar y segmentar un objeto en un vídeo a partir de una expresión lingüística (por ejemplo, "el hombre con camisa roja que camina hacia la izquierda"). Sobre GLUS-A, que ya incluye un decodificador SAM2, SPARROW introduce un prompt dual con un token dedicado `[BOX]` cuya caja se selecciona mediante una cabeza de filtración. El checkpoint único se emplea en todos los benchmarks reportados, y existe una variante sin token `[BOX]` que obtiene puntuaciones equivalentes.

Es relevante porque demuestra que un adaptador ligero sobre un MLLM de vídeo existente puede mejorar la precisión de grounding sin reentrenar el modelo base completo. El tamaño del repositorio es de 0,1 GB, coherente con un adaptador LoRA más cabezas auxiliares, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre GLUS-A (MLLM de vídeo con decodificador SAM2) más proyección `[SEG]`, proyector, cabeza de caja, cabeza de filtración y embedding `[BOX]` |
| Parametros totales | no disponible (el repo de 0,1 GB contiene solo los componentes añadidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA y cabezas; el modelo base se distribuye aparte) |

## Arquitectura y entrenamiento

SPARROW-GLUS se construye sobre GLUS-A, un modelo multimodal de vídeo que combina un backbone de lenguaje-visión con un decodificador SAM2 para producir máscaras a nivel de píxel. SPARROW añade un prompt dual: además del prompt textual, introduce un token `[BOX]` cuya caja delimitadora se elige mediante una cabeza de filtración dedicada. El adaptador LoRA, la proyección `[SEG]`, el proyector y las cabezas de caja y filtración son los únicos parámetros entrenados; el decodificador SAM2 del modelo base se conserva íntegro.

El pipeline completo requiere además un proponente D-DETR (`checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain`, guardado como `ddetr_sam2`) y el código del repositorio SPARROW en la ruta `backbones/glus`, que cubre configuración, evaluación y entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación principal es la consistencia referencial temporal y la precisión espacial mediante el prompt dual con filtración de cajas.

## Capacidades

- Segmentación de vídeo referida (RVOS): genera máscaras por fotograma para el objeto descrito por una expresión lingüística.
- Grounding de vídeo: localiza objetos mediante cajas delimitadoras guiadas por texto.
- Prompt dual con token `[BOX]`: selecciona la caja mediante una cabeza de filtración cuando la puntuación de filtración alcanza al menos 0,2.
- Consistencia temporal: mantiene la identidad del objeto referido a lo largo de la secuencia de vídeo.
- Integración con SAM2: reutiliza el decodificador SAM2 del modelo base para la generación de máscaras.
- Evaluación en múltiples benchmarks con un único checkpoint (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG, VideoGCG).
- No se documentan capacidades de tool calling, agentes, matemáticas, audio ni modo thinking en la información disponible.

## Casos de uso

- Edición y postproducción de vídeo: el modelo permite aislar un objeto concreto descrito en lenguaje natural ("el coche azul del fondo") fotograma a fotograma, lo que facilita el rotoscoping automático y el seguimiento de máscaras sobre el material original.
- Anotación semiautomática de datasets de vídeo: dado que produce máscaras pixel-level a partir de expresiones, se puede usar para preanotar grandes volúmenes de vídeo y reducir el coste de etiquetado manual en pipelines de datos para visión.
- Vigilancia y análisis de escenas: con expresiones como "la persona que lleva mochila", el modelo localiza y segmenta el objetivo en secuencias largas, aprovechando la consistencia temporal para evitar parpadeos entre fotogramas.
- Robótica y percepción: integrado en un pipeline que recibe instrucciones en lenguaje natural, permite segmentar el objeto de interés en la señal de vídeo de la cámara para tareas de manipulación o navegación.
- Vídeo interactivo y realidad aumentada: la segmentación referida permite aplicar efectos o superposiciones sobre objetos concretos descritos por el usuario, manteniendo la máscara estable a lo largo del clip.
- Investigación en RVOS: al ser un adaptador ligero sobre GLUS-A con código de entrenamiento y evaluación disponible, sirve como base reproducible para experimentar con prompts duales y cabezas de filtración en nuevos benchmarks.

## Benchmarks y rendimiento

| Benchmark | GLUS-A (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 72,9 | 75,5 | 73,71 |
| MeViS valid_u J&F | 59,8 | 61,9 | 59,57 |
| Ref-YouTube-VOS val J&F | 67,3 | 69,1 | 66,71 |
| VidSTG interrogative mIoU | 29,92 | 35,17 | 35,53 |
| VideoGCG mIoU | no disponible | no disponible | 76,30 (protocolo propio) |

Notas del autor: VidSTG se evalúa sobre una de cada cinco muestras de test (2.061 de 10.303) con cajas de ground-truth corregidas. VideoGCG no es comparable con el protocolo del paper porque GLUS no genera subtítulos y cada frase de ground-truth se introduce como expresión referida (GLUS-A obtiene 76,29 de esta forma; en el protocolo del paper, GLUS-A logra 45,86 y + SPARROW 47,91). Ref-YouTube-VOS se puntúa localmente contra las anotaciones válidas, no en el servidor oficial. MeViS val no se ejecutó. El umbral de inferencia (usar la caja cuando su puntuación de filtración es al menos 0,2) se eligió sobre Ref-DAVIS17, que también se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base GLUS-A y del proponente D-DETR, no solo del adaptador de 0,1 GB.
- GPU recomendadas: no disponibles. El despliegue requiere cargar GLUS-A, el checkpoint D-DETR (`ddetr_sam2`) y el adaptador SPARROW de forma conjunta, más el decodificador SAM2.
- ¿Cabe en GPU de consumo? No disponible; el adaptador es pequeño, pero el conjunto GLUS-A + SAM2 + D-DETR probablemente exige VRAM considerable. No se confirma en la información disponible.
- Opciones de despliegue: el código de referencia está en el repositorio SPARROW, ruta `backbones/glus`, que cubre configuración, evaluación y entrenamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Ref-DAVIS17 J&F | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPARROW-GLUS (este) | Adaptador LoRA sobre GLUS-A | no disponible (repo 0,1 GB) | no disponible | 73,71 | Apache 2.0 | Hugging Face |
| GLUS-A | MLLM de vídeo con SAM2 | no disponible | no disponible | 72,9 (paper) | no disponible | Hugging Face |
| SPARROW-GLUS sin token `[BOX]` | Variante del mismo adaptador | no disponible | no disponible | misma puntuación según el autor | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de RVOS en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base GLUS-A, el proponente D-DETR (`checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain`) y el código del repositorio SPARROW para funcionar.
- Las puntuaciones de este checkpoint quedan por debajo de las reportadas en el paper de SPARROW en Ref-DAVIS17 (73,71 frente a 75,5), MeViS (59,57 frente a 61,9) y Ref-YouTube-VOS (66,71 frente a 69,1); solo supera al paper en VidSTG (35,53 frente a 35,17).
- La métrica de VideoGCG (76,30) usa un protocolo propio no comparable con el del paper; no debe citarse como resultado equivalente.
- Ref-YouTube-VOS se evalúa localmente, no en el servidor oficial, por lo que puede no ser directamente comparable con cifras publicadas de otros modelos.
- MeViS val no se ejecutó; solo se reporta valid_u.
- El umbral de filtración de 0,2 se eligió sobre el mismo benchmark que se reporta (Ref-DAVIS17), lo que puede introducir un sesgo de selección.
- El modelo no genera subtítulos (GLUS no puede escribir captions), lo que limita su uso en tareas que requieran descripción textual.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base GLUS-A y del proponente D-DETR para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/sparrow-glus
- Modelo base GLUS-A: https://huggingface.co/Swindl/GLUS-A
- Proponente D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Variante sin token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-glus-no-box-token
- Paper SPARROW (arXiv): https://arxiv.org/abs/2603.12382
- Código y evaluación (ruta `backbones/glus`): https://github.com/RISys-Lab/SPARROW/tree/main/backbones/glus
