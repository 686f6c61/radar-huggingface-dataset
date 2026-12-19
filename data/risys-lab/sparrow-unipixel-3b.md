# RISys-Lab/sparrow-unipixel-3b

## Resumen

SPARROW-UniPixel-3B es un modelo de vision-lenguaje especializado en segmentacion de video y grounding referencial, desarrollado por RISys-Lab y presentado en CVPR 2026. Se construye sobre el modelo base UniPixel-3B de PolyU-ChenLab mediante un adaptador LoRA y cabezales adicionales (cabeza `<seg>`, decodificador SAM2, cabezales de caja y filtracion, y un embedding `[BOX]`) que anaden precision espacial y consistencia temporal referencial a la salida del modelo base.

El repositorio no contiene los pesos completos del modelo, sino unicamente los componentes que SPARROW anade a UniPixel-3B. Para su uso es necesario descargar tambien el modelo base, el proposer D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) y el codigo del repositorio GitHub de SPARROW. El modelo resuelve tareas de referring video object segmentation (Ref-DAVIS17, MeViS, Ref-YouTube-VOS) y video grounding (VidSTG, VideoGCG) con un unico checkpoint.

Es relevante porque demuestra que anadir modulos ligeros de grounding espacial y temporal sobre un MLLM de 3B parametros permite mejorar el rendimiento en tareas de segmentacion de video referencial sin reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM basado en UniPixel-3B (pixel_qwen2_5_vl) con adaptador LoRA y cabezales adicionales |
| Parametros totales | no disponible (el repo contiene solo los componentes anadidos, 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en UniPixel-3B, un MLLM de la familia Qwen2.5-VL (etiqueta `pixel_qwen2_5_vl`) orientado a pixel grounding. SPARROW anade sobre el modelo base un adaptador LoRA, una cabeza `<seg>` para prediccion de mascaras a nivel de pixel, un decodificador SAM2 para refinar las mascaras, cabezales de caja y filtracion, y un embedding `[BOX]` que permite introducir un prompt de caja en el flujo de inferencia. El proposer D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) genera las propuestas de caja que alimentan el sistema.

El entrenamiento combina el modelo base con el adaptador LoRA y los cabezales nuevos; no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el doble prompt (caja y mascara `<seg>`) con un cabezal de filtracion que decide cuando la caja es consistente con la mascara predicha; esta configuracion se selecciono sobre Ref-DAVIS17 y MeViS valid_u.

## Capacidades

- Segmentacion de video referencial (referring video object segmentation) a nivel de pixel.
- Grounding de video: localizacion de objetos referidos por lenguaje natural en secuencias de video.
- Generacion de mascaras de segmentacion con decodificador SAM2.
- Prediccion de cajas delimitadoras mediante el proposer D-DETR y el embedding `[BOX]`.
- Uso de un prompt dual (caja y mascara `<seg>`) con filtracion automatica de consistencia.
- Soporte de un unico checkpoint para todas las tareas evaluadas (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG, VideoGCG).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.

## Casos de uso

- Edicion y postproduccion de video: el modelo puede segmentar objetos referidos por descripcion textual (por ejemplo, "el coche rojo") en cada fotograma de una secuencia, lo que permite generar mascaras para rotoscopia o efectos especiales.
- Analisis de video para vigilancia o trafico: grounding referencial de vehiculos o personas descritas en lenguaje natural, con cajas delimitadoras y mascaras utiles para conteo y seguimiento.
- Anotacion automatica de datasets de video: generacion de mascaras y cajas de referencia para acelerar la creacion de benchmarks de segmentacion de video.
- Sistemas de asistencia a personas con discapacidad visual: descripcion y localizacion de objetos concretos en video en tiempo real mediante prompts textuales.
- Video retrieval y busqueda semantica: localizacion de segmentos de video que contienen objetos descritos por texto, usando las salidas de grounding del modelo.
- Investigacion en vision por computador: base para experimentos de grounding temporal y espacial, dado que el codigo y los componentes estan publicados bajo licencia BSD-3-Clause.
- Automatizacion de analisis de contenido audiovisual: extraccion de regiones de interes para pipelines de moderacion o clasificacion de video.

## Benchmarks y rendimiento

| Benchmark | UniPixel-3B (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 74,2 | 76,4 | 74,89 |
| MeViS valid_u J&F | 59,7 | 60,7 | 60,19 |
| Ref-YouTube-VOS val J&F | 70,5 | 70,7 | 69,82 |
| VidSTG interrogative mIoU | 41,25 | 46,74 | 48,95 |
| VideoGCG mIoU | 52,0 | 54,5 | 60,3 |

Notas de evaluacion: VidSTG se evaluo sobre una de cada cinco muestras de test (2.061 de 10.303) con cajas ground-truth corregidas; VideoGCG corresponde a mevis_gcg + vidstg_gcg con METEOR 0,169 y CIDEr 1,036; Ref-YouTube-VOS se puntuo localmente contra las anotaciones validas, no en el servidor oficial; MeViS val no se ejecuto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 3B parametros, por lo que en cuantizacion de 16 bits se situaria en torno a 6-7 GB de VRAM solo para los pesos, mas el decodificador SAM2 y el proposer D-DETR; estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible de forma confirmada; por el tamano del modelo base (3B) es plausible en GPUs con 12-24 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; el autor remite al codigo de backbones/unipixel en GitHub para setup, evaluacion y entrenamiento).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Ref-DAVIS17 J&F) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW-UniPixel-3B (este modelo) | 3B (base) + adaptador LoRA | no disponible | 74,89 | BSD-3-Clause | Hugging Face + GitHub |
| UniPixel-3B (base) | 3B | no disponible | 74,2 | no disponible | Hugging Face (PolyU-ChenLab) |
| SPARROW-UniPixel-3B sin token `[BOX]` | 3B (base) + adaptador LoRA | no disponible | mismo rendimiento segun el autor | BSD-3-Clause | Hugging Face (RISys-Lab) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos completos: es imprescindible descargar el modelo base UniPixel-3B, el proposer D-DETR (`checkpoint-360360`) y el codigo de SPARROW para poder ejecutarlo.
- Los resultados de Ref-YouTube-VOS se puntuaron localmente contra anotaciones validas, no en el servidor oficial, por lo que no son directamente comparables con cifras publicadas de otros modelos.
- MeViS val no se evaluo; VidSTG se evaluo sobre una submuestra del 20 % del conjunto de test.
- Los ajustes de inferencia (uso de la caja solo cuando coincide con la mascara `<seg>`, y uso de `<seg>` para el ultimo fotograma) se seleccionaron sobre Ref-DAVIS17 y MeViS valid_u, que tambien se reportan, lo que puede introducir sesgo de seleccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero deben revisarse las licencias del modelo base y del proposer D-DETR, que no se detallan en la informacion proporcionada.
- El numero de descargas (42) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
- Variante sin token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b-no-box-token
- Proposer D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Repositorio GitHub: https://github.com/RISys-Lab/SPARROW
- Codigo de backbones/unipixel: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/unipixel
- Project page: https://risys-lab.github.io/SPARROW/
- Paper (arXiv): https://arxiv.org/abs/2603.12382
