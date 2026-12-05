# Synapsr/komz-pro-v2

## Resumen

Komz Pro v2 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (`br`) con soporte secundario de frances (`fr`), desarrollado por Synapsr dentro de la familia Komz. Se trata de un ajuste fino del checkpoint `nvidia/parakeet-tdt-0.6b-v3` (arquitectura Parakeet-TDT de 627 millones de parametros) orientado a transcripcion de audio radiofonico en bretón, un idioma de bajos recursos con escasa cobertura en los sistemas ASR comerciales.

El modelo se distribuye empaquetado para `sherpa-onnx` en formato ONNX cuantizado a INT8 (670,6 MB), lo que permite inferencia en CPU, dispositivos moviles y entornos sin GPU. La model card lo marca explicitamente como version legacy (`v2.0`), conservada por reproducibilidad y comparacion historica, y recomienda migrar a `Synapsr/komz-pro-v3` o `Synapsr/komz-mini-v3` para uso en produccion.

La relevancia actual es doble: por un lado, demuestra que es viable adaptar un modelo multilingue de 627M a un idioma minoritario con solo 208 horas de audio; por otro, sus resultados (WER del 29,48% en el conjunto Selaou Gold Radio) quedan lejos de alternativas como `bretagne-whisper-ct2` (15,10%), lo que lo convierte en un caso de estudio sobre los limites del ajuste fino frente a modelos base mas capaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (transducer TDT, token-and-duration transducer) |
| Parametros totales | 627 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio en ventanas) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx), BF16 (checkpoint NeMo) |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (INT8, encoder/decoder/joiner), NeMo/BF16 para la variante GPU |
| Tamano del paquete INT8 | 670,6 MB |
| Entrada de audio | PCM mono a 16 kHz, `feature_dim=128` |
| Tokenizer | SentencePiece multilingue de 8.192 tokens (25 idiomas europeos + bretón) |
| Runtime | sherpa-onnx / ONNX Runtime |

## Arquitectura y entrenamiento

Komz Pro v2 parte del checkpoint `nvidia/parakeet-tdt-0.6b-v3`, un modelo transducer con decodificacion TDT (token-and-duration transducer) de 627 millones de parametros. La arquitectura transducer combina un encoder acustico, un predictor (decoder) y una red conjunta (joiner) que emite simultaneamente token y duracion, lo que reduce el numero de pasos de decodificacion frente a un CTC o un transducer clasico. El tokenizer es un SentencePiece de 8.192 tokens entrenado sobre 25 idiomas europeos, ampliado para cubrir bretón.

El ajuste fino se realizo sobre 208 horas de audio: 167 horas de radio bretón de cuatro emisoras, 29,2 horas de audio bretón con transcripcion humana (Gold) y 12 horas de radio francesa. Esta composicion explica el sesgo hacia dominio radiofonico y hacia el frances como idioma de code-switching. No se documentan en la informacion disponible detalles sobre el uso de RLHF, DPO ni sobre el numero total de tokens de audio vistos durante el ajuste. La innovacion practica del paquete es el empaquetado directo en `sherpa-onnx` con los cinco ficheros raiz (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt`, `config.json`) y sumas SHA-256 publicadas para verificacion de integridad.

## Capacidades

- Transcripcion de voz a texto en bretón con salida de texto plano.
- Soporte de code-switching bretón-frances dentro de la misma locucion (probado con 20 clips de radio, 11,66% WER).
- Decodificacion greedy sobre transducer TDT con `model_type="nemo_transducer"` en sherpa-onnx.
- Inferencia en CPU (18,8x tiempo real con 4 hilos) y en GPU (234,6x tiempo real en BF16 con NeMo).
- Cero bucles de repeticion en las pruebas declaradas (0 loops).
- Robustez frente a silencio y musica cuando se combina con VAD Silero (100% PASS, cero alucinaciones segun el autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de archivo radiofonico en bretón: el modelo esta entrenado sobre 167 horas de radio de cuatro emisoras, por lo que es adecuado para digitalizar y buscar en emisiones historicas de radios bretonas, con la salvedad de que el WER en Selaou Gold Radio es del 29,48%.
- Subtitulado de contenido audiovisual en bretón: al procesar audio a 16 kHz mono y devolver texto plano, se puede integrar en pipelines de subtitulado para plataformas de contenido regional, aceptando la tasa de error como limitacion.
- Integracion en aplicaciones moviles sin GPU: el paquete INT8 de 670,6 MB y el runtime sherpa-onnx permiten ejecutar la transcripcion en el propio dispositivo, util para apps de aprendizaje de bretón o de dictado offline.
- Procesamiento por lotes en servidores CPU: con 18,8x tiempo real en 4 hilos, un servidor sin GPU puede transcribir horas de audio en minutos, adecuado para archivos de radio o corpus linguisticos.
- Investigacion linguistica sobre bretón: permite generar transcripciones a gran escala de corpus orales para estudios de fonetica, lexico o variacion dialectal, siempre con revision humana dada la tasa de error.
- Deteccion de code-switching bretón-frances: el modelo maneja mezcla de idiomas en la misma locucion (11,66% WER en la prueba declarada), util para analisis sociolinguistico de emisiones bilingues.
- Filtrado previo con VAD en entornos ruidosos: combinado con Silero VAD, el autor reporta cero alucinaciones en silencio y musica, lo que permite usarlo como primer paso en pipelines de transcripcion de audio con pausas largas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre conjuntos de test estrictamente separados del entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER) | Public Gold Dev (WER) | Common Voice 22 Test (WER) | Bucles |
|---|---|---:|---:|---:|---:|---:|
| Komz Pro v2 (CPU INT8) | 670,6 MB | 18,8x RT CPU (4 hilos) | 29,48% | 56,32% | 45,12% | 0 |
| Komz Pro v2 (GPU BF16) | NeMo | 234,6x RT GPU | 26,60% | no disponible | no disponible | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% | 52,21% | 17,14% | 1 |

Pruebas adicionales declaradas: code-switching frances en 20 clips de radio con 11,66% WER; pruebas de silencio y musica con VAD Silero con 100% PASS y cero alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante INT8 (ejecuta en CPU). La variante BF16 en NeMo requiere GPU; el peso del modelo en BF16 ronda 1,25 GB, por lo que 2-4 GB de VRAM son suficientes para inferencia en precision completa.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la variante BF16 (RTX 3060, RTX 4090, A100, H100). La variante INT8 no necesita GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna con 4 GB o mas para BF16; la variante INT8 funciona en CPU y en dispositivos moviles.
- Opciones de despliegue: sherpa-onnx (CPU, movil, escritorio), ONNX Runtime, NeMo para la variante BF16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR transducer).
- Latencia y throughput: 18,8x tiempo real en CPU con 4 hilos (INT8); 234,6x tiempo real en GPU BF16 segun el autor. Para una hora de audio, la variante CPU tardaria aproximadamente 3,2 minutos y la GPU BF16 unos 15 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Komz Pro v2 | 627M | Audio 16 kHz mono | 29,48% (INT8) / 26,60% (BF16) | 45,12% | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (Whisper, ~1,6 GB) | Audio 16 kHz | 15,10% | 17,14% | no disponible en la informacion | Hugging Face, CTranslate2 |
| `Synapsr/komz-pro-v3` | 627M | Audio 16 kHz mono | ~24 pts (mejora de -5,49 pts sobre v2) | ~26 pts (mejora de -18,79 pts sobre v2) | no disponible en la informacion | Hugging Face |
| `Synapsr/komz-mini-v3` | no disponible (136,5 MB INT8) | Audio 16 kHz mono | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa muestra que Komz Pro v2 queda por detras de `bretagne-whisper-ct2` en los tres conjuntos de evaluacion, y que el propio autor recomienda `komz-pro-v3` como sustituto con mejoras sustanciales en Common Voice 22 (-18,79 puntos de WER).

## Limitaciones y advertencias

- Version legacy: la model card indica explicitamente que no es la ultima release y que se conserva por reproducibilidad; para produccion recomienda `komz-pro-v3` o `komz-mini-v3`.
- WER elevado: 29,48% en Selaou Gold Radio, 45,12% en Common Voice 22 y 56,32% en Public Gold Dev. El modelo no es adecuado para transcripcion automatica sin revision humana.
- Sesgo de dominio: entrenado sobre 167 horas de radio bretón de cuatro emisoras, por lo que el rendimiento fuera de dominio radiofonico puede degradarse notablemente.
- Cobertura limitada de variantes dialectales: no se documenta el equilibrio dialectal del corpus de entrenamiento.
- Riesgo de alucinacion: el autor reporta cero alucinaciones con VAD Silero en silencio y musica, pero sin VAD el comportamiento en audio no vocal no esta documentado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y conservar el aviso de licencia.
- Sin soporte de tool calling, agentes ni razonamiento: es exclusivamente un modelo ASR.
- Resultados no verificados: los benchmarks del model-index tienen `verified: false`, por lo que proceden del propio autor y no de una evaluacion independiente.
- Idioma: aunque la model card menciona soporte de frances, el entrenamiento en frances es de solo 12 horas de radio, por lo que el rendimiento en frances puro puede ser limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v2
- Catalogo Komz: https://komz.synapsr.io
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version sucesora Pro: https://huggingface.co/Synapsr/komz-pro-v3
- Version sucesora Mini: https://huggingface.co/Synapsr/komz-mini-v3
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Sumas SHA-256: https://huggingface.co/Synapsr/komz-pro-v2/resolve/main/sha256sums.txt
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
