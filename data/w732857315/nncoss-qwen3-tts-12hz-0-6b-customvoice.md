# w732857315/nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice

## Resumen

`nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice` es un paquete de inferencia en formato `.nncoss` que empaqueta el modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen (Alibaba) en una unica unidad autocontenida, con los modulos talker y predictor multi-codebook preconvertidos a INT8 (bloques Q8_0). Lo publica el usuario w732857315 como artefacto para el motor nncoss, un runtime escrito en Rust que ejecuta el modelo en CPU, GPU Vulkan y WASM sin depender de Python.

El modelo base es un TTS de 0,6B parametros que genera audio a 24 kHz mono en chino e ingles con voces predefinidas (custom voices), orientado a lectura de respuestas en interfaces conversacionales. El paquete reduce el tiempo de carga de aproximadamente 6 s a aproximadamente 2,7 s y produce una salida byte-identica a la del directorio original de Hugging Face.

Su relevancia practica es la portabilidad: al eliminar la necesidad de Python y empaquetar solo los tensores realmente usados en inferencia (excluyendo el codificador de voz, que solo se emplea en clonacion), permite desplegar TTS en entornos ligeros, navegador (WASM con `+simd128`) y equipos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural de Qwen3-TTS: talker de 28 capas + predictor multi-codebook de 5 capas + proyeccion de texto + vocoder (speech_tokenizer, parte decodificadora) |
| Parametros totales | 0,6B (segun el nombre del modelo base; no se detalla desglose por modulo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (bloques Q8_0) en talker y predictor multi-codebook; proyeccion de texto y vocoder en precision original |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete binario unico, 1.785.280.832 bytes); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de sintesis de voz de tipo tokenizador-acustico con arquitectura de talker autoregresivo y un predictor multi-codebook que genera tokens de audio a 12 Hz. El paquete `.nncoss` contiene la configuracion y el tokenizador, los tensores originales de la proyeccion de texto y del vocoder, y los pesos del talker (28 capas) y del predictor (5 capas) convertidos a INT8 con cuantizacion por bloques Q8_0. No se incluye el codificador de voz porque solo se usa para clonacion de voz, no para inferencia con voces predefinidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La innovacion tecnica del artefacto es el formato de empaquetado: el paquete se genera de forma determinista con `nncoss pack` a partir del directorio original y produce un fichero byte-identico en cada regeneracion. El runtime nncoss garantiza resultados identicos bit a bit entre CPU, Vulkan GPU y WASM (este ultimo monohilo).

## Capacidades

- Sintesis de voz (text-to-speech) en chino e ingles con voces predefinidas seleccionables por identificador (por ejemplo, `ryan` en ingles).
- Generacion de audio a 24 kHz mono en formato WAV.
- Reproduccion en streaming con `--play` (sintetiza y reproduce a la vez).
- Integracion en interfaces de chat para leer las respuestas en voz alta (`nncoss chat --speak`).
- Ejecucion sin Python en CPU, GPU Vulkan (`--gpu`) y WASM (`nncoss-runtime` con `+simd128`).
- Listado de hablantes y idiomas disponibles mediante `nncoss tts --list`.
- No implementa control de tono o estilo mediante instrucciones en lenguaje natural (`instruct`).
- No incluye clonacion de voz en este paquete (el codificador de voz no esta empaquetado).

## Casos de uso

- Lectura de respuestas de un asistente conversacional: el modelo se usa con `nncoss chat --speak` para convertir cada respuesta textual en audio mientras se genera, con una tasa en tiempo real de aproximadamente 1,3 en un i7-9750H.
- Aplicaciones de escritorio ligeras sin Python: al ser un binario Rust con un unico fichero de modelo, se puede distribuir un lector de texto o notificaciones por voz sin instalar entornos de ML.
- Aplicaciones web en el navegador: la variante WASM (`nncoss-runtime` con `+simd128`) permite sintetizar voz en cliente sin servidor, con la limitacion de ser monohilo.
- Sistemas embebidos o equipos sin GPU: la ejecucion en CPU con un pico de memoria de aproximadamente 1,6 GB durante la sintesis de 5 s de audio lo hace viable en portatiles y mini-PC.
- Accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual en aplicaciones en chino o ingles.
- Generacion de avisos y locuciones pregrabadas en pipelines de automatizacion: mediante `nncoss tts --speaker ... --language ... --out fichero.wav` se pueden producir ficheros WAV por lotes sin dependencias de Python.
- Prototipado de asistentes de voz en entornos de investigacion: el formato determinista y la equivalencia bit a bit con el modelo original facilitan la reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones del propio autor en un i7-9750H con 12 hilos:

| Metrica | Valor |
|---|---|
| Tiempo de carga del paquete | ~2,7 s (frente a ~6 s desde el directorio de Hugging Face) |
| Memoria pico al sintetizar 5 s de audio | ~1,6 GB |
| Velocidad del talker | ~14,5 frames/s (se requieren 12,5 frames/s para tiempo real) |
| Tasa en tiempo real (computo / duracion del audio) | ~1,3 |
| Equivalencia de salida | Byte-identica al modelo original (tokens, vocoder, WAV) |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,6 GB de memoria pico en CPU durante la sintesis de 5 s de audio; el fichero del modelo ocupa 1,8 GB en disco.
- GPU: funciona en CPU, en GPU Vulkan (`--gpu`) y en WASM; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- GPU de consumo: no se detallan requisitos especificos; al soportar Vulkan, deberia funcionar en GPU de consumo compatibles con Vulkan, aunque no hay datos medidos.
- Opciones de despliegue: motor nncoss (CLI `nncoss tts` y `nncoss run`), compilado con `cargo build --release -p nncoss-cli`; runtime WASM `nncoss-runtime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga ~2,7 s; tasa en tiempo real ~1,3 en i7-9750H de 12 hilos; el talker genera ~14,5 frames/s frente a los 12,5 frames/s necesarios para tiempo real.
- Requisito de version: necesita una version de nncoss con soporte de `.nncoss`, es decir, desde el 2026-12-05.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base del que deriva este paquete:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice (este) | 0,6B | No disponible | zh, en | Apache 2.0 | `.nncoss` (INT8) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | No disponible | zh, en | Apache 2.0 | safetensors | Hugging Face (modelo oficial de Qwen) |

Otros modelos TTS comparables (por ejemplo, de la familia Qwen3-TTS de mayor tamano u otros TTS open source) no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta voces predefinidas; no implementa control de tono o estilo mediante instrucciones en lenguaje natural (`instruct`).
- No incluye clonacion de voz: el codificador de voz no esta en el paquete.
- Solo chino e ingles; no hay soporte documentado de otros idiomas.
- La variante WASM es monohilo, con el impacto en latencia que ello implica.
- Requiere una version de nncoss del 2026-12-05 o posterior; no es utilizable con otros runtimes sin reconvertir el modelo.
- El paquete tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validacion de la comunidad ni soporte documentado de terceros.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la model card proporcionada; se remite a la model card del modelo base para las limitaciones de contenido.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el paquete conserva la licencia del modelo base.
- El paquete solo contiene los tensores usados en inferencia; no sirve para tareas que requieran el codificador de voz.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/w732857315/nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md
