# RISys-Lab/sparrow-unipixel-3b-no-box-token

## Resumen

SPARROW-UniPixel-3B es un modelo multimodal de video construido por RISys-Lab (Khalifa University) para segmentación y localización de objetos en vídeo guiada por lenguaje natural. Se trata de un ajuste fino mediante LoRA sobre el modelo base UniPixel-3B (PolyU-ChenLab), un modelo de visión-lenguaje de arquitectura Qwen2.5-VL con aproximadamente 3.000 millones de parámetros, especializado en representaciones a nivel de píxel. El modelo presentado en este repositorio es la variante "no-box-token", en la que la caja del doble prompt de SPARROW se selecciona mediante una cabeza de filtración a partir del token de segmentación en lugar de un token dedicado de caja.

El modelo resuelve tareas de referring video object segmentation (RVOS), video grounding y pixel grounding, es decir, dado un vídeo y una expresión lingüística, localizar y segmentar el objeto referido a lo largo del tiempo. SPARROW se publica en CVPR 2026 y su principal aportación es aprender precisión espacial y consistencia referencial temporal en modelos MLLM con grounding a nivel de píxel. Un único checkpoint se emplea para todos los benchmarks reportados.

Este repositorio contiene únicamente los artefactos añadidos sobre UniPixel-3B: el adaptador LoRA, la cabeza de segmentación, el decodificador SAM2 y las cabezas de caja y filtración. Para su uso completo se requiere además el modelo base, el proponente D-DETR y el código del repositorio SPARROW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (pixel_qwen2_5_vl) con LoRA, cabeza de segmentación, decodificador SAM2 y cabezas de caja y filtración |
| Parametros totales | Aproximadamente 3.000 millones (modelo base UniPixel-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; el adaptador LoRA se puede fusionar con el base) |
| Idiomas soportados | No disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (LoRA, cabezas y decodificador SAM2; requiere el base UniPixel-3B) |

## Arquitectura y entrenamiento

El modelo parte de UniPixel-3B, un MLLM de arquitectura Qwen2.5-VL con representación a nivel de píxel, sobre el que SPARROW aplica un ajuste fino mediante LoRA. Sobre el backbone se añaden una cabeza de segmentación que produce el token `<seg>`, un decodificador SAM2 para generar máscaras, y cabezas de caja y filtración. El pipeline completo incorpora además un proponente D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) que genera propuestas de cajas. En esta variante, la caja del doble prompt se elige mediante la cabeza de filtración a partir del token `<seg>`, sin token dedicado de caja.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el doble prompt (caja y máscara) con filtración, junto con ajustes de inferencia (usar la caja solo cuando concuerda con la máscara `<seg>`, y usar `<seg>` también para el último fotograma) seleccionados sobre Ref-DAVIS17 y MeViS valid_u.

## Capacidades

- Segmentación de objetos en vídeo guiada por lenguaje natural (referring video object segmentation).
- Video grounding: localización temporal y espacial de objetos descritos en lenguaje.
- Pixel grounding: generación de máscaras a nivel de píxel mediante el decodificador SAM2.
- Doble prompt caja-máscara con filtración de coherencia.
- Consistencia referencial temporal a lo largo de secuencias de vídeo.
- Generación de descripciones y métricas de grounding (METEOR y CIDEr reportados en VideoGCG).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.

## Casos de uso

- Edición de vídeo asistida por lenguaje: el modelo permite seleccionar y segmentar objetos a lo largo de un clip a partir de una descripción textual, lo que facilita el rotoscoping y el tracking de objetos.
- Anotación automática de datasets de vídeo: genera máscaras y cajas para tareas de RVOS y grounding, reduciendo el coste de etiquetado manual en pipelines de investigación.
- Vigilancia y análisis de escenas: localización de personas u objetos descritos en lenguaje dentro de grabaciones, útil para búsqueda semántica en archivos de vídeo.
- Robótica y percepción: segmentación de objetos referidos en flujos de vídeo para manipulación o navegación guiada por instrucciones.
- Análisis de contenido audiovisual: extracción de regiones de interés para indexación y resumen de material grabado.
- Investigación en MLLM con grounding: base reproducible para experimentar con doble prompt y filtración de coherencia en tareas de segmentación referencial.

## Benchmarks y rendimiento

| Benchmark | UniPixel-3B (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 74.2 | 76.4 | 74.49 |
| MeViS valid_u J&F | 59.7 | 60.7 | 59.99 |
| Ref-YouTube-VOS val J&F | 70.5 | 70.7 | 70.12 |
| VidSTG interrogative mIoU | 41.25 | 46.74 | 48.82 |
| VideoGCG mIoU | 52.0 | 54.5 | 60.3 |

Notas del autor: VidSTG evaluado sobre cada quinto ejemplo de test (2.061 de 10.303) con cajas ground-truth corregidas; VideoGCG corresponde a mevis_gcg + vidstg_gcg, con METEOR 0.169 y CIDEr 1.036; Ref-YouTube-VOS se puntúa localmente contra las anotaciones válidas, no en el servidor oficial; MeViS val no se ejecutó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de unos 3.000 millones de parámetros, se requiere memoria adicional para el decodificador SAM2 y las cabezas.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo?: no confirmado; un modelo de 3B en precisión reducida es potencialmente desplegable en GPUs de consumo, pero el pipeline completo con SAM2 y D-DETR incrementa los requisitos.
- Opciones de despliegue: el repositorio indica el código en `backbones/unipixel` del repositorio SPARROW para setup, evaluación y entrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ref-DAVIS17 J&F | MeViS valid_u J&F | Licencia |
|---|---|---|---|---|---|
| SPARROW-UniPixel-3B (este) | ~3B | No disponible | 74.49 | 59.99 | BSD-3-Clause |
| UniPixel-3B (base) | ~3B | No disponible | 74.2 (paper) | 59.7 (paper) | No disponible |
| SPARROW-UniPixel-3B (con token de caja) | ~3B | No disponible | Mismos resultados según el autor | Mismos resultados según el autor | BSD-3-Clause |

No se dispone de datos de otros modelos comparables de RVOS en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los artefactos añadidos (LoRA, cabezas, SAM2); no es un modelo autónomo y requiere el base UniPixel-3B, el proponente D-DETR y el código de SPARROW.
- Los resultados de Ref-YouTube-VOS se puntúan localmente contra anotaciones válidas, no en el servidor oficial, por lo que no son directamente comparables con cifras oficiales.
- MeViS val no se ejecutó; los ajustes de inferencia se seleccionaron sobre Ref-DAVIS17 y MeViS valid_u, lo que puede introducir sesgo de selección en los benchmarks reportados.
- VidSTG se evaluó solo sobre un subconjunto (cada quinto ejemplo) con cajas ground-truth corregidas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- La licencia BSD-3-Clause permite uso comercial, pero debe verificarse la licencia del modelo base UniPixel-3B y de los componentes adicionales (SAM2, D-DETR).
- No hay información sobre latencia, throughput ni requisitos de hardware para producción.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b-no-box-token
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
- Variante con token de caja: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b
- Proponente D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Repositorio de código: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/unipixel
- Paper (arXiv): https://arxiv.org/abs/2603.12382
