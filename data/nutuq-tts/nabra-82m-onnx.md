# nutuq-tts/Nabra-82M-ONNX

## Resumen

Nabra-82M-ONNX es una exportación a formato ONNX del modelo de síntesis de voz Nabra-82M-v0.1, un ajuste fino de Kokoro-82M especializado en árabe estándar moderno (MSA) con la voz `af_msa` a 24 kHz. Lo desarrolla el proyecto Nutuq (autor de la cuenta `nutuq-tts`), y su propósito es ejecutar TTS árabe directamente en el navegador del usuario mediante `onnxruntime-web`, sin servidor ni GPU remota. El modelo base original es de Oddadmix y hereda la licencia Apache-2.0 de Kokoro-82M.

La relevancia de esta versión radica en que traslada un modelo de 82 millones de parámetros a inferencia local en el navegador con aceleración WebGPU (fp16) o WebAssembly, manteniendo la calidad del original y añadiendo una funcionalidad que el modelo PyTorch no ofrecía: marcas de tiempo por palabra derivadas de las duraciones por fonema que produce el propio grafo. Esto habilita subtitulado sincronizado y resaltado de palabras en aplicaciones web sin infraestructura de backend.

El port corrige además varios defectos del pipeline Python original (shadda, asimilación de «ال» con letras solares, respiración audible antes de frases) y conserva los fonemas ع / ح entrenados. La contrapartida es que requiere texto vocalizado (con diacríticos) y no incluye el diacritizador de camel-tools del demo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2, decoder estilo StyleTTS2 con predictor de duraciones), exportada a ONNX |
| Parametros totales | 82 M (heredados del modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa texto por fonemas, sin ventana de contexto declarada) |
| Tipos de cuantizacion | fp32 y fp16 (fp16 con algunos nodos en fp32 para compatibilidad WebGPU) |
| Idiomas soportados | árabe (MSA, voz `af_msa`) |
| Licencia | Apache-2.0 (modelo); el código G2P que usa espeak-ng/phonemizer es GPL-3.0 |
| Formato de pesos | ONNX (`nabra.onnx` fp32, `nabra_fp16.onnx`), voice pack binario `voice_af_msa.bin` (float32 [510, 256]), config JSON |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un TTS basado en StyleTTS2 con un decoder que predice duraciones por fonema. Nabra-82M-v0.1 es un ajuste fino de Kokoro sobre árabe estándar moderno con la voz `af_msa`. La exportación a ONNX conserva el grafo de inferencia y expone las duraciones por fonema como salida, lo que permite calcular marcas de tiempo por palabra. El front-end de texto a fonemas en el navegador es una compilación WebAssembly de espeak-ng que reproduce los mismos fonemas que el pipeline Python (misaki, phonemizer) con el que se entrenó el modelo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El port incluye scripts de exportación (`export/`) y comprobaciones automáticas contra PyTorch (`ALL CHECKS PASSED`, `ALL TIMING CHECKS PASSED`), lo que permite reproducir la conversión desde los pesos originales.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe estándar moderno a 24 kHz.
- Marcas de tiempo por palabra con precisión declarada de ±75 ms, derivadas de las duraciones por fonema del propio modelo.
- Conservación de los fonemas ع / ح entrenados (ausentes en el demo público original).
- Corrección de shadda (vocal tras shadda) y de la asimilación de «ال» con letras solares.
- Corrección de «ال» tras وَ فَ بِ كَ لِ (lām no se pierde ni se lee el alif).
- Aproximación de ض ط ص (vocal más oscura) en lugar de pronunciarlas د ت س.
- Eliminación de la respiración audible antes de frases (especialmente ante ه / ح).
- Ejecución en navegador con WebGPU fp16 (15× tiempo real en Apple M4 Pro con Chrome) o WASM (2,5× tiempo real).
- Sin tomas silenciosas en WebGPU fp16 (0 de 100, frente a ~1 de 10 en el export con bug).
- Integración mediante el paquete npm `nutuq` (ejecuta en Web Worker y carga los ficheros del repo).
- No incluye tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de artículos y contenido web en árabe: el modelo se ejecuta en el dispositivo del usuario vía WebGPU, de modo que una extensión o lector puede vocalizar texto sin enviar datos a un servidor y sin coste de GPU.
- Subtitulado y resaltado de palabras en tiempo real: las marcas de tiempo por palabra (±75 ms) permiten sincronizar el resaltado de la palabra que se está pronunciando en un reproductor o en una interfaz de lectura.
- Aplicaciones educativas de aprendizaje de árabe: la conservación de ع / ح y la corrección de shadda y «ال» hacen al modelo adecuado para practicar pronunciación y lectura vocalizada.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla web puede sintetizar contenido árabe localmente, sin dependencia de servicios en la nube y con baja latencia.
- Asistentes conversacionales en navegador: integrado como capa de voz de salida en un chatbot o asistente web, aprovechando la ejecución en Web Worker para no bloquear la interfaz.
- Prototipado y demos sin backend: al cargar los ficheros desde el repo (156 MB fp16 o 310 MB fp32, cacheados tras la primera carga), se puede desplegar una demo de TTS árabe como sitio estático.
- Generación de audio para contenido editorial en árabe: narración de boletines o resúmenes con texto vocalizado, con la ventaja de que el procesamiento ocurre en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad: 15× tiempo real con WebGPU fp16 y 2,5× con WASM en un Apple M4 Pro con Chrome, y una precisión de marcas de tiempo de ±75 ms.

## Requisitos de hardware

- Inferencia en el propio navegador del usuario; no requiere GPU de servidor.
- WebGPU fp16 recomendado para máximo rendimiento (15× tiempo real en Apple M4 Pro con Chrome); WASM como alternativa compatible (2,5× tiempo real).
- Descarga de 156 MB (fp16) o 310 MB (fp32), cacheada tras la primera carga.
- Cabe en cualquier equipo de consumo con navegador moderno que soporte WebGPU o WebAssembly; no se especifican requisitos mínimos de VRAM.
- Despliegue mediante el paquete npm `nutuq` o el motor `NabraEngine` del repositorio de GitHub; no se documentan opciones vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato).
- Para reexportar desde los pesos originales se requiere Python 3.12, PyTorch, onnx, onnxruntime, onnxscript, onnxconverter-common, misaki, phonemizer-fork y librosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Nabra-82M-ONNX | 82 M | no disponible | árabe (MSA) | Apache-2.0 (G2P GPL-3.0) | Navegador (ONNX, WebGPU/WASM) |
| Kokoro-82M | 82 M | no disponible | multilingüe (varias voces) | Apache-2.0 | Python/GPU, ONNX |
| Nabra-82M-v0.1 | 82 M | no disponible | árabe (MSA) | Apache-2.0 | PyTorch + Python G2P |
| StyleTTS2 | no disponible | no disponible | inglés principalmente | MIT (referencia) | Python/GPU |

La comparación con otros TTS árabes de tamano similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere texto vocalizado (con diacríticos); no incluye el diacritizador de camel-tools del demo original, por lo que texto sin vocalizar puede producir una pronunciación incorrecta.
- ض ط ص se aproximan con una vocal más oscura en lugar de pronunciarse correctamente; es una limitación conocida del port.
- Solo soporta árabe estándar moderno con la voz `af_msa`; no hay otras voces ni dialectos.
- El código G2P basado en espeak-ng y phonemizer es GPL-3.0, lo que impone obligaciones de licencia distintas a las del modelo (Apache-2.0) si se redistribuye ese componente.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de errores de pronunciación en texto ambiguo o sin vocalizar.
- El rendimiento depende del navegador y del soporte de WebGPU; en equipos sin WebGPU se recurre a WASM con menor velocidad (2,5× tiempo real).
- La primera carga implica descargar 156-310 MB; en conexiones lentas la experiencia inicial puede degradarse.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutuq-tts/Nabra-82M-ONNX
- Modelo base: https://huggingface.co/oddadmix/Nabra-82M-v0.1
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en vivo: https://nutuq.khaledelansari.com/?utm_source=hf_model
- Repositorio GitHub (motor web): https://github.com/KhaledElAnsari/nutuq/tree/main/voices/nabra/web
- Notas del port: https://github.com/KhaledElAnsari/nutuq/blob/main/voices/nabra/docs/PORT.md
- Paquete npm: https://www.npmjs.com/package/nutuq
- espeak-ng: https://github.com/espeak-ng/espeak-ng
