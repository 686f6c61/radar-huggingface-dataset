# pythainlp/MaKokTTS-v1

## Resumen
MaKokTTS v1 es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por PyThaiNLP, obtenido por ajuste fino de Qwen/Qwen3-TTS-12Hz-0.6B-Base. Resuelve dos problemas que la mayoría de TTS open source no cubren bien en tailandés: el control de emoción dentro de una misma frase mediante etiquetas en línea y la clonación de voz zero-shot a partir de una referencia de 3 a 10 segundos. El repositorio publica pesos PyTorch (safetensors) y grafos ONNX Runtime verificados, lo que permite inferencia sin PyTorch.

El modelo tiene 914.643.008 parámetros según los metadatos del Hub, se distribuye bajo licencia Apache 2.0 y su idioma soportado es únicamente tailandés. El repo ocupa 6,6 GB. Su relevancia inmediata es práctica: la model card reporta un CER tailandés de 0.000 medido con Whisper en los ejemplos publicados y una velocidad de 2,3 veces tiempo real en GPU con ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-TTS 12 Hz (talker/sub-talker con speaker_encoder congelado); detalles internos no disponibles |
| Parámetros totales | 914.643.008 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos PyTorch en bf16 (model.safetensors, 1,8 GB) y grafos ONNX Runtime (GPU y CPU FP32); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento
MaKokTTS v1 se construye sobre Qwen3-TTS-12Hz-0.6B-Base, un modelo TTS de Qwen con representación a 12 Hz, y conserva intacto el speaker_encoder para la clonación de voz. El ajuste fino se hizo con SFT distribuido en bf16 sobre 2 RTX 4090, batch efectivo 32, tasa de aprendizaje 5e-5 con decodificación coseno, y con alineación causal de un paso del talker y entropía cruzada exacta sin desplazamiento del sub-talker. El checkpoint seleccionado fue el de la época 3, escogido por el equilibrio entre CER tailandés y similitud de hablante en zero-shot.

Los datos de entrenamiento son 39.545 enunciados emocionales de estudio a 24 kHz, generados a partir de 12.314 prompts balanceados que cubren las 9 emociones y los 72 pares ordenados de cambio de emoción a mitad de frase. Se condicionaron con actores de estudio `mic_con` de airesearch/thai-ser mediante k2-fsa/OmniVoice, y se filtraron con similitud de hablante ECAPA-TDNN y umbrales de CER de biodatlab/whisper-small-th-combined.

## Capacidades
- Síntesis de voz en tailandés con control de emoción en línea mediante 9 etiquetas: neutral, happy, sad, angry, fear, surprise, calm, whisper y loud.
- Cambio de emoción a mitad de frase, con múltiples conmutaciones por enunciado.
- Clonación de voz zero-shot a partir de un WAV de referencia de 3 a 10 segundos, en modo x-vector o en modo ICL completo pasando también el texto de referencia.
- Ejecución con PyTorch mediante la librería qwen-tts o solo con ONNX Runtime (GPU o CPU), sin dependencia de PyTorch en inferencia.
- Interfaz de línea de comandos incluida (infer.py e infer_onnx.py).
- No se documentan otras capacidades como vision, audio de entrada o tool calling.

## Casos de uso
- Audiolibros y narración en tailandés: el modelo permite alternar emociones dentro de un párrafo (`[neutral]` a `[sad]`) sin regenerar la locución completa, algo útil para ficción y contenido divulgativo.
- Doblaje y posproducción: con clonación zero-shot desde 3-10 s del actor original se pueden generar líneas nuevas manteniendo el timbre, y ajustar la emoción por frase en la mesa de edición.
- Atención al cliente con voz sintética: para avisos, IVR y notificaciones en tailandés con tono calmado o neutral y consistencia de voz entre llamadas.
- Accesibilidad: lectura en voz alta de documentos en tailandés para usuarios con discapacidad visual, usando la etiqueta `[calm]` o `[whisper]` según el contexto.
- Publicidad y contenido para redes: generación rápida de variantes de un mismo guion con distintas emociones y voces clonadas, sin regrabar en estudio.
- Prototipado de asistentes conversacionales: pruebas de UX con voces personalizadas antes de invertir en grabación humana, aprovechando el RTF de 0,43 en GPU con ONNX Runtime.
- Sistemas embebidos o servidores sin PyTorch: los grafos ONNX permiten desplegar la síntesis en entornos donde solo se admite onnxruntime.

## Benchmarks y rendimiento
La model card publica métricas de los ejemplos de demostración y una comparativa de velocidad. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

| Muestra (zero-shot, voz no vista) | CER tailandés (Whisper) | Similitud de hablante ECAPA |
|---|---:|---:|
| neutral a sad | 0.000 | 0.443 |
| happy a whisper | 0.000 | 0.489 |
| calm a angry | 0.000 | 0.389 |
| neutral a fear | 0.000 | 0.463 |

| Runtime | Duración de audio | Tiempo de síntesis | RTF | CER tailandés |
|---|---:|---:|---:|---:|
| ONNX Runtime GPU (CUDAExecutionProvider) | 3,36 s | 1,43 s | 0,43 (2,3x tiempo real) | 0.000 |
| PyTorch bf16 (RTX 4090) | 3,20 s | ~1,60 s | ~0,50 (2,0x tiempo real) | 0.000 |
| ONNX Runtime CPU (FP32) | 3,36 s | 20,48 s | 6,10 (0,16x tiempo real) | 0.000 |

## Requisitos de hardware
- VRAM estimada: el checkpoint en bf16 ocupa 1,8 GB; con overhead de inferencia cabe holgadamente en GPUs de 8 GB o menos, aunque no se publica una cifra exacta de VRAM pico.
- GPU recomendadas: RTX 4090 (medida en la model card, RTF ~0,50 en PyTorch bf16 y 0,43 en ONNX GPU). No se reportan mediciones en A100, H100 ni otras GPUs.
- GPU de consumo: sí, es un modelo de menos de 1.000 millones de parámetros y 1,8 GB de pesos, por lo que entra en tarjetas consumer con al menos 4-8 GB de VRAM.
- Despliegue: PyTorch con qwen-tts (device_map y attn_implementation sdpa), ONNX Runtime GPU con CUDAExecutionProvider u ONNX Runtime CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,43 en GPU con ONNX Runtime, ~0,50 en PyTorch bf16 en RTX 4090 y 6,10 en CPU FP32 (0,16x tiempo real).

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Clonación zero-shot | Control emocional en línea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MaKokTTS v1 | 914.643.008 | Tailandés | Sí (3-10 s de referencia) | Sí (9 etiquetas) | Apache 2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | ~0,6 B (según nombre) | Multilingüe | No documentado en la ficha | No documentado en la ficha | Apache 2.0 | Hugging Face |
| Otros TTS en tailandés | No disponible | Tailandés | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos TTS en tailandés en la información proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Solo soporta tailandés; cualquier texto en otro idioma queda fuera del alcance declarado.
- Riesgo de alucinación y errores de pronunciación en texto no visto, aunque los ejemplos reportan CER 0.000 en las frases de demostración.
- Sesgos: el modelo se entrenó con actores de estudio `mic_con` de airesearch/thai-ser, lo que puede sesgar el timbre y la prosodia hacia ese tipo de voz y no hacia hablantes dialectales o de otras regiones.
- La similitud de hablante ECAPA reportada está entre 0,389 y 0,489, un rango moderado: la clonación se acerca al timbre de referencia pero no lo replica con fidelidad alta.
- Es obligatorio pasar non_streaming_mode=True en PyTorch y respetar el diseño de prompt del ajuste fino; no hacerlo degrada la salida.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia y condiciones de los datos de entrenamiento derivados de airesearch/thai-ser y k2-fsa/OmniVoice más allá de lo declarado en la model card.
- No se documentan cuantizaciones más allá de bf16 y ONNX FP32, ni soporte para motores de alta concurrencia como vLLM o TGI.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/pythainlp/MaKokTTS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset: https://huggingface.co/datasets/pythainlp/MaKokTTS-v1-dataset
- Código en GitHub: https://github.com/PyThaiNLP/MaKokTTS
- Dataset de referencia de hablantes: https://huggingface.co/datasets/airesearch/thai-ser
- Herramienta de generación de datos: https://huggingface.co/k2-fsa/OmniVoice
