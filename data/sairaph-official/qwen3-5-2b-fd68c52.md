# sairaph-official/Qwen3.5-2B-fd68c52

## Resumen

Qwen3.5-2B-fd68c52 es una copia sin modificar de la conversión a LiteRT-LM de Qwen3.5-2B publicada por la comunidad litert-community (commit `fd68c52`), alojada por el usuario sairaph-official para la aplicacion LLM Server. Los archivos de pesos son identicos byte a byte al original; solo se ha anadido esta nota en el README y la licencia Apache 2.0 del modelo base. El modelo original lo desarrolla Qwen (Alibaba) y esta disenado para inferencia en dispositivo (on-device) en moviles, PCs y placas como Raspberry Pi.

Se trata de un modelo de 2 GB de parametros (2B) con arquitectura hibrida basada en gated DeltaNet, segun las etiquetas de la model card, y con variante de vision-lenguaje (VLM) separada para preguntas sobre imagenes. El formato `.litertlm` es propietario del runtime LiteRT-LM de Google (antiguo TensorFlow Lite) y permite ejecutar el modelo en GPU de Android, iPhone, Mac y PC, o en CPU.

Su relevancia actual radica en que ofrece un LLM de 2B parametros listo para produccion en dispositivos con recursos limitados, con cuantizacion int8 y fp16, y con versiones especificas para cada backend (Mac GPU, GPU generica y CPU). Existe un riesgo de compatibilidad: los archivos `v0200` requieren LiteRT-LM 0.20 o superior, y las versiones antiguas devuelven texto corrupto sin error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (gated DeltaNet), segun etiquetas; VLM en la build de vision |
| Parametros totales | 2B (no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se mencionan contextos de 2.048 y 4.096 tokens en pruebas) |
| Tipos de cuantizacion | int8, int8+fp16 (composite y mac_gpu) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del repositorio | 11.3 GB |
| Libreria | litert-lm |
| Modelo base | Qwen/Qwen3.5-2B |
| Variantes | texto (CPU/GPU/Mac) y VL (imagen-texto) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas `hybrid` y `gated-deltanet`, que apuntan a un diseno hibrido entre atencion y capas recurrentes tipo DeltaNet con compuertas. El modelo base es Qwen/Qwen3.5-2B, del que no se especifican en esta ficha los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que se indica como no disponible.

La innovacion tecnica destacable es la conversion a LiteRT-LM mediante `litert-torch` (antiguo ai-edge-torch): segun la model card, una conversion sin modificar de un modelo PyTorch con `litert_torch.convert` coincide con el original con un error de 4e-7 en un Galaxy S26. Existen archivos optimizados: el archivo Mac (`mac_gpu_v0200`) reduce el numero de pasos por token y, en un Apple M5 Max, genero respuestas 1.18 veces mas rapido que el archivo composite con LiteRT-LM 0.21.0 y contexto de 4.096 tokens.

## Capacidades

- Generacion de texto en dispositivo (pipeline text-generation).
- Razonamiento y respuesta a preguntas de texto.
- Capacidades de vision-lenguaje (image-text-to-text) unicamente en la variante `Qwen3.5-2B-VL_int8.litertlm`, con LiteRT-LM 0.16.0 o superior.
- Modo pensamiento (thinking) mencionado en pruebas: en Galaxy S26 y Pixel 9 Pro se ejecuto con thinking desactivado y respondio correctamente.
- Ejecucion en GPU y CPU segun el archivo elegido y la version del runtime.
- Multilingue: no se detallan idiomas soportados; no disponible.

## Casos de uso

- Asistente de texto en aplicaciones moviles: el modelo corre en la GPU de Android (Galaxy S26, Pixel 8a, Pixel 11 Pro) o iPhone con LiteRT-LM 0.20.0 o superior, con decodificacion de ~17-19 tok/s y TTFT de ~0,5-1,2 s, adecuado para respuestas cortas locales sin conexion.
- Preguntas sobre imagenes en dispositivo: la build VL (`Qwen3.5-2B-VL_int8.litertlm`, 3,15 GB) procesa imagen y texto para tareas de descripcion o QA visual en moviles y PCs con LiteRT-LM 0.16.0 o superior.
- Inferencia en placas y dispositivos de bajo consumo: en Raspberry Pi 5 con CPU y 4 hilos alcanza ~4,2 tok/s de decodificacion, suficiente para prototipos y automatizacion local de bajo trafico.
- Integracion en el runtime LLM Server: el archivo `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` (2,04 GB) es el recomendado para la app que aloja esta copia, lo que permite desplegar un chatbot local sin dependencias cloud.
- Procesamiento de texto en CPU para entornos sin GPU: el archivo `Qwen3.5-2B_int8.litertlm` (2,12 GB) funciona en CPU y es compatible con LiteRT-LM 0.15 a 0.19, util en estaciones de trabajo sin acelerador.
- Automatizacion y agentes locales de alcance limitado: aunque la model card no documenta tool calling ni planificacion multi-paso, el modelo puede usarse como generador en pipelines embebidos con prompts cortos; las capacidades de funcion calling no se confirman y se marcan como no disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en dispositivo sobre un archivo VL anterior (sha256 `f8821e40…`):

| Dispositivo | Runtime y backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---:|---:|---:|
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | 17,5 | 450 | 520 ms |
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | 19,0 | 181 | 1,20 s |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1, CPU | 4,2 | 56 | 5,04 s |

El archivo Mac `mac_gpu_v0200` fue 1,18 veces mas rapido que el composite en Apple M5 Max con LiteRT-LM 0.21.0 y contexto de 4.096 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: los archivos pesan entre 1,93 GB (Mac GPU) y 3,15 GB (VL). El archivo composite v0200 requirio alrededor de 3 GB en el pico del proceso en un Mac M4 Max, frente a los ~6 GB del archivo del 15 de diciembre.
- GPU recomendadas: GeForce RTX 5080 Laptop GPU, Apple M4 Max y M5 Max, Snapdragon SM8850 (Galaxy S26), Pixel 11 Pro, Pixel 8a, iPhone 18 Pro (segun pruebas de la model card).
- Dispositivos consumer: cabe en moviles de 8 GB (Pixel 8a) y en placas como Raspberry Pi 5 en CPU.
- Opciones de despliegue: exclusivamente LiteRT-LM (runtime de Google). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Versiones del runtime: LiteRT-LM 0.15 o superior para texto; 0.16 para vision; 0.20.0 o posterior para los archivos `v0200`. Con 0.19.2 el archivo composite devuelve texto corrupto sin error.
- Latencia y throughput: segun la tabla de benchmarks; TTFT de 520 ms en GPU movil y 5,04 s en Raspberry Pi 5.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa se marca como no disponible. Como referencia estructural, el modelo base es Qwen/Qwen3.5-2B (2B parametros, Apache 2.0), del que esta ficha es una conversion cuantizada a LiteRT-LM.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-fd68c52 (LiteRT-LM) | 2B | No disponible | Apache 2.0 | HF, on-device (Android, iOS, Mac, PC) |
| Qwen/Qwen3.5-2B (original) | 2B | No disponible | Apache 2.0 | HF (formato original PyTorch) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una copia sin modificar de litert-community/Qwen3.5-2B en commit `fd68c52`; todo el credito y la licencia son de los autores originales.
- Riesgo de corrupcion de salida: el archivo `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` produce texto corrupto sin aviso con LiteRT-LM 0.19.2.
- El archivo VL y el de texto son incompatibles entre si: los cuatro archivos de texto solo aceptan texto.
- En Android, el archivo `Qwen3.5-2B_int8.litertlm` debe ejecutarse en CPU.
- El archivo Mac solo se ha medido en Apple M5 Max y en dos preguntas cortas en Galaxy S26 y Pixel 9 Pro; el rendimiento en otros dispositivos no esta medido.
- Dos archivos (Mac y composite) parecen funcionar con LiteRT-LM 0.15-0.19 pero pueden fallar; la model card recomienda usar 0.20.0 o superior.
- Sesgos y tendencia a alucinar: no hay informacion especifica del autor; aplican las limitaciones del modelo base de 2B.
- Idiomas soportados no documentados; no se garantiza castellano ni otros idiomas.
- Conexion a red: el formato `.litertlm` no esta soportado por el ecosistema estandar de servidores de inferencia (vLLM, TGI, Ollama), lo que limita el despliegue en produccion a LiteRT-LM.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se anaden restricciones adicionales en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sairaph-official/Qwen3.5-2B-fd68c52
- Repositorio original: https://huggingface.co/litert-community/Qwen3.5-2B/tree/fd68c5270d9757025b047568ccd08acfbb9b9b29
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivo Mac GPU: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm
- Archivo GPU composite: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medicion de fidelidad de conversion: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Registro de rendimiento edge-compat (Qwen3.5-2B-VL int8): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
