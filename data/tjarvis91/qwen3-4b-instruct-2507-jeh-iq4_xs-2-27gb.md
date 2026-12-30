# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB

## Resumen

Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB es una cuantizacion GGUF en formato IQ4_XS del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario tjarvis91 (JE Horizon LLC). El objetivo es ejecutar un modelo de 4.022.468.096 parametros en GPUs de 8 GB de VRAM con una ventana de contexto de 16.384 tokens, reduciendo el fichero de pesos de 8,05 GB en FP16 a 2,27 GB (3,55 veces mas pequeno) a cambio de un incremento de perplejidad del 1,29 % (de 11,2169 a 11,3620 sobre WikiText-2 raw).

La relevancia practica radica en que permite desplegar un modelo instructivo de 4B en hardware de consumo mediante llama.cpp, con un pico medido de 4.604 MiB de VRAM a 16K de contexto usando atencion flash y claves/valores en F16. El autor reporta una velocidad mediana de generacion de 88,7 tokens/s en una RTX 5050 y 52,5 tokens/s en un prefill de 15.872 tokens.

La ficha describe la cuantizacion y su metodo (calibracion con importance matrix), no el modelo base completo: las capacidades, el entrenamiento y los idiomas heredados corresponden a Qwen3-4B-Instruct-2507, del que esta publicacion solo aporta la conversion a GGUF y la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Qwen3-4B-Instruct-2507; el repositorio no detalla capas ni cabezas) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de ejecucion documentada por el autor) |
| Tipos de cuantizacion | GGUF IQ4_XS con importance matrix (imatrix); fichero unico de 2,27 GB decimales |
| Idiomas soportados | en (segun metadatos del Hub y de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico, 2.270.750.208 bytes) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: convierte los pesos de Qwen/Qwen3-4B-Instruct-2507 a GGUF en FP16 y los cuantiza a IQ4_XS con `llama-quantize`, usando una calibracion guardada con `llama-imatrix` de 24 ventanas de 512 tokens cada una. La arquitectura subyacente es la del modelo base de Qwen3 (transformer decoder-only de 4B), aunque el repositorio no desglosa numero de capas, dimension de atencion ni datos de preentrenamiento.

No hay informacion en la model card sobre tokens de entrenamiento, composicion del dataset ni sobre fases de RLHF o DPO del modelo base. La evaluacion del cuantizador se limita a perplejidad sobre ocho ventanas de 512 tokens de un extracto fijo de WikiText-2 raw (11,2169 en FP16 frente a 11,3620 en IQ4_XS, +1,29 %) y a diez prompts breves de matematicas, codigo y hechos, de los cuales 10/10 devolvieron la respuesta esperada sin bucles.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational` y modo `-cnv` en el comando de ejemplo).
- Razonamiento y matematicas basicas, segun los diez prompts de prueba reportados por el autor.
- Generacion de codigo, incluida en la bateria de smoke prompts del autor.
- Respuestas factuales de caracter general en el mismo conjunto de pruebas.
- Conversacion multiturno dentro de la ventana de 16.384 tokens configurada.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y servidores compatibles con llama.cpp.
- El comando de ejemplo desactiva el modo de razonamiento (`--reasoning off`); el autor no describe el rendimiento con las etiquetas think activadas.
- No se documentan tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues distintas del ingles.

## Casos de uso

- Asistente local en equipos con GPU de 8 GB: el modelo cabe completo con todas las capas descargadas a la GPU (`-ngl 999`) y 16K de contexto, con un pico de 4.604 MiB de 8.151 MiB, por lo que deja unos 3,5 GB libres para el sistema operativo y otras aplicaciones.
- Prototipado rapido de aplicaciones conversacionales: la generacion mediana de 88,7 tokens/s permite ciclos de prueba cortos sobre prompts de menos de 16K tokens sin depender de APIs externas.
- Procesamiento de documentos que quepan en 16K tokens: el autor reporto un prefill de 15.872 tokens y generacion a 52,5 tokens/s, suficiente para resumen o extraccion de informacion sobre un documento de unas 10.000-12.000 palabras en ingles.
- Integracion en pipelines de desarrollo mediante `llama.cpp` o servidores compatibles con la API de OpenAI, para generar codigo auxiliar o responder consultas tecnicas en local.
- Evaluacion de compromisos de cuantizacion: sirve como referencia para medir el coste real (perplejidad y velocidad) de pasar de FP16 a IQ4_XS antes de decidir la cuantizacion de produccion.
- Despliegue en portatiles o estaciones de trabajo sin conexion, con verificacion de integridad del fichero mediante el SHA-256 y la revision fijada que documenta el autor.
- Educacion y demos: permite mostrar un modelo instructivo de 4B en una sola GPU de consumo con ajustes de llama.cpp reproducibles.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad (FP16 original) | 11,2169 | Ocho ventanas de 512 tokens de WikiText-2 raw |
| Perplejidad (IQ4_XS, este modelo) | 11,3620 (+1,29 %) | Mismo extracto y mismas ventanas |
| Pruebas de smoke prompts | 10/10 correctas | Diez prompts cortos de matematicas, codigo y hechos |
| Velocidad mediana de generacion | 88,7 tokens/s | RTX 5050, diez prompts cortos |
| Prefill + generacion | 15.872 tokens de prefill y 16 de generacion a 52,5 tokens/s | RTX 5050 con atencion flash y KV en F16 |
| VRAM pico | 4.604 MiB de 8.151 MiB | 16.384 tokens de contexto, llama.cpp build 12974 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,27 GB de pesos mas la cache KV. Con 16K de contexto, atencion flash y claves/valores en F16, el autor midio un pico de 4.604 MiB y una cache KV de 2.304 MiB en una RTX 5050.
- GPU medida: RTX 5050 de 8 GB, con todas las capas offload (`-ngl 999`).
- Cabe en GPU de consumo de 8 GB o superiores (RTX 3060 Ti 8 GB, RTX 4060/4070, RTX 5050); en GPUs de menos de 8 GB habria que reducir contexto o descargar capas a CPU, algo no medido por el autor.
- Opciones de despliegue: llama.cpp (runtime usado en las mediciones, build 12974 / 72a780e6a), y por tanto cualquier envoltorio compatible con GGUF; el repo esta marcado como `endpoints_compatible`. No se indica compatibilidad con vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 88,7 tokens/s medianos en generacion corta y 52,5 tokens/s con un prompt de 15.872 tokens en la RTX 5050. No hay mediciones en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-JEH-IQ4_XS (este) | 4,02B | 16.384 (config. de ejecucion) | GGUF IQ4_XS, 2,27 GB | Apache 2.0 | +1,29 % de perplejidad frente a FP16 |
| Qwen3-4B-Instruct-2507-JEH-IQ3_M | 4,02B | no disponible en la informacion | GGUF IQ3_M, 2,00 GB | Apache 2.0 | Cuantizacion mas agresiva (4,02x) del mismo autor |
| Qwen3-4B-Instruct-2507-quanted (LAMQ) | 4,02B | no disponible en la informacion | LAMQ, 1,118 GiB (2,39 bpw) | Apache 2.0 | Cuantizacion Hadamard + row-trellis del mismo autor; sin datos de perplejidad en la informacion |
| Qwen4-35B-A3B-Uncensored-JEH-SCOPE | no disponible | no disponible | GGUF hibrido IQ2_XXS + SCOPE Q2_0 PLE, 17,38 GB | no disponible | Modelo MoE mucho mayor del mismo autor; orientado a multipla GPU |

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce una perdida medible de calidad (+1,29 % de perplejidad en el extracto evaluado); no hay evaluacion en tareas complejas que garantice que la degradacion sea despreciable en todos los dominios.
- Las pruebas de correccion del autor son diez prompts cortos; sus propias notas advierten que no establecen precision en otras tareas.
- La model card declara unicamente ingles como idioma; no hay validacion de uso en castellano.
- Riesgo de alucinacion: no hay datos especificos de este cuantizado, pero al ser un modelo de 4B en 4,25 bits efectivos cabe esperar el comportamiento habitual de modelos pequenos cuantizados en tareas factuales.
- La ventana de 16.384 tokens es la configuracion de ejecucion documentada, no una capacidad maxima verificada del modelo base.
- El comando de ejemplo desactiva el modo de razonamiento (`--reasoning off`); con las etiquetas think activadas el rendimiento no esta medido.
- Licencia Apache 2.0 heredada del modelo base; se incluye el fichero `LICENSE` en el repositorio.
- El repositorio tiene 678 descargas y 0 likes, y fue creado en diciembre de 2026; se recomienda fijar la revision `b0438e04ae56` y verificar el SHA-256 del fichero antes de usar en produccion.
- Las cifras de rendimiento y VRAM proceden de una unica configuracion (RTX 5050, llama.cpp build 12974, atencion flash, KV en F16) con los mismos prompts y entradas de calibracion; no son reproducibles fuera de ese entorno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
- Revision fijada: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB/tree/b0438e04ae56864919f1a998333cd374ef813405
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion IQ3_M alternativa del autor: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Cuantizacion LAMQ alternativa del autor: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted
- Informe de investigacion JE Horizon: https://jehorizon.com/research/
- Repositorio de investigacion: https://github.com/jarvist0254/research
- Discord comunitario: https://discord.gg/PtuHZDv5ju
- Pool Forge (herramienta del autor, patent pending): https://jehorizon.com/poolforge/
- Pool Forge en Microsoft Store: https://apps.microsoft.com/detail/9PD4M5KH2TQC
- Pool Forge en Hugging Face Spaces: https://huggingface.co/spaces/Qovaryx/poolforge
