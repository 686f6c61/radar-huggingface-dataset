# RISys-Lab/sparrow-finetune-davis17

## Resumen

SPARROW (Spatial Precision and Temporal Referential Consistency in Pixel-Grounded Video MLLMs) es un modelo multimodal de vision-lenguaje para video desarrollado por RISys-Lab y presentado en CVPR 2026. Resuelve el problema de *video grounding* a nivel de pixel: dado un video y una referencia en lenguaje natural (por ejemplo, "el perro que corre junto al coche"), devuelve mascaras de segmentacion del objeto referido a lo largo de todos los fotogramas. Este checkpoint concreto (`sparrow-finetune-davis17`) es el ajuste fino del modelo base sobre el conjunto de referencia Ref-DAVIS17, orientado a la evaluacion de referring video object segmentation (RVOS).

El modelo se construye sobre VideoGLaMM, combinando un LLM Phi-3-mini-4k-instruct como backbone de lenguaje, un codificador de video InternVideo2 y SAM2-L como decodificador de mascaras. Incorpora ademas un modulo de propuesta de cajas (DETR-like) preentrenado en deteccion (`sparrow-det-pretrain`) para mejorar la precision espacial. El repositorio ocupa aproximadamente 10,3 GB y contiene los pesos completos del modelo.

Es relevante porque propone un enfoque de grounding de video a nivel de pixel con consistencia temporal, una tarea clave para edicion de video, robotica, vigilancia y analisis de escenas, donde los modelos MLLM de video habituales solo producen cajas delimitadoras o descripciones textuales sin localizacion espacial precisa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal MLLM de video: LLM Phi-3-mini-4k-instruct + codificador de video InternVideo2 + decodificador de mascaras SAM2-L + modulo de propuesta de cajas DETR-like |
| Parametros totales | No disponible (pesos completos ~10,3 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el LLM base Phi-3-mini-4k-instruct soporta 4K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el backbone Phi-3-mini-4k-instruct es multilingue, pero no se especifica para la tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 10,3 GB con `custom_code`; probablemente safetensors/PyTorch, no confirmado) |

## Arquitectura y entrenamiento

SPARROW se apoya en VideoGLaMM, una arquitectura MLLM de video que conecta un codificador visual de video (InternVideo2) con un LLM (Phi-3-mini-4k-instruct) mediante un proyector, y utiliza SAM2-L para generar mascaras de segmentacion a nivel de pixel. Sobre esta base, SPARROW anade un modulo de propuesta de cajas entrenado previamente en deteccion (`sparrow-det-pretrain`) que actua como proponente de regiones, y se ajusta para tareas de grounding espacial y consistencia temporal referencial.

El checkpoint `sparrow-finetune-davis17` es el ajuste fino especifico sobre Ref-DAVIS17, un benchmark de referring video object segmentation. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de un MLLM de video con un modulo de propuesta de cajas y un decodificador SAM2 para lograr grounding a nivel de pixel con consistencia temporal, superando el enfoque tipico de solo cajas o descripciones.

## Capacidades

- Video grounding a nivel de pixel: localiza y segmenta objetos referidos por lenguaje natural en video.
- Referring video object segmentation (RVOS): genera mascaras por fotograma para el objeto referido.
- Consistencia temporal referencial: mantiene la identidad del objeto a lo largo del tiempo.
- Comprension de video multimodal: el backbone LLM permite razonamiento sobre el contenido visual.
- Propuesta de cajas delimitadoras mediante el modulo DETR-like preentrenado en deteccion.
- Generacion de mascaras de alta calidad gracias a SAM2-L.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision de imagenes estaticas, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Edicion y postproduccion de video: dado un video y una descripcion textual del objeto a manipular, el modelo devuelve mascaras por fotograma que permiten aplicar rotoscopia o efectos selectivos sobre ese objeto con precision de pixel.
- Robotica y manipulacion: en un entorno con camara, el modelo puede segmentar el objeto referido por una instruccion en lenguaje natural para guiar la pinza o el planificador de movimiento.
- Vigilancia y analisis de escenas: localizar y seguir un objeto descrito por atributos ("la persona con chaqueta roja") a lo largo de una grabacion para conteo, alertas o auditoria.
- Analisis deportivo: segmentar jugadores o balones referidos por descripcion para estadisticas automaticas y trazado de trayectorias.
- Automatizacion de anotacion de datasets: generar mascaras de referencia para entrenar otros modelos de segmentacion o deteccion con menos etiquetado manual.
- Accesibilidad y descripcion visual: resaltar objetos mencionados en una narracion para generar videos accesibles o resumenes visuales con resaltado.
- Investigacion en RVOS: evaluacion y comparacion de metodos sobre Ref-DAVIS17 usando el checkpoint como linea base ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion del repositorio de GitHub del proyecto para consultar los resultados del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos completos de ~10,3 GB, se requiere al menos ~12-16 GB de VRAM en precision FP16/BF16, mas memoria adicional para el codificador InternVideo2, SAM2-L y las activaciones de video.
- GPU recomendadas: no disponible; por tamano, GPUs de 24 GB o mas (RTX 3090/4090, A10, L4) o GPUs de datacenter (A100, H100) para lotes mayores o videos largos.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 (24 GB) con precision reducida, aunque no confirmado por el autor.
- Opciones de despliegue: el autor proporciona scripts de evaluacion en el repositorio de GitHub (`eval/eval_referdavis_infer.py`, `eval/eval_referdavis_metrics.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW (finetune-davis17) | No disponible (~10,3 GB pesos) | No disponible | RVOS / video grounding a nivel de pixel | Apache 2.0 | Hugging Face + GitHub |
| VideoGLaMM | No disponible | No disponible | Video grounding y segmentacion | No disponible | Checkpoint publicado por sus autores |
| LLaVA-Video / Video-LLaVA | No disponible | No disponible | Comprension de video (sin mascaras de pixel) | No disponible | Hugging Face |
| SAM2 | No disponible | No aplica | Segmentacion de video (sin lenguaje) | No disponible | Meta AI |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al depender de datasets de video y de un LLM base, puede heredar sesgos de genero, raza y contexto de esos datos.
- Riesgo de alucinacion: el backbone LLM puede generar descripciones o referencias incorrectas; en grounding, puede segmentar objetos erroneos si la referencia es ambigua.
- Limitaciones de contexto o idioma: el LLM base Phi-3-mini-4k-instruct tiene ventana de 4K tokens; no se documenta el soporte multilingue de la tarea de grounding.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los componentes (VideoGLaMM, InternVideo2, SAM2-L, Phi-3-mini-4k-instruct, VideoGPT-plus) que pueden tener terminos propios.
- Caveats para produccion: el modelo requiere descargar y configurar multiples checkpoints adicionales (VideoGLaMM, InternVideo2, SAM2-L, VideoGPT-plus Phi3-mini-4k, sparrow-det-pretrain) y usar `custom_code`; el pipeline es complejo y no se documenta despliegue optimizado (vLLM, TensorRT, etc.). El checkpoint esta ajustado especificamente a Ref-DAVIS17, por lo que su generalizacion a otros dominios no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-finetune-davis17
- Repositorio GitHub: https://github.com/RISys-Lab/SPARROW
- Articulo (arXiv): https://arxiv.org/abs/2603.12382
- Checkpoint general fine-tuned: https://huggingface.co/RISys-Lab/sparrow-finetune
- Checkpoint det-pretrain: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
