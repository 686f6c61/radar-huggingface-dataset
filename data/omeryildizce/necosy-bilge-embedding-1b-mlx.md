# omeryildizce/Necosy-Bilge-Embedding-1B-MLX

## Resumen

Necosy-Bilge-Embedding-1B-MLX es una conversion independiente a formato MLX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado por el usuario omeryildizce y basado en el modelo del centro de investigacion BILGEM de TUBITAK. Se trata de un modelo de 1B de parametros orientado a sentence-similarity y recuperacion semantica de documentos, con soporte principal para turco e ingles. Su proposito es encontrar fragmentos relevantes dentro de documentos aunque las palabras exactas de la consulta no aparezcan de forma literal, generando vectores de 2048 dimensiones para consultas y pasajes.

La relevancia del modelo en la fecha actual (diciembre de 2026) reside en su formato MLX, que permite ejecutar la recuperacion semantica de forma local y offline en equipos Apple Silicon con Metal, sin enviar documentos a servidores externos. El repositorio pesa 2,1 GB e incluye porciones cuantizadas de 4 y 8 bits en safetensors. No obstante, el modelo tiene 0 descargas y 0 likes, un aviso explicito de que no es un producto oficial de TUBITAK ni tiene partenariado con BILGEM, y una licencia comunitaria propia (bilge-community-1.0) que debe revisarse antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en transformers (el registro indica "llama" como arquitectura base; capa de embeddings de 2048 dimensiones) |
| Parametros totales | no disponible (el nombre del modelo indica 1B) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (713,42 MB) y 8 bits (1347,41 MB) en formato MLX |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" con nombre propio; enlace: https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Las etiquetas del repositorio indican "llama" y "custom_code", con pipeline de sentence-similarity. El modelo original es BILGEM-AI/Bilge-embedding-1B, y esta version es una cuantizacion a 4 y 8 bits realizada con MLX (la etiqueta de modelo base indica base_model_relation: quantized). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion principal de esta version es su conversion a MLX para ejecucion local en Apple Silicon con acceso a Metal, mediante los paquetes mlx==0.33.0 y tokenizers. El uso requiere el archivo config.json, tokenizer.json y los scripts del directorio examples (embed.py y mlx_encoder.py). Los vectores generados tienen 2048 dimensiones con norma aproximada igual a 1. El modelo genera representaciones separadas para consultas y pasajes, aplicando una instruccion concreta (la cadena "Sorgu:" en turco) a las consultas y un espaciado especifico a los pasajes, tal como lo gestiona el script de ejemplo.

## Capacidades

- Generacion de representaciones vectoriales (embeddings) de 2048 dimensiones para consultas y pasajes.
- Sentence-similarity y busqueda semantica dentro de documentos, capaz delocalizar fragmentos relacionados aunque no contengan las mismas palabras.
- Funcionamiento offline y local en dispositivos Apple Silicon con Metal, sin necesidad de enviar documentos a un servidor.
- Soporte de dos variantes de cuantizacion (4 y 8 bits) seleccionables segun el equilibrio deseado entre tamano, memoria y fidelidad de resultados.
- Soporte multilingue limitado a turco e ingles.
- No se documenta tool calling, function calling, capacidades de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Recuperacion de informacion sobre contratos y documentos legales: el modelo encuentra secciones relevantes aunque la consulta no comparta las palabras exactas del documento, por ejemplo una pregunta sobre la subida del alquiler que recupera una clausula sobre incremento ligado al IPC (TFE).
- Busqueda semantica en un corpus documental interno: la aplicacion divide los documentos en fragmentos de hasta 500 caracteres, calcula los embeddings con este modelo y ordena los resultados por similitud, permitiendo encontrar informacion relevante en bibliotecas de documentos extensas.
- Sistemas RAG locales en entornos sin conexion: al ejecutarse con MLX en Apple Silicon, permite construir un pipeline de recuperacion que no envia documentos confidenciales a la nube.
- Asistencia en gestion documental con OCR: en documentos escaneados en los que se extrae el texto mediante herramientas OCR, la variante de 8 bits ofrece resultados mas cercanos al modelo original cuando existen errores de reconocimiento de texto.
- Prototipado de buscadores semanticos en turco: dado que el modelo esta entrenado para turco e ingles, sirve para validar conceptos de busqueda semantica en aplicaciones orientadas al mercado turco.
- Procesamiento batch de documentos para extraccion de vectores: el modelo produce embeddings normalizados de 2048 dimensiones que pueden almacenarse en una base de datos vectorial para consultas posteriores, requiriendo regenerar los vectores si se cambia de version cuantizada.

## Benchmarks y rendimiento

El autor publica resultados de recuperacion sobre un conjunto de prueba propio ("Bulgu") con 30 documentos ficticios de 180 paginas y 200 preguntas (160 con respuesta en los documentos y 40 sin respuesta). Las metricas miden si la pagina correcta aparece en primer lugar, dentro del top 5, el MRR y el numero de falsos positivos en preguntas sin respuesta. El pipeline combina busqueda por palabras y busqueda semantica mediante fusion RRF, con fragmentos de hasta 500 caracteres y dos frases.

| Version | Primer lugar | Top 5 | MRR | Falso positivo |
|---|---:|---:|---:|---:|
| Q4_K_M | 116/160 | 145/160 | 0,7906 | 6/40 |
| Q5_K_M | 115/160 | 145/160 | 0,7905 | 6/40 |
| Q6_K | 114/160 | 143/160 | 0,7842 | 5/40 |
| Q8_0 | 113/160 | 143/160 | 0,7799 | 5/40 |
| MLX 4bit | 110/160 | 143/160 | 0,7687 | 5/40 |
| MLX 8bit | 113/160 | 143/160 | 0,7793 | 5/40 |

En un conjunto de desarrollo adicional de 300 preguntas (240 con respuesta y 60 sin respuesta), las variedades GGUF Q4_K_M y Q5_K_M alcanzan 168/240 y 163/240 en primer lugar, respectivamente, con MRR de 0,7853 y 0,7687. La parte de la tabla correspondiente a MLX 4bit queda truncada en la informacion disponible.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: no disponible de forma explicita; los pesos ocupan 713,42 MB en 4 bits y 1347,41 MB en 8 bits, pero el tamano del archivo no equivale a la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta disenado para Apple Silicon con acceso a Metal (el autor cita Python 3.12 y Metal en un Mac).
- Capacidad en GPU de consumo: no se documenta compatibilidad con GPUs NVIDIA; al ser un formato MLX, su ejecucion nativa esta orientada a chips Apple Silicon (M-series). La ejecucion en otros entornos no esta verificada en la informacion proporcionada.
- Opciones de despliegue: MLX (libreria `mlx==0.33.0`) junto con `tokenizers` en Python. El repositorio incluye los scripts `examples/embed.py` y `examples/mlx_encoder.py`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Necosy-Bilge-Embedding-1B-MLX | ~1B (indicado en el nombre) | no disponible | MRR 0,7687 (4bit) y 0,7793 (8bit) en prueba propia con 200 preguntas | bilge-community-1.0 | Hugging Face, 0 descargas, 0 likes |
| BILGEM-AI/Bilge-embedding-1B | 1B (modelo original) | no disponible | no disponible en la informacion | licencia del modelo original (no disponible en detalle) | Hugging Face (modelo base) |
| Variantes GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 | ~1B | no disponible | Primer lugar 113-116/160; MRR 0,7799-0,7906 en la misma prueba | no disponible en esta ficha | Mencionadas en los resultados del autor del repositorio |

El unico referente directo en la informacion proporcionada es el modelo base BILGEM-AI/Bilge-embedding-1B, del que este repositorio es una cuantizacion MLX. No se dispone de datos de modelos comparables externos en la documentacion analizada.

## Limitaciones y advertencias

- El autor declara de forma explicita que esta conversion es independiente y que no tiene partenariado con TUBITAK ni BILGEM, y que no es un producto oficial de esas instituciones. No debe presentarse como tal.
- La licencia bilge-community-1.0 no es una licencia estandar (MIT, Apache, CC, etc.); es imprescindible revisar el enlace https://bilge.gov.tr/license antes de cualquier uso comercial o de distribucion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-28; la validacion comunitaria es practicamente nula.
- Los resultados de recuperacion son sobre documentos ficticios y un conjunto propio, y el propio autor advierte de que en documentos reales los resultados pueden variar, recomendando verificar especialmente numeros y fechas en la pagina original.
- El modelo no abre PDFs, no localiza numeros de pagina ni redacta respuestas; solo produce vectores. Los documentos escaneados requieren un paso previo de OCR, y el autor recomienda la version de 8 bits cuando existen errores de OCR.
- Para buscar en un documento es necesario usar la misma version cuantizada para consultas y pasajes; si se cambia de version, hay que regenerar los vectores de los documentos.
- Soporte de idiomas limitado a turco e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion o falsos positivos: en la prueba del autor, 5 de las 40 preguntas sin respuesta en el documento devolvieron un falso positivo con las versiones MLX.
- La ejecucion documentada se restringe a Apple Silicon con Metal y Python 3.12; no hay evidencia de despliegue en GPUs de servidor ni en otros frameworks de inferencia.
- No se dispone de datos de sesgos, contexto maximo efectivo ni estabilidad en produccion de servidor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Ejemplos y scripts: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/tree/main/examples
- Archivo config.json: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/blob/main/config.json
- Archivo tokenizer.json: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/blob/main/tokenizer.json
- Pesos 4 bits: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/blob/main/Necosy-Bilge-Embed-MLX-4bit.safetensors
- Pesos 8 bits: https://huggingface.co/omeryildizce/Necosy-Bilge-Embedding-1B-MLX/blob/main/Necosy-Bilge-Embed-MLX-8bit.safetensors
