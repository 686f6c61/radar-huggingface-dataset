# pcteja/TinyASR-v4

## Resumen

TinyASR-v4 es un adaptador de inferencia en CPU para el modelo de reconocimiento automático del habla (ASR) TinyASR, publicado originalmente por TelegramMessenger. Lo desarrolla el usuario pcteja y no constituye un nuevo fine-tune ni una cuantizacion propia: reutiliza los pesos INT4 sin modificar del checkpoint upstream (revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`) y el runtime WASM monocore de dkaraush/tinyasr. El modelo resuelve reconocimiento de voz offline para ingles, ruso y ucraniano sobre CPU, con un foco claro en entornos sin GPU y en integracion embebida (Node.js, WASM, navegador).

La relevancia de esta version reside en las optimizaciones de carga y gestion de memoria: streaming directo de gzip a asignaciones WASM de tamano exacto, validacion del conteo de bytes descomprimidos, reutilizacion de un unico buffer PCM por grabacion y fallback relaxed-SIMD. Segun las mediciones del autor en un AMD EPYC 9V74 con Node.js 24, el RSS pico baja de 237,2 MiB a 165,3 MiB (-30,3%) y la carga en frio pasa de 2,31 s a 1,26 s (-45,7%).

Arquitectura Zipformer con cuantizacion INT4, orientada a decodificacion por haces (beam 2 para el perfil Balanced y beam 4 para Quality). La evaluacion publicada en esta release cubre exclusivamente ingles, pese a que el paquete declara soporte para ingles, ruso y ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (checkpoint upstream); runtime WASM con fallback relaxed-SIMD |
| Idiomas soportados | en, ru, uk (evaluacion publicada solo en ingles) |
| Licencia | Apache-2.0 (Silero VAD: MIT) |
| Formato de pesos | Pesos INT4 empaquetados en bundle (`tinyasr-int4-en-ru-uk-bundle.zip`); runtime WASM; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es TinyASR de TelegramMessenger, un ASR basado en Zipformer, una familia de arquitecturas transformer eficientes para reconocimiento del habla que reduce coste computacional y memoria frente a conformers o transformers estandar. El checkpoint upstream esta cuantizado a INT4 y se ejecuta mediante un runtime WASM monocore con soporte de relaxed-SIMD y fallback. Esta release v4 no modifica los pesos ni reentrena: solo cambia la carga, la gestion de memoria y la politica de decodificacion.

El entrenamiento del modelo fuente se realizo principalmente sobre YODAS v3 (CC BY 3.0). No se proporcionan en la informacion disponible datos sobre numero total de tokens, composicion detallada del dataset, uso de RLHF/DPO ni hiperparametros de entrenamiento. La decodificacion expuesta por el adaptador permite configurar anchura de haz (2, 3 o 4) mediante el parametro pasado al CLI, y el autor reporta que los haces 2, 3 y 4 produjeron el mismo total de errores (35 ediciones) sobre el conjunto de evaluacion de 36 grabaciones.

## Capacidades

- Reconocimiento automatico del habla offline en CPU sobre audio PCM mono a 16 kHz (flujo F32LE via FFmpeg).
- Soporte multilingue declarado para ingles, ruso y ucraniano; evaluacion publicada solo en ingles.
- Decodificacion configurable por haces (beam 2 "Balanced" y beam 4 "Quality").
- Ejecucion en runtime WASM monocore, apto para entornos sin GPU: Node.js 24, navegador y workers.
- Comparador integrado con Moonshine q8 (ONNX CPU) como baseline y posibilidad de fallback especifico en la integracion EchoMentor (reintento unico cuando la salida es vacia o los numeros concatenados son ambiguos).
- No es un modelo TTS ni un generador de texto: es exclusivamente un componente ASR.
- No se documenta tool calling, function calling, modo agente ni capacidades de vision o audio mas alla de ASR.
- No se documenta temporizado de palabras como capacidad expuesta al usuario, aunque el autor verifica que fixtures cortos, largos y de silencio coinciden en timestamps de palabra.

## Casos de uso

- Reconocimiento de voz en aplicaciones de escritorio offline: transcripcion de notas de voz locales sin subir audio a la nube, usando el runner Node.js 24 incluido y FFmpeg para preparar el audio en PCM mono 16 kHz.
- Integracion en navegador mediante WebAssembly: el paquete distribuye `voice-worker.mjs` y una build WASM monocore, lo que permite transcripcion en cliente sin dependencia de servidor GPU.
- Aplicaciones educativas con evaluacion de pronunciacion o lecciones: el caso EchoMentor del autor usa TinyASR Balanced por defecto y Quality como opcion, con reintento local mediante Moonshine cuando la salida es vacia o ambigua en ejercicios de secuencias numericas.
- Sistemas embebidos o dispositivos con poca RAM: el RSS pico medido de 165,3 MiB en el proceso Node completo permite desplegar en entornos con memoria restringida donde modelos ASR mas grandes no caben.
- Preprocesado de audio en pipelines de datos: transcripcion masiva de grabaciones en lote donde se prioriza coste (CPU, sin GPU) frente a latencia, aprovechando la reutilizacion de buffer PCM y el streaming gzip.
- Transcripcion multilingue en comunidades o servicios de mensajeria: soporte declarado para ingles, ruso y ucraniano, especialmente util en productos con usuarios en Europa del Este, siempre con la advertencia de que la evaluacion publicada es solo en ingles.
- Prototipado rapido de interfaces de voz en local: el bundle incluye CLI offline, licencias y ficheros de reproducibilidad, lo que facilita validar el pipeline ASR antes de integrarlo en produccion.

## Benchmarks y rendimiento

El autor publica mediciones locales sobre 36 grabaciones limpias en ingles (dos subconjuntos de LibriSpeech, 684 palabras de referencia, 267,82 segundos de audio), con WER sobre palabras en minusculas y sin puntuacion:

| Perfil | Ediciones de palabra | WER | Computo WASM TinyASR en caliente |
|---|---:|---:|---:|
| Moonshine q8 (baseline, ONNX CPU nativo) | 68 | 9,94% | No comparable (backend distinto) |
| TinyASR beam 2 (Balanced) | 35 | 5,12% | 50,55 s |
| TinyASR beam 3 | 35 | 5,12% | 55,51 s |
| TinyASR beam 4 (Quality) | 35 | 5,12% | 53,16 s |

Mediciones de eficiencia de carga en CPU (AMD EPYC 9V74, Node.js 24, WASM monocore, mediana de tres procesos emparejados):

| Metrica de carga | v3 | v4 | Cambio |
|---|---:|---:|---:|
| RSS pico del proceso | 237,2 MiB | 165,3 MiB | -30,3% |
| Carga en frio del modelo local | 2,31 s | 1,26 s | -45,7% |

En el conjunto sintetico de 10 clips con tematica de leccion (explicacion tecnica, afirmaciones contradictorias, controles y secuencias habladas), TinyASR beam 2 hizo 31/65 ediciones, beam 4 hizo 29/65 y Moonshine hizo 24/65; una reproduccion de la politica de fallback eligiendo Moonshine en cuatro clips dio 17/65 ediciones. El autor aclara que se trata de una reproduccion de politica, no de latencia dual-modelo medida en vivo. No hay benchmarks sobre ruso ni ucraniano en la informacion disponible.

## Requisitos de hardware

- CPU: el runtime es WASM monocore; el autor reporta RSS pico de 165,3 MiB en el proceso Node completo, lo que sirve como referencia de memoria, no como RAM movil medida.
- No requiere GPU: la ejecucion es exclusivamente en CPU, con soporte de relaxed-SIMD y fallback.
- GPU recomendadas: no aplicable; el modelo no esta pensado para aceleracion GPU en esta distribucion.
- Cabe en cualquier CPU moderna de escritorio, portatil o servidor con unos ~200 MiB de memoria disponible por proceso; no se aportan mediciones en dispositivos moviles ni en navegador real.
- Opciones de despliegue: runner Node.js 24 (`transcribe.mjs`) con FFmpeg para preprocesado de audio; browser worker (`voice-worker.mjs`) para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 267,82 segundos de audio procesados en 50,55 s de computo WASM en caliente con beam 2 (~5,3x tiempo real) y carga en frio de 1,26 s. No se publica throughput en movil ni en navegador.
- Hardware de referencia para las mediciones: AMD EPYC 9V74, Node.js 24.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantizacion / formato | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| TinyASR-v4 (pcteja) | ASR Zipformer | en, ru, uk (eval. en) | INT4, bundle WASM | no disponible | 5,12% WER en 36 clips LibriSpeech (en) | Apache-2.0 | Hugging Face, bundle local |
| TelegramMessenger/TinyASR (upstream) | ASR Zipformer | en, ru, uk | INT4, checkpoint original | no disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Moonshine q8 (baseline del autor) | ASR ONNX CPU | no disponible | q8 ONNX | no disponible | 9,94% WER en el mismo conjunto de 36 clips | no disponible en esta informacion | Runtime ONNX CPU nativo |
| dkaraush/tinyasr | Runtime WASM | no aplica (runtime) | WASM | no aplica | no disponible | Apache-2.0 | GitHub |

La comparacion con Moonshine no es de igualdad de backend: el autor indica explicitamente que no reclama velocidad cruzada entre modelos. TinyASR-v4 redujo el numero de ediciones un 48,5% frente a Moonshine en esta muestra pequena.

## Limitaciones y advertencias

- La evaluacion publicada cubre solo ingles; no hay resultados de WER para ruso ni ucraniano pese a que el paquete los declara.
- Las mediciones de rendimiento se basan en 36 grabaciones limpias (684 palabras, 267,82 s); el autor indica que no reclama una evaluacion amplia de precision ni benchmarks moviles.
- Es un adaptador de inferencia, no un modelo nuevo: los pesos, la licencia y la calidad reconocida dependen del checkpoint upstream TelegramMessenger/TinyASR en la revision fijada.
- Riesgo de alucinacion y errores de reconocimiento: en el conjunto sintetico de 10 clips se midieron 31/65 ediciones con beam 2; el propio autor advierte que el reconocimiento no es perfecto y requiere revision humana.
- El fallback a Moonshine solo esta integrado en el caso EchoMentor y en una unica reintento para salidas vacias o numeros ambiguos; no es una capacidad generica del modelo.
- Restricciones de licencia: Apache-2.0 para modelo y runtime, MIT para Silero VAD, CC BY 3.0 para YODAS v3 del entrenamiento upstream. Se recomienda revisar los avisos incluidos y el manifiesto de pesos (`tinyasr-weights-manifest.json`) con hashes SHA-256 antes de uso comercial.
- Dependencias operativas: Node.js 24 y FFmpeg para el CLI offline; pipeline estricto de audio PCM mono a 16 kHz.
- Licencia y atribucion: el autor retiene el credito de los autores originales del checkpoint y del runtime; cualquier redistribucion debe mantener las notas y manifiestos.
- El repositorio aparece con 0 descargas y 0 likes, y con 0,0 GB de tamano declarado, lo que sugiere que los artefactos principales se distribuyen fuera del repo Hugging Face (bundle ZIP descargable).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pcteja/TinyASR-v4
- Modelo base upstream: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime WASM upstream: https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84
- Dataset de entrenamiento upstream: https://huggingface.co/datasets/espnet/yodas3
- Bundle INT4 (enlace referenciado en la model card): `tinyasr-int4-en-ru-uk-bundle.zip`
- Benchmark completo (referenciado en la model card): `tinyasr-v4-benchmark.json`
- Manifiesto de pesos y revisiones (referenciado en la model card): `tinyasr-weights-manifest.json`
- Runtime JS (referenciado en la model card): `tinyasr-runtime.mjs`
- Worker de navegador (referenciado en la model card): `voice-worker.mjs`
