# super-libre/Qwen3-TTS-12Hz-1.7B-Base-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-GGUF es la conversion a formato GGUF del modelo Qwen3-TTS-12Hz-1.7B-Base de Alibaba (Qwen), un modelo de sintesis de voz (text-to-speech) de 1.733 millones de parametros que destaca por su capacidad de clonacion de voz a partir de una grabacion de referencia corta (hasta 30 segundos), con o sin transcripcion. La conversion la publica el usuario super-libre, no el equipo de Qwen, y esta pensada para ejecutarse en llama.cpp.

El modelo resuelve el problema de generar voz sintetica personalizada en local: el archivo principal (talker) contiene el modelo de texto cuantizado en Q4_K_M, y un segundo archivo `mmproj` en BF16/F16/F32 aloja el encoder de hablante (ECAPA-TDNN), el encoder del tokenizador de voz (Mimi), el predictor de codigos y el decoder del codec (code2wav). La arquitectura opera a 12 Hz de tasa de frames de audio, de ahi el "12Hz" del nombre.

Su relevancia ahora es practica: permite clonacion de voz con calidad comparable al modelo original (WER de 2,16% en una evaluacion con faster-whisper large-v3-turbo y similitud de hablante de 0,986) en una GPU de consumo como la RTX 3090, con licencia Apache 2.0 y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker tipo transformer (texto) + encoder de hablante ECAPA-TDNN + encoder de tokenizador de voz Mimi + predictor de codigos + decoder de codec (code2wav); TTS a 12 Hz |
| Parametros totales | 1.733.157.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para el talker (169 tensores Q4_K, 29 Q6_K, 113 F32); mmproj en BF16/F16/F32 |
| Idiomas soportados | no disponible (la model card muestra ejemplo con `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dos archivos: talker + mmproj |

## Arquitectura y entrenamiento

La conversion separa el modelo en dos componentes. El talker es el modelo de texto y se cuantiza con el `llama-quantize` estandar de llama.cpp en Q4_K_M sin overrides ni importance matrix: Q4_K para las matrices y para `token_embd` (con `text_projection` plegado por el conversor y la tabla del codec de 155.008 filas), Q6_K para `attn_v`, `ffn_down` (en las capas que `use_more_bits` selecciona) y `output` (la cabeza del codec), y F32 para las normas. El `mmproj` se mantiene a precision completa (507 tensores: 290 F32, 140 BF16, 77 F16) porque el encoder del tokenizador de voz elige codigos por vecino mas cercano en el codebook y pequenos errores cambiarian los codigos.

No se genero version con importance matrix: segun el autor, en los modelos CustomVoice de esta familia un imatrix calculado con texto generico empeoro la calidad del habla (mayor WER y frases corruptas). La conversion se hizo con el `convert_hf_to_gguf.py` de llama.cpp `master` en el commit `9f7ebbc`, sin modificar el conversor, a partir de la revision `fd4b2543` del modelo original. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto.
- Clonacion de voz desde una grabacion de referencia de hasta 30 segundos.
- Modo con transcripcion de la referencia ("ICL", el mas fiel a la voz) y modo sin transcripcion, usando solo el embedding de hablante.
- Generacion de audio en formato WAV mediante la herramienta `llama-tts`.
- Inferencia en CPU y GPU (validado en RTX 3090).
- Soporte multilingue: no disponible en detalle; la model card solo muestra el parametro `--tts-lang english`.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento.

## Casos de uso

- Clonacion de voz para audiolibros y narracion: con una muestra de 30 segundos y su transcripcion se genera voz consistente para capitulos largos, ejecutando el modelo en local con llama.cpp.
- Doblaje y localizacion de contenido: usar la voz de un actor o presentador autorizado como referencia para generar nuevas locuciones sin volver a grabar.
- Asistentes de voz offline: integrar `llama-tts` en un pipeline local de reconocimiento + respuesta + sintesis, sin enviar audio a servicios externos.
- Accesibilidad: convertir texto a voz con una voz personalizada para usuarios con discapacidad del habla que hayan grabado previamente su propia voz.
- Prototipado de interfaces conversacionales: generar respuestas habladas en entornos de desarrollo con una RTX 3090 o incluso en CPU para pruebas de integracion.
- Generacion de avisos y locuciones dinamicas: sintetizar mensajes variables (numeros, nombres) en sistemas de megafonia o IVR, con la advertencia de que las normalizaciones de numeros y deletreo son el punto debil observado (WER superior al 20% en casos como "9.30" o "seashells").
- Investigacion en TTS: servir como base cuantizada reproducible para experimentos de clonacion de voz y comparacion con el modelo original en safetensors.

## Benchmarks y rendimiento

Evaluacion publicada por el autor de la conversion (runtime separado que carga los archivos GGUF tal como se almacenan, dos voces publicas de LibriSpeech, una masculina y una femenina, 30 frases en ingles, 2 semillas cada una, RTX 3090):

| Metrica | GGUF Q4_K_M | Safetensors original (cuantizado al cargar a mix Q4_K_M similar) |
|---|---|---|
| WER (faster-whisper large-v3-turbo, 2.180 palabras) | 2,16% | 2,16% |
| Similitud de hablante media con la referencia | 0,986 | 0,986 |

Comprobaciones frente al safetensors original en CPU:

| Comprobacion | Resultado |
|---|---|
| Codigos del encoder del tokenizador de voz (2 clips de LibriSpeech) | 2095 de 2096 y 1631 de 1632 codigos identicos; todos los codigos del primer codebook identicos |
| Embedding de hablante | Identico (coseno 1,000000) |
| Salida del decoder del codec | 34,4 dB respecto al original (redondear todos los pesos a BF16 daria 23,0 dB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el talker Q4_K_M ocupa 1.035.971.392 bytes (~1,0 GB) y el mmproj BF16 840.288.032 bytes (~0,84 GB); en total unos 1,9 GB de pesos, mas overhead de contexto y buffers de inferencia.
- GPU recomendadas: validado en RTX 3090; por tamano cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, etc.).
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: llama.cpp mediante la herramienta `llama-tts` con `-m` (talker) y `--mmproj`; tambien es posible ejecutar en CPU.
- Latencia y throughput: no disponible. La evaluacion citada genero 30 frases con 2 semillas en una RTX 3090, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clonacion de voz | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-GGUF (esta ficha) | 1,73B | no disponible | Si, con o sin transcripcion | Apache 2.0 | GGUF (talker + mmproj) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (original) | 1,73B | no disponible | Si, con o sin transcripcion | Apache 2.0 | safetensors |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | 1,73B | no disponible | Solo desde embedding de hablante (mmproj anterior al encoder del tokenizador) | Apache 2.0 | GGUF |
| super-libre/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF | 1,73B | no disponible | Variante CustomVoice; misma colocacion de tensores en Q4_K_M | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha por ni afiliada al equipo de Qwen; los cambios respecto al original son la conversion a GGUF y la cuantizacion.
- Riesgo de alucinacion y errores de pronunciacion: en la evaluacion, las unicas frases por encima del 20% de WER fueron normalizaciones de numeros y deletreo ("9.30", "seashells"), tanto en el GGUF como en el original.
- El modo sin transcripcion (solo embedding de hablante) es menos fiel a la voz que el modo ICL con transcripcion.
- No se genero importance matrix; intentarlo con texto generico en esta familia degrada el habla.
- El mmproj debe permanecer a precision completa: cuantizarlo alteraria los codigos del tokenizador de voz.
- Idiomas soportados no documentados; la evaluacion publicada es solo en ingles.
- Licencia Apache 2.0 permite uso comercial, pero la clonacion de voz plantea riesgos legales y eticos (consentimiento de la persona cuya voz se clona, suplantacion, deepfakes) que deben gestionarse en produccion.
- Al ser una cuantizacion Q4_K_M, la fidelidad del codec decoder es de 34,4 dB respecto al original, no identica.
- No se documentan sesgos especificos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Conversion alternativa de ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Variante CustomVoice GGUF del mismo autor: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/9f7ebbcb92adac5dda02cd4ed6d92e3d796f4567
