# spizganed/doosha

## Resumen

Doosha es un modelo de texto a voz (TTS) neuronal de 48 kHz desarrollado por el usuario spizganed, pensado para ejecutarse en dispositivos de consumo sin dependencias de Python, ONNX ni PyTorch. Se distribuye como un único binario de pesos de aproximadamente 79 MB (`model.bin`) acompañado de un vocabulario (`tokens.txt`), y su motor de inferencia está escrito en C puro con una versión compilable a WebAssembly. Está construido sobre Kyutai Pocket TTS y entrenado con el corpus VCTK (voz `p307`).

Su relevancia radica en la combinación de calidad de audio a 48 kHz con un despliegue extremadamente ligero: en un teléfono Android ARM64 reporta entre 91 y 151 ms hasta el primer sonido y unas 5 veces tiempo real, y en navegador con WebAssembly SIMD (un hilo) entre 50 y 150 ms hasta el primer sonido y 2,8 a 3,6 veces tiempo real. Incluye además una utilidad de clonación de voz sin reentrenamiento y un servidor local compatible con el endpoint `/v1/audio/speech` de la API de OpenAI.

El modelo solo soporta inglés, tiene licencia CC-BY 4.0 para los pesos y Apache 2.0 para el código, y se publica con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en Kyutai Pocket TTS (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (medido en la app Android ARM64 NEON con fp16); otros tipos no disponibles |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY 4.0 (pesos `model.bin` y `tokens.txt`); Apache 2.0 (codigo del motor) |
| Formato de pesos | binario propio (`model.bin`, ~79 MB) para el runtime en C/WebAssembly; no safetensors ni GGUF |
| Frecuencia de muestreo de audio | 48 kHz |
| Tamano del repositorio | ~0,1 GB |
| Biblioteca | pocket-tts |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se apoya en Kyutai Pocket TTS, pero no detalla la arquitectura interna (tipo de transformer, capas, atencion, decodificador vocacional, etc.). El artefacto de inferencia es un binario de pesos de unos 79 MB consumido por un motor escrito en C puro (`c/doosha.c`) con kernels optimizados para ARM64 NEON y una compilacion a WebAssembly con SIMD.

El entrenamiento utiliza el VCTK Corpus, concretamente la voz `p307` bajo licencia CC-BY 4.0. No se especifica el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF, DPO u optimizacion similar. La model card menciona una utilidad (`tools/make_voice.py`) que permite adaptar la voz a partir de una muestra de referencia (`--voice ref.wav`) sin reentrenar el modelo.

## Capacidades

- Sintesis de voz a 48 kHz en ingles a partir de texto plano.
- Inferencia en C puro sin dependencias de Python, ONNX o PyTorch.
- Ejecucion nativa en Android ARM64 (NEON, fp16) y en navegador mediante WebAssembly SIMD.
- Clonacion o adaptacion de voz sin entrenamiento a partir de un audio de referencia.
- Servidor HTTP local con API compatible con OpenAI (`POST /v1/audio/speech`).
- Ejemplos publicados que cubren heteronimos ("read", "wind"), texto casual y narracion.
- No se reportan capacidades de tool calling, agentes, vision, audio de entrada, razonamiento multi-paso ni multilingueismo.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones Android: el modelo puede integrarse como motor TTS nativo, con 91-151 ms hasta el primer sonido y ~79 MB de huella, adecuado para dispositivos con recursos limitados.
- Asistentes de voz en navegador: la compilacion a WebAssembly SIMD permite sintetizar en cliente sin enviar texto a servidores, con latencias de 50-150 ms al primer sonido.
- Generacion de audio para videojuegos o prototipos interactive: la adaptacion de voz sin entrenamiento permitiria crear voces de personaje a partir de muestras breves.
- Accesibilidad y lectura de articulos: la salida a 48 kHz y la ejecucion offline en escritorio mediante el CLI en C encajan en herramientas de lectura para usuarios con discapacidad visual.
- Servicio local compatible con OpenAI: el binario `doosha-serve` expone `/v1/audio/speech`, lo que permite sustituir llamadas a la API de OpenAI en entornos aislados sin conexion.
- Narracion de contenidos en ingles (audiolibros, avisos, tutoriales) con un unico binario desplegable en servidores modestos o equipos de escritorio sin GPU dedicada.
- Evaluacion de calidad de TTS en entornos de investigacion: el repositorio incluye receta de entrenamiento (`RECIPE.md`) y muestras comparativas, lo que facilita reproducir y comparar resultados con Pocket TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de velocidad y latencia:

| Escenario | Primer sonido | Velocidad |
|---|---|---|
| App Android nativa (ARM64 NEON, fp16) | 91-151 ms | ~5x tiempo real |
| CLI en C portable (ARM64 NEON) | no disponible | 3,8 s de audio en 1,79 s (incluye carga de 79 MB) |
| Navegador (WebAssembly SIMD, 1 hilo) | ~50-150 ms | ~2,8-3,6x tiempo real (~22 ms / frame de 80 ms) |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU (ARM64 NEON o x86 con C compilado) con un binario de unos 79 MB en memoria.
- GPU recomendadas: no se reportan; el diseno apunta a CPU y WebAssembly.
- Cabe en GPU de consumo: si, en la medida en que no requiere GPU; la inferencia es CPU-only en los datos publicados.
- Opciones de despliegue: binario CLI en C (`doosha`), servidor local compatible con OpenAI (`doosha-serve`), aplicacion Android nativa y WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91-151 ms al primer sonido y ~5x tiempo real en Android ARM64; ~50-150 ms al primer sonido y ~2,8-3,6x tiempo real en navegador con un hilo; 3,8 s de audio en 1,79 s en CLI ARM64 incluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doosha | no disponible (~79 MB de pesos) | no disponible | ~5x tiempo real en Android ARM64; 48 kHz | CC-BY 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face, GitHub, HF Space y GitHub Pages |
| Kyutai Pocket TTS | no disponible en la informacion | no disponible | no disponible | no disponible | Repositorio de Kyutai citado como base |
| Alternativas TTS neuronales de codigo abierto | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria; el unico pariente identificado es Kyutai Pocket TTS, del que Doosha deriva.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de soporte multilingue.
- No se publican datos de sesgos, calidad subjetiva (MOS) ni evaluacion de robustez en texto fuera de dominio.
- La clonacion de voz a partir de una muestra de referencia plantea riesgos de uso indebido (suplantacion, deepfakes) y debe restringirse a voces con consentimiento.
- Los pesos estan bajo CC-BY 4.0: el uso comercial es posible, pero exige atribucion; el codigo del motor es Apache 2.0 con sus propias obligaciones.
- El dataset VCTK tiene licencia CC-BY 4.0 y la voz usada es `p307`; cualquier redistribucion de derivados debe respetar esa atribucion.
- No se especifica la longitud maxima de texto por inferencia ni el comportamiento con entradas muy largas.
- El modelo tiene 0 descargas y 0 likes y se publico el 25 de diciembre de 2026: no hay validacion externa ni comunidad que confirme los tiempos reportados.
- El motor en C puro no cuenta con integracion conocida en frameworks estandar (PyTorch, ONNX Runtime, vLLM); la integracion en produccion requeriria compilar y mantener el codigo C o el modulo WebAssembly.

## Enlaces

- Hugging Face: https://huggingface.co/spizganed/doosha
- Demo en HF Space: https://huggingface.co/spaces/spizganed/doosha
- Demo en GitHub Pages: https://spizganed.github.io/doosha/
- Codigo fuente (Apache 2.0): https://github.com/spizganed/doosha
- Receta de entrenamiento: https://github.com/spizganed/doosha/blob/main/RECIPE.md
- Kyutai Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- VCTK Corpus: https://datashare.ed.ac.uk/handle/10283/3443
