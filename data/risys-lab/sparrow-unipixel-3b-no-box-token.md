# RISys-Lab/sparrow-unipixel-3b-no-box-token

## Resumen

SPARROW-UniPixel-3B (variante sin token `[BOX]`) es un adaptador de aprendizaje sobre UniPixel-3B, un modelo multimodal de vision-lenguaje orientado a segmentacion de video referida (Referring Video Object Segmentation) y grounding de video. Lo desarrolla el laboratorio RISys-Lab y se presenta en el articulo SPARROW (CVPR 2026), centrado en mejorar la precision espacial y la consistencia referencial temporal en modelos MLLM con grounding a nivel de pixel.

El repositorio no contiene un modelo completo, sino unicamente los componentes que SPARROW anade sobre UniPixel-3B: un adaptador LoRA, una cabeza `<seg>`, un decodificador SAM2 y cabezas de caja (box) y filtracion. En esta variante, la caja del prompt dual se selecciona mediante la cabeza de filtracion a partir del token `<seg>` en lugar de usar un token `[BOX]` dedicado.

Es relevante porque propone un unico checkpoint para todos los benchmarks evaluados, con mejoras notables en tareas de grounding de video (VidSTG, VideoGCG) manteniendo el rendimiento en segmentacion referida (Ref-DAVIS17, MeViS, Ref-YouTube-VOS). El modelo base tiene 3B de parametros y la licencia es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM multimodal basado en UniPixel-3B (pixel_qwen2_5_vl) con adaptador LoRA, cabeza `<seg>`, decodificador SAM2 y cabezas de caja y filtracion |
| Parametros totales | 3B en el modelo base (no se indica el numero de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SPARROW se construye sobre UniPixel-3B, un modelo de la familia Qwen2.5-VL adaptado a procesamiento de pixel (tag `pixel_qwen2_5_vl`). El repositorio contiene solo los modulos anadidos: un adaptador LoRA sobre el backbone, una cabeza `<seg>` que produce la mascara a nivel de pixel, un decodificador SAM2 para refinar la segmentacion, y cabezas de caja y filtracion que permiten seleccionar la caja del prompt dual sin necesidad de un token `[BOX]` explicito. Ademas, requiere un proposer D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) guardado como `ddetr_sam2`.

La innovacion principal es el mecanismo de prompt dual: la caja se usa solo cuando concuerda con la mascara generada por `<seg>`, y `<seg>` tambien actua como prompt para el ultimo fotograma. Estos ajustes de inferencia se seleccionaron sobre Ref-DAVIS17 y MeViS valid_u. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Segmentacion de video referida (Referring Video Object Segmentation): genera mascaras a nivel de pixel a partir de descripciones textuales.
- Grounding de video: localizacion espacio-temporal de objetos referidos por lenguaje.
- Prompt dual con caja y mascara: seleccion automatica de la caja mediante la cabeza de filtracion a partir del token `<seg>`.
- Procesamiento de video multi-fotograma con consistencia temporal.
- Capacidades de vision-lenguaje heredadas de UniPixel-3B (Qwen2.5-VL) para comprension de imagenes y video.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Segmentacion de objetos en video para edicion y postproduccion: dado un video y una descripcion textual ("el ciclista con casco rojo"), el modelo genera mascaras por fotograma que permiten aislar el objeto para composicion o rotoscopia automatizada.
- Analisis de video de vigilancia o trafico: localizar y seguir vehiculos o peatones descritos por atributos, usando el grounding espacio-temporal para generar trayectorias y conteos.
- Anotacion automatica de datasets de video: generar mascaras y cajas pseudo-etiquetadas para entrenar modelos de segmentacion, reduciendo el coste de etiquetado manual.
- Interfaces de busqueda visual en video: permitir consultas en lenguaje natural sobre archivos de video ("cuando el presentador senala la pantalla") y devolver el intervalo y la region relevantes.
- Robotica y conduccion autonoma: segmentacion referida de objetos relevantes en secuencias de camara para tareas de navegacion o manipulacion asistida por lenguaje.
- Analisis deportivo: seguimiento de jugadores o balones descritos por lenguaje para generar estadisticas y clips automaticos.
- Accesibilidad: generacion de descripciones localizadas de objetos en video para personas con discapacidad visual, indicando donde y cuando aparece cada elemento.

## Benchmarks y rendimiento

| Benchmark | UniPixel-3B (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 74.2 | 76.4 | 74.49 |
| MeViS valid_u J&F | 59.7 | 60.7 | 59.99 |
| Ref-YouTube-VOS val J&F | 70.5 | 70.7 | 70.12 |
| VidSTG interrogative mIoU | 41.25 | 46.74 | 48.82 |
| VideoGCG mIoU | 52.0 | 54.5 | 60.3 |

Notas de evaluacion: VidSTG se evaluo sobre 1 de cada 5 muestras de test (2.061 de 10.303) con cajas ground-truth corregidas. VideoGCG corresponde a mevis_gcg + vidstg_gcg, con METEOR 0.169 y CIDEr 1.036. Ref-YouTube-VOS se puntuo localmente contra las anotaciones validas, no en el servidor oficial. MeViS val no se ejecuto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de 3B mas el decodificador SAM2 y el proposer D-DETR, se espera un consumo superior al de un 3B de texto puro.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; un modelo de 3B suele ser viable en GPUs de 16-24 GB con cuantizacion, pero no hay datos confirmados para este pipeline.
- Opciones de despliegue: no disponible; el repositorio remite al codigo de `backbones/unipixel` en el repositorio de GitHub de SPARROW para setup, evaluacion y entrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de segmentacion de video referida. Como referencia interna, el mismo modelo con token `[BOX]` dedicado (RISys-Lab/sparrow-unipixel-3b) obtiene puntuaciones equivalentes segun la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW-UniPixel-3B (sin `[BOX]`) | 3B (base) | no disponible | Ver tabla de benchmarks | BSD-3-Clause | Hugging Face |
| SPARROW-UniPixel-3B (con `[BOX]`) | 3B (base) | no disponible | Equivalente segun la model card | BSD-3-Clause | Hugging Face |
| UniPixel-3B (base) | 3B | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base UniPixel-3B, el proposer D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) y el codigo del repositorio de GitHub para funcionar.
- Los ajustes de inferencia (uso de la caja solo si concuerda con la mascara `<seg>`, y `<seg>` como prompt del ultimo fotograma) se eligieron sobre Ref-DAVIS17 y MeViS valid_u, por lo que puede existir sobreajuste a esos conjuntos.
- Ref-YouTube-VOS se evaluo localmente y no en el servidor oficial; MeViS val no se ejecuto, lo que limita la comparabilidad con resultados publicados.
- VidSTG se evaluo sobre una submuestra del 20% del test, con cajas ground-truth corregidas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero debe verificarse la licencia del modelo base UniPixel-3B y del proposer D-DETR, no indicadas en la informacion disponible.
- El repositorio tiene un tamano de 0.1 GB, coherente con contener solo adaptadores y cabezas, no pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b-no-box-token
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
- Variante con token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-unipixel-3b
- Proposer D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Pagina del proyecto: https://risys-lab.github.io/SPARROW/
- Articulo (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio de codigo: https://github.com/RISys-Lab/SPARROW
- Codigo del backbone: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/unipixel
