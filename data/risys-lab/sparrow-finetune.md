# RISys-Lab/sparrow-finetune

## Resumen

SPARROW es un modelo multimodal de vision-lenguaje especializado en video-grounding a nivel de pixel, desarrollado por RISys-Lab y presentado en CVPR 2026. Su tarea principal es la segmentacion de objetos referidos en video (referring video object segmentation): dado un video y una instruccion textual en lenguaje natural, el modelo devuelve mascaras de segmentacion precisas a nivel de pixel para el objeto descrito, manteniendo consistencia temporal entre fotogramas.

El modelo se construye sobre VideoGLaMM, combinando un LLM Phi-3-mini-4k con un codificador de video InternVideo2 y SAM2-L para la generacion de mascaras. Esta publicacion en Hugging Face corresponde al checkpoint fine-tuned que utiliza la demo conversacional del repositorio oficial, con aproximadamente 10 GB de pesos. La relevancia actual radica en que aborda uno de los problemas abiertos en modelos multimodales de video: pasar de bounding boxes o descripciones textuales a segmentacion densa y temporalmente coherente guiada por lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: LLM Phi-3-mini-4k + encoder de video InternVideo2 + SAM2-L para mascaras, con modulo de propuestas de cajas (detector DETR) |
| Parametros totales | no disponible (tamano del repo: 10,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el LLM base es Phi-3-mini-4k, con contexto de 4k tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explicitamente; pesos PyTorch (repo de 10,3 GB) |

## Arquitectura y entrenamiento

SPARROW sigue un esquema de modelo multimodal de video con tres componentes acoplados: un LLM Phi-3-mini-4k que procesa las instrucciones textuales, un encoder de video InternVideo2 que extrae representaciones espacio-temporales de los fotogramas, y SAM2-L que convierte las propuestas del modelo en mascaras de segmentacion a nivel de pixel. Adicionalmente, el pipeline emplea un modulo de propuestas de cajas basado en DETR (checkpoint `sparrow-det-pretrain`, guardado como `checkpoints_hf/ddetr_sam2`) que genera las cajas candidatas sobre las que se construyen las mascaras.

El modelo se presenta como un fine-tuning de VideoGLaMM (el propio VideoGLaMM, con checkpoint liberado por sus autores, es un requisito de la demo). El articulo se titula "SPARROW: Learning Spatial Precision and Temporal Referential Consistency in Pixel-Grounded Video MLLMs", lo que indica que el entrenamiento se centra en dos objetivos: precision espacial en la localizacion a nivel de pixel y consistencia referencial temporal a lo largo del video. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Segmentacion de objetos en video referidos por lenguaje natural (referring video object segmentation), devolviendo mascaras a nivel de pixel.
- Video-grounding a nivel de pixel: localizacion espacial densa de objetos descritos textualmente.
- Grounding de cajas (box grounding) mediante el modulo de propuestas DETR, con modo de depuracion de propuestas (`--proposal_debug_modes both`).
- Comprension multimodal de video: el LLM Phi-3-mini-4k integra la informacion visual del encoder InternVideo2 con el prompt textual.
- Interaccion conversacional en la demo del repositorio (`chat.py`), con entrada de video y prompt de texto.
- Consistencia temporal de las mascaras a lo largo de los fotogramas del video.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Edicion y postproduccion de video: dado un video y una instruccion como "segmenta el caballo que salta" (ejemplo de la propia model card), el modelo genera mascaras por fotograma que permiten aislar el objeto para composicion, rotoscopia o efectos especiales, reduciendo el trabajo manual de anotacion.
- Analisis de video deportivo: segmentar jugadores o balones referidos por descripcion textual para generar estadisticas de trayectoria y posesion, aprovechando la consistencia temporal de las mascaras.
- Vigilancia y analisis de escenas: localizar y seguir objetos descritos por lenguaje natural (vehiculos, personas, animales) en grabaciones, con salida a nivel de pixel para medicion de areas y trayectorias.
- Anotacion automatica de datasets: generar mascaras de referencia para entrenar o evaluar modelos de segmentacion de video, usando el modo de depuracion de propuestas para inspeccionar cajas candidatas.
- Robotica y conduccion asistida: segmentar objetos referidos en secuencias de camara para tareas de percepcion que requieren localizacion densa y no solo cajas delimitadoras.
- Investigacion en modelos multimodales de video: el checkpoint sirve como linea base fine-tuned para experimentos de grounding a nivel de pixel, con variantes publicadas para Ref-DAVIS17 y otros backbones (UniPixel-3B, GLUS).
- Demos interactivas: la demo conversacional del repositorio permite probar el modelo con videos propios y prompts en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion del repositorio de GitHub para los resultados del articulo, pero no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan aproximadamente 10 GB, por lo que se requiere al menos ese espacio en GPU para cargar el checkpoint completo, mas el resto de checkpoints auxiliares (VideoGLaMM, InternVideo2, SAM2-L, VideoGPT-plus Phi3-mini-4k y el detector DETR).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del pipeline (multiples modelos acoplados) se recomienda una GPU de gama alta con VRAM suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el repositorio oficial proporciona un script de chat (`chat.py`) con argumentos `--llava_version_or_path`, `--input_path`, `--prompt_text`, `--vis_save_path` y `--proposal_debug_modes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW (este modelo) | no disponible (repo 10,3 GB) | no disponible | Referring video object segmentation a nivel de pixel | Apache 2.0 | Hugging Face (RISys-Lab/sparrow-finetune) |
| VideoGLaMM | no disponible | no disponible | Video grounding multimodal (base de SPARROW) | no disponible | Checkpoint liberado por sus autores |
| RISys-Lab/sparrow-finetune-davis17 | no disponible | no disponible | Variante fine-tuned para Ref-DAVIS17 | Apache 2.0 | Hugging Face |
| RISys-Lab/sparrow-det-pretrain | no disponible | no disponible | Detector de cajas (propuestas) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al depender de un LLM (Phi-3-mini-4k) para interpretar el prompt, existe riesgo de interpretaciones erroneas de la referencia textual.
- Limitaciones de contexto o idioma: el LLM base Phi-3-mini-4k tiene una ventana de 4k tokens; no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el pipeline depende de checkpoints de terceros (VideoGLaMM, InternVideo2, SAM2-L, VideoGPT-plus, Phi-3-mini-4k) cuyas licencias deben verificarse por separado.
- Despliegue complejo: requiere descargar y configurar multiples checkpoints auxiliares y un checkpoint de deteccion guardado en una ruta concreta (`checkpoints_hf/ddetr_sam2`), lo que complica la puesta en produccion.
- Repositorio de gran tamano (10,3 GB) y solo 69 descargas en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.
- El modelo esta orientado exclusivamente a segmentacion de video referida; no es un asistente generalista de texto.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-finetune
- Articulo (arXiv): https://arxiv.org/abs/2603.12382
- Pagina del proyecto: https://risys-lab.github.io/SPARROW/
- Repositorio GitHub: https://github.com/RISys-Lab/SPARROW
- Variante Ref-DAVIS17: https://huggingface.co/RISys-Lab/sparrow-finetune-davis17
- Detector preentrenado: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Seccion "More Backbones" del repositorio: https://github.com/RISys-Lab/SPARROW#-more-backbones
- Seccion de evaluacion del repositorio: https://github.com/RISys-Lab/SPARROW#-evaluation
