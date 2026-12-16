# qualcomm/Qwen3-Embedding-0.6B

## Resumen

Qwen3-Embedding-0.6B es un modelo de embeddings de texto de 0,6 mil millones de parametros desarrollado originalmente por el equipo Qwen (Alibaba) y redistribuido por Qualcomm en una version optimizada para dispositivos con chips Snapdragon. El modelo transforma texto en vectores densos de 1024 dimensiones orientados a tareas de recuperacion de informacion, similitud semantica y clasificacion. La version de Qualcomm no es un modelo nuevo, sino un paquete de exportacion con artefactos precompilados (GGUF en cuantizacion q8_0) y herramientas para ejecutarlo en el runtime GenieX sobre hardware Snapdragon.

La relevancia de esta ficha radica en que demuestra el patron de despliegue en el borde (edge) de un modelo de embeddings: el modelo base es pequeno (28 capas, 16 cabezas de atencion con 8 cabezas KV mediante GQA, dimension de cabeza 128) y esta disenado para producir un unico embedding por pasada de prefill, sin fase de decodificacion. Qualcomm publica metricas de rendimiento (tokens por segundo) especificas para chips como Snapdragon 8 Elite, X2 Elite, X Elite y las plataformas Dragonwing IQ-8275 e IQ-9075, con longitudes de contexto de 512 y 4096 tokens.

Aunque la etiqueta de pipeline del repositorio es `text-generation`, la model card aclara que el uso real es la generacion de embeddings con pooling del ultimo token y normalizacion L2. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (16 cabezas de atencion, 8 cabezas KV, dimension de cabeza 128) |
| Parametros totales | 0,6 mil millones (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 y 4096 tokens (configuraciones evaluadas en la model card) |
| Tipos de cuantizacion | q8_0 (GGUF, runtime GENIEX_LLAMACPP) |
| Idiomas soportados | 100+ idiomas naturales y lenguajes de programacion (segun la model card del modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q8_0) y artefactos PyTorch/Qualcomm AI Hub |
| Dimension de embedding | 1024 |
| Estrategia de pooling | Pooling del ultimo token con normalizacion L2 |
| Numero de capas | 28 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 28 capas con atencion de consulta agrupada (GQA): 16 cabezas de atencion y 8 cabezas de clave/valor, con dimension de cabeza de 128. La salida se obtiene mediante pooling del ultimo token seguido de normalizacion L2, lo que produce un vector de 1024 dimensiones por entrada. Al tratarse de un modelo de embeddings, no existe fase de decodificacion autoregresiva: cada prompt se procesa en una unica pasada de prefill.

La model card de Qualcomm no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia al entrenamiento es la remision al modelo original de Qwen (Qwen/Qwen3-Embedding-0.6B) y al articulo arXiv:2506.05176, donde se describe el modelo base. La aportacion especifica de Qualcomm es la exportacion y optimizacion para el runtime GenieX y el ecosistema Qualcomm AI Hub Models, con compilacion, profiling y evaluacion sobre dispositivos Snapdragon.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones para recuperacion, similitud semantica y clasificacion.
- Recuperacion multilingue y cross-lingual en mas de 100 idiomas naturales.
- Recuperacion de codigo y soporte de lenguajes de programacion (segun la model card del modelo original).
- Procesamiento de prompts de hasta 512 y 4096 tokens en las configuraciones evaluadas.
- Ejecucion en dispositivo (on-device) mediante el runtime GenieX con pesos GGUF q8_0.
- Exportacion personalizada con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo mediante la libreria Qualcomm AI Hub Models.
- No dispone de tool calling, modo de razonamiento, vision ni audio segun la informacion disponible.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el modelo genera embeddings de 1024 dimensiones en el propio dispositivo, lo que permite indexar y consultar documentos locales sin enviar datos a la nube. Su tamano de 0,6B y la cuantizacion q8_0 lo hacen viable en telefonos con Snapdragon 8 Elite.
- Recuperacion aumentada (RAG) en el borde: se usa como codificador de consultas y pasajes en un pipeline RAG ejecutado localmente, con contexto de hasta 4096 tokens para fragmentos largos.
- Clasificacion de texto y deteccion de intenciones: los embeddings normalizados permiten entrenar clasificadores ligeros (regresion logistica, SVM) sobre vectores de 1024 dimensiones para enrutar tickets o correos.
- Deduplicacion y agrupamiento de documentos: la similitud coseno entre embeddings sirve para detectar duplicados y agrupar noticias o registros en aplicaciones de gestion documental.
- Recuperacion de codigo en asistentes de desarrollo locales: el soporte de lenguajes de programacion permite indexar repositorios y sugerir fragmentos relevantes en IDE sin conexion.
- Sistemas de recomendacion basados en contenido: se codifican descripciones de productos o articulos y se calcula la similitud con el perfil del usuario para generar recomendaciones en tiempo real.
- Moderacion y filtrado semantico en el dispositivo: la comparacion de embeddings contra una lista de referencias permite detectar contenido sensible sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB, etc.) en la informacion disponible. La model card de Qualcomm solo incluye metricas de rendimiento (tokens por segundo) del runtime GENIEX_LLAMACPP con precision q8_0:

| Chipset | Contexto | Tokens por segundo (rango observado) |
|---|---|---|
| Snapdragon 8 Elite for Galaxy | 512 | 49,7 - 68,4 |
| Snapdragon 8 Elite for Galaxy | 4096 | 12,9 - 35,4 |
| Snapdragon X2 Elite | 512 | 87,3 - 110,7 |
| Snapdragon X2 Elite | 4096 | 40,6 - 50,7 |
| Snapdragon X Elite | 512 | 50,7 - 63,8 |
| Snapdragon X Elite | 4096 | 20,7 - 24,2 |
| Dragonwing IQ-8275 | 512 | 6,6 - 43,2 |
| Dragonwing IQ-8275 | 4096 | 2,6 - 17,7 |
| Dragonwing IQ-9075 | 512 | 26,3 - 66,8 |

Los rangos reflejan las distintas ejecuciones publicadas por Qualcomm para cada chipset y configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B parametros en q8_0 el peso ronda los 0,6 GB, por lo que cabe holgadamente en memoria de dispositivos moviles y GPUs consumer.
- GPU recomendadas: el despliegue objetivo son los chips Snapdragon (8 Elite, X2 Elite, X Elite) y las plataformas Dragonwing IQ-8275 e IQ-9075 mediante el runtime GenieX.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,6B en q8_0, es viable en GPUs consumer de gama media y en CPU.
- Opciones de despliegue: GenieX (runtime de Qualcomm), llama.cpp (formato GGUF), Qualcomm AI Hub Workbench para compilacion y profiling, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput estimados: entre 2,6 y 110,7 tokens por segundo segun chipset y contexto (vease la tabla de rendimiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Embedding-0.6B (Qualcomm) | 0,6B | 512 / 4096 (evaluado) | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| Qwen3-Embedding-0.6B (original) | 0,6B | no disponible en la informacion | Apache 2.0 | Hugging Face (Qwen/Qwen3-Embedding-0.6B) |
| Alternativas de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo original de Qwen, del que la version de Qualcomm es una exportacion optimizada. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una exportacion del modelo original de Qwen, hereda los sesgos de su dataset de entrenamiento, que no se detalla.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se traslada a la calidad de la recuperacion y a posibles falsos positivos en similitud semantica.
- Limitaciones de contexto: las configuraciones evaluadas son de 512 y 4096 tokens; no se documenta el maximo real del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime GenieX y de Qualcomm AI Hub para despliegue en produccion.
- Caveat importante: la etiqueta de pipeline del repositorio es `text-generation`, pero el uso real es la generacion de embeddings; no debe emplearse como modelo generativo.
- El rendimiento en chips Dragonwing IQ-8275 con contexto de 4096 cae hasta 2,6 tokens por segundo, lo que puede ser insuficiente para aplicaciones interactivas.
- No se dispone de informacion sobre cuantizaciones distintas de q8_0 ni sobre soporte en GPUs no Qualcomm dentro de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3-Embedding-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Pesos GGUF q8_0: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/resolve/main/Qwen3-Embedding-0.6B-Q8_0.gguf
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_embedding_0_6b
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen3_embedding_0_6b
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Articulo arXiv: https://arxiv.org/abs/2506.05176
