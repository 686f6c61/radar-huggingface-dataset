# TypeWhisper/Qwen3-ASR-0.6B-sherpa-onnx-int8

## Resumen

TypeWhisper/Qwen3-ASR-0.6B-sherpa-onnx-int8 es una conversion a ONNX con cuantizacion INT8 del modelo de reconocimiento automatico del habla Qwen3-ASR 0.6B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El objetivo es ejecutar reconocimiento de voz en CPU sin dependencias de Python en tiempo de ejecucion, mediante la libreria sherpa-onnx (formato `from_qwen3_asr`). El paquete se distribuye en tres ficheros ONNX: un frontend convolucional (`conv_frontend.onnx`), un encoder y un decoder, ambos en INT8, junto con el tokenizer.

La aportacion especifica de esta variante frente a los ficheros INT8 previos del proyecto sherpa-onnx (`sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25`) es doble: cada MatMul del encoder y del decoder usa su propia escala de cuantizacion por paso temporal o por token, en lugar de una escala unica por bloque de audio o texto; y los pesos del encoder se almacenan en formato sin signo para evitar desbordamientos de ONNX Runtime en procesadores x64 sin VNNI. El resultado es una reduccion del WER de 13,2 % a 9,4 % en un conjunto de 80 clips en aleman, ingles, neerlandes y ruso, a cambio de entre un 3 % y un 13 % mas de tiempo de reconocimiento y hasta 0,6 GB mas de memoria.

Es relevante porque ofrece un modelo ASR multilingue (28 idiomas) de 0,6B parametros ejecutable en CPU con un footprint de aproximadamente 1 GB, lo que facilita despliegues en escritorio, dispositivos sin GPU y entornos con requisitos estrictos de latencia y portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR 0.6B, exportado a ONNX (frontend convolucional + encoder + decoder) con cuantizacion INT8 |
| Parametros totales | 0,6B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (encoder y decoder); el frontend convolucional se distribuye sin cuantizar en INT8 |
| Idiomas soportados | 28: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`): `conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx`, mas tokenizer (`vocab.json`, `merges.txt`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-ASR 0.6B, un sistema de reconocimiento automatico del habla de 0,6B parametros de Alibaba Cloud. La exportacion a ONNX mantiene la estructura en tres componentes: un frontend convolucional que transforma la onda de audio en representaciones, un encoder que procesa dichas representaciones y un decoder que genera la secuencia de tokens de texto, con un tokenizer BPE (`vocab.json`, `merges.txt`, `tokenizer_config.json`). No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens de audio o texto utilizados, ni sobre si se aplico RLHF, DPO o tecnicas afines.

La innovacion de esta variante es la cuantizacion INT8 a nivel de fila dependiente de la dimension temporal: cada MatMul del encoder y del decoder dispone de su propia escala por paso temporal o token, en lugar de una escala unica por bloque, lo que reduce el error de cuantizacion en secuencias con picos de magnitud. Ademas, los pesos del encoder se almacenan como enteros de 8 bits sin signo para evitar desbordamientos de ONNX Runtime con enteros con signo en CPU x64 sin VNNI. Los valores de los pesos (8 bits) no cambian respecto a la version previa; solo cambia el redondeo en tiempo de ejecucion. `conv_frontend.onnx` y el tokenizer son identicos a los originales.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio mono a 16 kHz en formato float32.
- Soporte de 28 idiomas, incluyendo chino (zh), ingles (en), cantonés (yue), arabe (ar), aleman (de), frances (fr), espanol (es), portugues (pt), indonesio (id), italiano (it), coreano (ko), ruso (ru), tailandes (th), vietnamita (vi), japones (ja), turco (tr), hindi (hi), malayo (ms), neerlandes (nl), sueco (sv), danes (da), finlandes (fi), polaco (pl), checo (cs), filipino (fil), persa (fa), griego (el), rumano (ro), hungaro (hu) y macedonio (mk).
- Deteccion automatica del idioma si no se especifica el parametro `language`; tambien permite forzar un idioma concreto (por ejemplo, `"German"`).
- Ejecucion en CPU sin necesidad de Python en tiempo de ejecucion, gracias al formato sherpa-onnx.
- Decodificacion offline por streaming: la API `OfflineRecognizer` crea un stream, acepta la onda completa y devuelve el texto.
- Multi-hilo configurable (`num_threads`).
- No se documentan capacidades de tool calling, agentes, vision, audio de salida o modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en escritorio: el modelo corre en CPU con `num_threads=4` y un footprint de aproximadamente 1 GB, lo que permite transcribir grabaciones en equipos sin GPU dedicada usando sherpa-onnx.
- Subtitulado y procesado de audio por lotes en servidores: al no requerir Python en tiempo de ejecucion, se puede integrar en servicios nativos y contenedores ligeros para transcribir ficheros de audio en 28 idiomas.
- Aplicaciones de accesibilidad y dictado local: el despliegue en CPU con ONNX hace viable un dictado sin conexion en portatiles con procesadores x64, incluyendo equipos solo con AVX2.
- Reconocimiento multilingue con deteccion automatica de idioma: al no fijar `language`, el modelo detecta el idioma del clip, util para centros de atencion multilingues o archivos con audios en varios idiomas.
- Integracion en pipelines de transcripcion de contenido audiovisual: la salida de texto por stream y el truncado en `endoftext` permiten limpiar la salida y encadenar la transcripcion con etapas posteriores de resumen o indexacion.
- Evaluacion comparativa de cuantizaciones ASR: esta variante sirve como referencia para medir la degradacion de WER en CPU (Ryzen 7 7800X3D y 3700X) frente a los ficheros INT8 previos.
- Prototipado de ASR en entornos sin GPU: el modelo se puede ejecutar en cascos de desarrollo o incluso en Raspberry Pi / mini-PC con 4 hilos y ~1 GB de RAM, si bien no hay datos publicados para esos dispositivos concretos.

## Benchmarks y rendimiento

El autor publica una tabla de Word Error Rate (WER) medida sobre 80 clips en aleman, ingles, neerlandes y ruso, con sherpa-onnx 2.0.1, 4 hilos de CPU y Windows x64:

| Procesador | Ficheros INT8 previos | Esta version |
|---|---:|---:|
| AMD Ryzen 7 7800X3D (con VNNI) | 13,2 % | 9,4 % |
| AMD Ryzen 7 3700X (solo AVX2) | 12,5 % | 9,7 % |

Coste asociado a la mejora: el reconocimiento tarda entre un 3 % y un 13 % mas que con los ficheros previos, y el proceso requiere hasta 0,6 GB adicionales de memoria.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo de ASR y no de un LLM generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el uso principal (CPU). En GPU, no se proporcionan datos especificos de VRAM; el tamano total del repo es de 1,0 GB.
- GPU recomendadas: no disponibles. El diseno esta orientado a CPU x64 (AVX2 o VNNI).
- Uso en consumer GPU: no se documenta; el modelo se distribuye en formato ONNX para sherpa-onnx, no en safetensors para frameworks como vLLM o TGI.
- Opciones de despliegue: sherpa-onnx (version 1.13.4 o superior) con `OfflineRecognizer.from_qwen3_asr`, o cualquier runtime de ONNX Runtime compatible.
- Throughput y latencia: se indica solo que el reconocimiento tarda entre un 3 % y un 13 % mas que la version INT8 previa en los procesadores medidos; no se publican valores absolutos de latencia ni de throughput.
- Memoria: el proceso demanda hasta 0,6 GB adicionales respecto a los ficheros INT8 previos; junto con los 1,0 GB del repo, se recomienda al menos 1,5-2 GB de RAM para el proceso completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| TypeWhisper/Qwen3-ASR-0.6B-sherpa-onnx-int8 | 0,6B | No disponible | 28 | Apache 2.0 | ONNX INT8 (sherpa-onnx) | Escalas por paso temporal y pesos sin signo; WER 9,4-9,7 % en clip de prueba |
| sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25 | 0,6B | No disponible | 28 | Apache 2.0 | ONNX INT8 | Version previa; WER 12,5-13,2 % en el mismo conjunto |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | 28 | Apache 2.0 | Safetensors (formato nativo Qwen) | Modelo base sin cuantizar; requiere Python/framework |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de comparativas con Whisper, NeMo u otras familias en la informacion proporcionada |

## Limitaciones y advertencias

- En raras ocasiones la salida contiene la etiqueta `endoftext` seguida de palabras no pronunciadas; el autor recomienda truncar el texto en esa etiqueta (`text.split("<|endoftext|>")[0]`).
- El modelo solo se ha evaluado con 80 clips en cuatro idiomas (aleman, ingles, neerlandes y ruso); el WER en los otros 24 idiomas declarados no esta documentado.
- Los numeros de rendimiento se han medido en Windows x64 con sherpa-onnx 2.0.1 y 4 hilos; no hay datos para Linux, macOS, ARM ni GPUs.
- Requiere sherpa-onnx 1.13.4 o superior; versiones anteriores no son compatibles con `from_qwen3_asr` ni con las escalas por token/paso temporal.
- La cuantizacion INT8 introduce una perdida de precision respecto al modelo base sin cuantizar; no se publica la diferencia de WER frente a Qwen/Qwen3-ASR-0.6B en safetensors.
- El proceso consume hasta 0,6 GB mas de memoria que la version INT8 previa, lo que puede ser relevante en dispositivos embebidos.
- Al tratarse de un modelo de ASR, no debe usarse para generacion de texto, razonamiento o tool calling.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del proyecto sherpa-onnx y del modelo base Qwen3-ASR para usos comerciales concretos.
- No hay datos de bias o sesgos demograficos del modelo publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TypeWhisper/Qwen3-ASR-0.6B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Release de modelos ASR de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
- Repositorio de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
