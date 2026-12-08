# WeReCooking/Haru-4B-WebGPU

## Resumen

Haru-4B-WebGPU es un empaquetado de cuantizacion int8 del modelo Haru-4B de higurashi-ai, preparado por WeReCooking para su ejecucion en navegador mediante WebGPU con kernels escritos en WGSL. No se trata de un checkpoint PyTorch, ONNX ni GGUF, sino de un pack binario plano (12 shards de hasta ~480 MB, 5,28 GB en total) que consume el motor `haru/engine.js` del Space Avatar Forcing WebGPU. El modelo subyacente es un sistema audio-to-audio full-duplex de speech-to-speech que combina un tokenizador acustico VibeVoice de Microsoft (MIT) con un backbone Qwen3.5 (Apache-2.0), orientado a conversaciones de voz en tiempo real.

La relevancia de este artefacto es de infraestructura: demuestra que un modelo de 4B con decodificacion acustica puede servirse en el navegador sin backend, con cuantizacion int8 simetrica en grupo 32 y acumulacion en f32, manteniendo una fidelidad verificada frente a la ejecucion original en bf16. El autor documenta explicitamente que 4 bits destruye el modelo (SNR de hidden states por debajo de 1 dB), por lo que 8 bits con grupo 32 es el suelo de cuantizacion viable.

El pack esta pensado exclusivamente para inferencia de audio en ingles: el vocabulario de salida se ha recortado a 127.817 tokens ASCII, frente a los 248.320 originales. La licencia Apache-2.0 de los pesos fuente se conserva. El modelo base tiene 4B parametros y una arquitectura hibrida con 32 capas de decodificador (24 de DeltaNet con compuertas y 8 de atencion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas de decodificador (24 gated DeltaNet + 8 atencion) sobre backbone Qwen3.5, con codec acustico VibeVoice (687 M) y cabeza MeanFlow |
| Parametros totales | 4B (modelo base Haru-4B); pack con codec de 687 M adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (verificado hasta 503 posiciones de prompt + 98 frames en vivo; conversaciones >100 frames no verificadas) |
| Tipos de cuantizacion | int8 simetrico, grupo 32 a lo largo de K, escala f16, acumulacion f32; componentes f32 (GDN in_proj_a/b, A_log, dt_bias, conv1d, normas) y f16 (proyectores de audio, latent_proj y proyeccion final de MeanFlow) |
| Idiomas soportados | en (vocabulario de salida ASCII-only; otros idiomas no verificados) |
| Licencia | apache-2.0 |
| Formato de pesos | Pack binario plano propietario: `manifest.json` + `w000.bin` ... `w011.bin` + `vocab.json` + `cards.json` + `en_ref_prepared.wav` (no es safetensors, ONNX ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Haru-4B emplea una arquitectura hibrida de secuencia: 32 capas de decodificador en las que 24 son gated DeltaNet (GDN, mecanismo de estado lineal con compuertas) y 8 son capas de atencion convencional, sobre un backbone Qwen3.5. A esto se anade un codec acustico VibeVoice de Microsoft (687 M parametros) que actua como tokenizador y decodificador de audio, y una cabeza MeanFlow para la generacion de latentes. El pipeline es audio-to-audio full-duplex, es decir, entrada y salida de voz simultaneas con senalizacion de turno mediante tokens PAD/EOP.

El pack WebGPU no reentrena el modelo: repaqueta los pesos de `model.safetensors` de higurashi-ai/Haru-4B mediante `pack_weights.py`. La cuantizacion aplica int8 simetrico con grupo 32 en la dimension K y escala f16 a las 32 capas del decodificador (q/k/v/o, in_proj qkv/z, out_proj, MLP), al codec encoder/decoder (matrices densas int8 g32; convoluciones depthwise, stem y head en f32) y a la cabeza MeanFlow (con la parte constante de su condicionamiento precalculada en f32 para guidance 1.0-2.0). Las normas, conv1d y parametros GDN especificos se mantienen en f32. El embedding/output head atado se recorta a 127.817 filas ASCII, con PAD y EOP en f32.

La verificacion se realizo en Chromium headless sobre SwiftShader (WebGPU por software) contra la ejecucion original en PyTorch bf16 en CPU: SNR de hidden state medio de 27,4 dB (objetivo >= 20 dB), coincidencia de mejor token 98/98, error absoluto medio de logits de 0,42, SNR del latente de la cabeza MeanFlow de 25,4 dB y error de cuantizacion medio de 44,8 dB SNR (peor caso 40,8 dB sobre 294 matrices int8). No se verifico la velocidad en GPU real, conversaciones de mas de 100 frames, otros idiomas ni el eco con altavoces.

## Capacidades

- Generacion de voz a voz (speech-to-speech) full-duplex: procesa audio de entrada y produce audio de salida de forma simultanea.
- Senalizacion de turno conversacional mediante tokens PAD/EOP, con margen verificado de +0,022 y error absoluto medio de 0,105 (objetivo <= 0,2).
- Entrada de voz de referencia para clonacion de timbre: el pack incluye `en_ref_prepared.wav` (30 s, 24 kHz, dominio publico).
- Tarjetas de sistema ChatML pre-tokenizadas (`cards.json`) para persona, relacion y situacion de los avatares del Space.
- Generacion de latentes acusticos mediante cabeza MeanFlow con guidance configurable entre 1.0 y 2.0.
- Inferencia en navegador via WebGPU y WGSL, sin backend de servidor.
- No soporta tool calling, function calling ni razonamiento multi-paso como tales: es un modelo de audio conversacional, no un LLM de proposito general.
- Capacidad multilingue: solo ingles (vocabulario ASCII-only).

## Casos de uso

- Avatares conversacionales en navegador: el pack se integra en el Space Avatar Forcing WebGPU y permite mantener una conversacion de voz con un personaje sin enviar audio a un servidor, ya que todo el calculo ocurre en la GPU del cliente via WebGPU.
- Demostraciones interactivas de speech-to-speech: util para prototipar experiencias de voz en webs publicas donde no se quiere desplegar infraestructura de inferencia, aceptando la penalizacion de latencia del hardware del usuario.
- Investigacion sobre cuantizacion extrema: el pack documenta con detalle el impacto de int8 g32 frente a 4 bits (SNR por debajo de 1 dB con round-to-nearest a 4 bits), lo que lo convierte en una referencia para estudiar limites de compresion en modelos hibridos con estado lineal.
- Evaluacion de WebGPU como plataforma de inferencia: `haru-bench.html` permite medir tiempos en GPU real, algo que el autor deja explicitamente sin verificar, por lo que sirve para caracterizar el rendimiento de kernels WGSL en distintos navegadores y tarjetas.
- Pruebas de clonacion de voz controlada: con una referencia de 30 s y las tarjetas ChatML incluidas, se pueden montar escenarios de personaje con relacion y situacion predefinidas para estudiar consistencia de timbre en conversaciones cortas.
- Educacion y divulgacion: al ser un binario plano con `manifest.json` que describe cada tensor (nombre, shard, offset, bytes, tipo, forma) y SHA-256 por shard, es un material didactico util para explicar el formato de pesos, la cuantizacion por grupos y la verificacion numerica frente a una ejecucion de referencia.
- Integracion en aplicaciones de escritorio con WebGPU (Electron, Tauri): el motor `engine.js` puede reutilizarse fuera del navegador para asistentes de voz locales en ingles con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta verificaciones de fidelidad numerica frente a la ejecucion original en bf16:

| Comprobacion | Resultado | Objetivo |
|---|---|---|
| SNR de hidden state (norma final), 98 frames | media 27,4 dB, mediana 28,8 dB; 5 frames tardios a 8-13 dB | >= 20 dB |
| Margen PAD-EOP (turn-taking) | sesgo +0,022, error absoluto medio 0,105 | <= 0,2 |
| Coincidencia de mejor token con el original | 98/98 | >= 0,99 |
| Error absoluto medio de logits en tokens compartidos | 0,42 | no disponible |
| SNR del latente de la cabeza MeanFlow | media 25,4 dB | >= 18 dB |
| Residual tras capas 0 / 3 / 15 / 31 | 32,6 / 45,4 / 47,3 / 27,1 dB | no disponible |
| Primeras 8 posiciones de prompt, hidden final | 18-39 dB | no disponible |
| Decoder del codec vs codec fp32, 10 frames | 32,3-46 dB (primeros tres frames 32,3-32,7 dB) | >= 33 dB |
| Encoder del codec vs codec fp32, 10 frames | 26-52 dB (26-29 dB en frames casi silenciosos, 50-52 dB en voz) | >= 30 dB |
| Encode de voz de referencia | 48-50 dB | no disponible |
| Error de cuantizacion por matriz | media 44,8 dB SNR, peor 40,8 dB sobre 294 matrices int8 | no disponible |

No se ha medido velocidad en GPU real; las pruebas se hicieron en SwiftShader, aproximadamente 1000 veces mas lento que una GPU.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 5,28 GB en disco; en inferencia se necesita espacio para los pesos int8/f32/f16 mas las activaciones, por lo que se estima un minimo practico de 6-8 GB de memoria de GPU. No hay cifra oficial publicada.
- GPU recomendadas: no disponible. El autor no ha medido en GPU real; el motor requiere un navegador con soporte WebGPU (Chrome/Edge recientes, Safari en versiones recientes).
- GPU de consumo: probablemente viable en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores), pero sin confirmacion empirica por parte del autor.
- Despliegue: exclusivamente mediante el motor `haru/engine.js` del Space Avatar Forcing WebGPU y navegador con WebGPU. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es un binario plano propio.
- Latencia y throughput: no disponibles en GPU real. En SwiftShader (software) el rendimiento es aproximadamente 1000 veces inferior al de una GPU. La herramienta `haru-bench.html` del Space permite medir tiempos en hardware real.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de speech-to-speech full-duplex en el mismo rango de tamano ni con empaquetado WebGPU, y no se dispone de cifras de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- El pack no es un checkpoint estandar: solo lo puede leer el motor `haru/engine.js` del Space Avatar Forcing WebGPU. No funciona con PyTorch, ONNX, GGUF, vLLM, llama.cpp ni Ollama.
- Solo ingles: el vocabulario de salida se ha recortado a 127.817 tokens ASCII, por lo que cualquier otro idioma queda fuera del alcance verificado.
- No verificado en GPU real: todas las comprobaciones se hicieron en SwiftShader; el rendimiento real y la estabilidad en distintas GPU y navegadores estan sin medir.
- Conversaciones de mas de 100 frames no verificadas; el autor solo comprobo plausibilidad en 8 frames de ejecucion libre tras el prompt.
- El eco con altavoces no esta verificado, lo que limita el uso en entornos de manos libres sin auriculares.
- Riesgo de alucinacion acustica y de deriva en la trayectoria muestreada: en ejecucion libre, tras los dos primeros frames los tokens PAD/EOP coinciden con el original pero la trayectoria muestreada diverge.
- La cuantizacion int8 g32 es el minimo viable: 4 bits destruye el modelo (SNR de hidden states por debajo de 1 dB). No se debe intentar comprimir mas sin reentrenamiento.
- El decoder del codec queda ligeramente por debajo del objetivo en los tres primeros frames (32,3-32,7 dB frente a 33 dB) y el encoder baja a 26-29 dB en frames casi silenciosos.
- Licencia Apache-2.0 heredada de los pesos fuente; el credito del modelo corresponde a higurashi-ai. El pack incorpora el tokenizador VibeVoice de Microsoft bajo MIT y el backbone Qwen3.5 bajo Apache-2.0, por lo que se deben respetar ambas licencias.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeReCooking/Haru-4B-WebGPU
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Codigo del modelo base: https://github.com/higurashi-ai/Haru
- Space Avatar Forcing WebGPU: https://huggingface.co/spaces/WeReCooking/AvatarForcing-WebGPU
- Space de referencia haru-4b: https://huggingface.co/spaces/hugging-apps/haru-4b
