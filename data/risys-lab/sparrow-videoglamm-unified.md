# RISys-Lab/sparrow-videoglamm-unified

## Resumen

SPARROW (Spatial Precision and Temporal Referential Consistency in Pixel-Grounded Video MLLMs) es un método de segmentación de objetos referidos en vídeo (referring video object segmentation) y video grounding desarrollado por RISys-Lab y presentado en CVPR 2026. Se implementa como un conjunto de adaptadores sobre el modelo base VideoGLaMM (de MBZUAI-Oryx): LoRA, una proyección `[SEG]`, un proyector y cabezas de cajas y filtración, junto con un proponente D-DETR/SAM2.

El repositorio `RISys-Lab/sparrow-videoglamm-unified` contiene un único checkpoint entrenado una sola vez y evaluado sin cambios en cinco benchmarks (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG y VideoGCG). Es relevante porque propone una combinación que mejora la consistencia temporal y la precisión espacial en MLLMs de vídeo con un coste de entrenamiento reducido, aunque los resultados publicados de este checkpoint concreto quedan por debajo de los números del paper en varios benchmarks.

El tamaño del repositorio es de 0,1 GB y no incluye los pesos del modelo base ni del proponente D-DETR, que deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM de vídeo con grounding pixel-level (base VideoGLaMM) + LoRA, proyección `[SEG]`, proyector y cabezas de caja/filtración; proponente D-DETR + SAM2 externo |
| Parametros totales | no disponible (no se declara el número de parámetros del checkpoint ni del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el módulo `[SEG]` se aplica a 8 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB con adaptadores y cabezas; el formato de los ficheros no se especifica); el proponente se guarda como `ddetr_sam2` |

## Arquitectura y entrenamiento

SPARROW se construye sobre VideoGLaMM, un modelo de lenguaje multimodal de vídeo que produce segmentaciones a nivel de píxel mediante un token especial `[SEG]`. El método añade al backbone un adaptador LoRA, una proyección específica para `[SEG]`, un proyector y cabezas de cajas y filtración, y se apoya en un proponente D-DETR entrenado previamente (`checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain`), guardado como `ddetr_sam2`, junto con SAM2 para la máscara final.

El checkpoint se entrena una vez y se evalúa sin reentrenamiento en los cinco benchmarks. En inferencia, el modelo activa `[SEG]` en 8 fotogramas y conserva una indicación extra solo cuando concuerda con la trayectoria del fotograma 0 (gate 0,1). Los prompts de caja reducen las puntuaciones en este backbone y por tanto se desactivan en inferencia. No se proporcionan datos sobre el volumen de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Segmentación de objetos en vídeo a nivel de píxel a partir de texto (referring video object segmentation).
- Video grounding: localización temporal y espacio-temporal de instancias descritas en lenguaje natural.
- Grounding con supervisión de cajas y puntuación interrogativa (evaluado en VidSTG con mIoU).
- Generación de descripciones o respuestas associadas a vídeo con evaluación de recuperación (evaluado en VideoGCG con recall, METEOR y CIDEr).
- Uso de un único checkpoint sin ajuste por benchmark.
- No se informa de tool calling, capacidades de agentes ni modo de razonamiento en la información disponible.
- Capacidades multilingües y de idioma: no disponibles.

## Casos de uso

- Indexación y búsqueda de vídeo por descripción: dado un corpus de vídeo, el modelo localiza y segmenta la instancia descrita en lenguaje natural, lo que permite construir índices consultables por texto.
- Edición y postproducción de vídeo: roto y seguimiento de un objeto descrito textualmente ("la persona con abrigo rojo") a lo largo de la secuencia para facilitar composición, borrado o reemplazo.
- Segmentación interactiva asistida por texto en herramientas de anotación: se obtienen máscaras iniciales para reducir el trabajo manual de etiquetado en pipelines de anotación.
- Análisis de vídeo de vigilancia o tráfico: seguimiento de instancias descritas (vehículos, peatones con un atributo dado) con las limitaciones de uso responsable que requiera el despliegue.
- Vídeoclips explicativos en vídeo de cutting de la denominada temporal grounding: localizar intervalos donde aparece un elemento concreto en maniobras sobre archivos de vídeo.
- Evaluación de modelos y generación de datos sintéticos de anotación: el checkpoint puede emplearse como referencia o generador de pseudo-máscaras en experimentos de video grounding.
- Integración en entornos de investigación de MLLM de vídeo: como base para estudiar la consistencia temporal y la precisión espacial usando un backbone público (VideoGLaMM) y licencia Apache 2.0.

## Benchmarks y rendimiento

| Benchmark | VideoGLaMM (paper) | + SPARROW (paper) | Este checkpoint |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 69,5 | 76,8 | 69,09 |
| MeViS valid_u J&F | 48,5 | 57,4 | 50,12 |
| Ref-YouTube-VOS val J&F | 66,8 | 68,9 | 60,61 |
| VidSTG interrogative mIoU | 39,66 | 45,06 | 38,90 |
| VideoGCG mIoU | 62,34 | 65,59 | 66,70 |

Notas de la model card: VidSTG se evalúa cada 10 muestras de test (1 031 de 10 303) con cajas de verdad corregidas; VideoGCG usa `mevis_gcg` + `vidstg_gcg` con decodificación greedy (recall 0,601, METEOR 0,208, CIDEr 1,549); Ref-YouTube-VOS se puntúa localmente contra anotaciones válidas y no en el servidor oficial; MeViS val no se ejecutó. Con `[SEG]` solo en el fotograma 0, el mismo checkpoint obtiene 66,07 / 48,58 / 57,72 en Ref-DAVIS17 / MeViS valid_u / Ref-YouTube-VOS.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del tamaño del backbone VideoGLaMM y del proponente D-DETR/SAM2, que no se cuantifican.
- GPU recomendadas: no disponibles; para inferencia de un MLLM de vídeo de esta familia se requiere normalmente una GPU con memoria suficiente para el backbone y el proponente, pero no hay cifras en la fuente.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el repositorio SPARROW (carpeta `backbones/videoglamm`) cubre la configuración, evaluación y entrenamiento; no se enumeran vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoGLaMM (base, paper) | MLLM de vídeo con grounding pixel-level | no disponible | Ref-DAVIS17 69,5; MeViS 48,5; Ref-YouTube-VOS 66,8; VidSTG 39,66; VideoGCG 62,34 | no indicada en la información | Checkpoint en repositorio VideoGLaMM (mbzuai-oryx) |
| SPARROW + VideoGLaMM (paper) | LoRA + cabezas sobre VideoGLaMM | no disponible | 76,8 / 57,4 / 68,9 / 45,06 / 65,59 | Apache 2.0 (este repo) | Paper CVPR 2026; checkpoint distinto del de este repo |
| SPARROW unified (este checkpoint) | LoRA + cabezas sobre VideoGLaMM | no disponible | 69,09 / 50,12 / 60,61 / 38,90 / 66,70 | Apache 2.0 | Hugging Face RISys-Lab/sparrow-videoglamm-unified |

No se conocen otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint no es el que sustenta las cifras del paper: las cifras de este repositorio son bastante inferiores a las del paper en Ref-Youtube-VOS (60,61 frente a 68,9) y AnimalTox (38,90... refiriéndonos a VidSTG) 38,90 frente a 45,06.
- Requiere tres piezas externas (checkpoint de VideoGLaMM, proponente D-DETR `checkpoint-360360` y el código de SPARROW); el repositorio no es autosuficiente.
- MeViS val no se ha ejecutado; Ref-YouTube-VOS no se ha puntuado en el servidor oficial, por lo que las cifras pueden no ser comparables con otros resultados publicados.
- VidSTG se mide sobre una submuestra (cada 10 muestras) y con cajas de verdad corregidas, lo que limita la comparación directa.
- Los prompts de caja bajan las puntuaciones en este backbone y están desactivados por defecto.
- La configuración de inferencia se eligió en Ref-DAVIS17 y Ref-YouTube-VOS, lo que introduce posible sesgo de selección en esas métricas.
- Riesgo de alucinación y sesgos: no disponible en la fuente; como todo MLLM de vídeo, la precisión depende de la calidad del backbone y del proponente.
- No se documentan capacidades multilingües, cuantización, requisitos de hardware ni latencia.
- Licencia Apache 2.0 en este repositorio; deben verificarse las licencias del base VideoGLaMM, del proponente D-DETR y de SAM2 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/sparrow-videoglamm-unified
- Propuesta D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Página del proyecto: https://risys-lab.github.io/SPARROW/
- Código SPARROW: https://github.com/RISys-Lab/SPARROW
- Backbones/videoglamm: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/videoglamm
- Paper (arXiv): https://arxiv.org/abs/2603.12382
- VideoGLaMM (MBZUAI-ORYX): https://github.com/mbzuai-oryx/VideoGLaMM
