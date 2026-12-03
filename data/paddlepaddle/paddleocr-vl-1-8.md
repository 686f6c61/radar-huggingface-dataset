# PaddlePaddle/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es un modelo especializado en análisis y extracción de contenido de documentos (document parsing) desarrollado por PaddlePaddle, el equipo detrás del framework de deep learning homónimo. Se trata de un modelo de imagen-a-texto (image-to-text) orientado a OCR de alta precisión, con capacidad para interpretar maquetación (layout), tablas, fórmulas matemáticas, gráficos y sellos, además de realizar detección de texto (spotting) sobre imágenes de documentos.

El modelo es relevante porque combina en una única arquitectura de algo menos de mil millones de parámetros (958.588.736 según los pesos en safetensors) tareas que tradicionalmente requerían pipelines de varios modelos especializados: detección de regiones, reconocimiento de texto, reconstrucción de estructura y transcripción de elementos no textuales. Su licencia Apache 2.0 y su tamaño contenido lo hacen desplegable en hardware modesto, lo que resulta atractivo para digitalización masiva de archivos, automatización documental y pipelines de RAG sobre PDFs escaneados.

La model card lo etiqueta con ERNIE4.5 y declara soporte de inglés, chino y multilingüe. El repositorio ocupa 3,8 GB e incluye pesos en safetensors con código personalizado (`custom_code`), lo que implica que la inferencia requiere cargar módulos propios del proyecto PaddleOCR más allá de un `transformers` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como `paddleocr_vl` y asociada a ERNIE4.5; no se detalla en la informacion proporcionada) |
| Parametros totales | 958.588.736 (≈0,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`; tamano del repo 3,8 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que la asocian a ERNIE4.5 y al pipeline `image-text-to-text` con libreria PaddleOCR. El modelo se presenta como un sistema de parsing de documentos que integra reconocimiento de texto, analisis de layout, tablas, formulas, graficos y sellos, pero no se especifica si emplea un transformer vision-language convencional, un encoder visual acoplado a un decoder de lenguaje ni el mecanismo de atencion utilizado.

Respecto al entrenamiento, la model card (en sus comentarios internos) senala que el entrenamiento de la version 1.8 parte de PaddleOCR-VL-1.6, aunque no se aportan datos sobre volumen de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Todos estos extremos deben considerarse "no disponible" a partir de la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, con salida en texto.
- Analisis de maquetacion (layout): identificacion y ordenacion de bloques de contenido en la pagina.
- Extraccion de tablas, con transcripcion de su estructura.
- Reconocimiento de formulas matematicas.
- Interpretacion de graficos (chart) presentes en documentos.
- Deteccion de sellos (seal).
- Deteccion y localizacion de texto (spotting) sobre la imagen.
- Conversacion multimodal imagen-texto (pipeline `image-text-to-text`, etiqueta `conversational`).
- Soporte multilingue declarado: ingles, chino y otros idiomas (multilingual).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo transcribe texto y reconstruye la estructura de la pagina, lo que permite convertir lotes de PDFs en texto indexable para busqueda o RAG.
- Extraccion de datos de facturas y albaranes: al reconocer tablas y layout, puede aislar lineas de detalle, importes y campos clave para alimentar sistemas de contabilidad.
- Procesamiento de documentacion cientifica y tecnica: la capacidad de leer formulas y graficos lo hace adecuado para ingerir papers y manuales en repositorios de conocimiento.
- Automatizacion de back-office con documentos sellados: la deteccion de sellos permite validar la presencia de firmas o estampillas en contratos y certificados.
- Construccion de pipelines RAG sobre PDFs corporativos: la salida estructurada (bloques, tablas, formulas) mejora la calidad de los fragmentos que se indexan en un motor vectorial.
- Digitalizacion de documentacion multilingue: con soporte de ingles, chino y otros idiomas, sirve para archivos con mezcla de idiomas sin desplegar varios modelos.
- Extraccion de datos de formularios e informes financieros: las tablas y graficos pueden convertirse en representaciones textuales para su analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 958.588.736 parametros, los pesos en precision completa ocuparian del orden de 3,8 GB (coincide con el tamano del repo), por lo que en fp16 cabria en GPUs consumer con 8 GB o mas, y en cuantizaciones de 8 o 4 bits en GPUs de 4-6 GB. Estas cifras son una estimacion a partir del numero de parametros, no un dato publicado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una RTX 4090 o una A100/H100 serian sobredimensionadas para los pesos, aunque el rendimiento real depende del encoder visual y del preprocesado de imagenes.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en fp16; no confirmado por el autor.
- Opciones de despliegue: al usar `custom_code` y la libreria PaddleOCR, el despliegue previsible pasa por PaddleOCR/PaddlePaddle; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no cuantificado por el autor; en tareas de OCR y parsing, la generacion libre puede producir transcripciones incorrectas en documentos de baja calidad, por lo que conviene validar la salida.
- Cobertura idiomatica declarada limitada a ingles, chino y "multilingual" sin detalle; el rendimiento en espanol u otros idiomas no esta documentado.
- Longitud de contexto no especificada, lo que impide planificar el procesamiento de documentos muy extensos o de multiples paginas en una sola pasada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `custom_code` y la libreria PaddleOCR, lo que anade dependencias tecnicas al despliegue.
- La model card contiene comentarios internos sin resolver (licencia y `base_model` por confirmar), lo que sugiere documentacion incompleta.
- No se documentan mecanismos de tool calling ni de razonamiento agente, por lo que no debe asumirse su uso como orquestador.

## Enlaces

- Hugging Face: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.8
- Paper (referencia arXiv indicada en las etiquetas): arxiv:2612.04209
