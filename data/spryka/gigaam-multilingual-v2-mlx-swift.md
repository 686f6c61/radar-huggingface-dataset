# spryka/gigaam-multilingual-v2-mlx-swift

## Resumen

GigaAM Multilingual-v2 MLX Swift es una exportación del modelo de reconocimiento automático del habla (ASR) GigaAM-Multilingual-v2, desarrollado originalmente por el equipo GigaAM de ai-sage, adaptada para su ejecución nativa en Apple Silicon mediante MLX y MLX Swift. La conversión corre a cargo de spryka (con port de pesos de Alex Yakovlev) y empaqueta el modelo en tres grafos MLX (`encoder.mlxfn`, `predictor.mlxfn`, `score.mlxfn`) más un fichero de estado inicial, listos para importar en aplicaciones Swift sin dependencias de Python en tiempo de ejecución.

El modelo resuelve transcripción de voz offline en dispositivos Apple. Emplea una arquitectura híbrida: un encoder Zapformer en FP16, condicionamiento de idioma en FP32 y un decoder RNN-T (transducer) en FP32. El paquete completo ocupa 1,56 GB y está pensado para audio mono a 16 kHz, con una pista de idioma fija `ru-en` y una cabeza `e2e` que devuelve texto formateado.

Es relevante para desarrolladores que necesitan ASR local, sin conexión y con baja latencia en macOS e iOS, evitando enviar audio a servicios en la nube. La licencia MIT del port facilita la integración comercial, aunque el modelo base arrastra su propia licencia GigaAM que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer + decoder RNN-T (transducer); export MLX con grafos separados encoder/predictor/score |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija: 400.000 muestras a 16 kHz, ~25 s por ventana) |
| Tipos de cuantizacion | FP16 (encoder) y FP32 (decoder y condicionamiento de idioma); sin cuantizacion de 8/4 bits en esta exportacion |
| Idiomas soportados | ru, en (pista de idioma fija `ru-en`) |
| Licencia | MIT (port); modelo base bajo licencia GigaAM |
| Formato de pesos | `.mlxfn` (grafos MLX) + `initial.safetensors` + `config.json` + `SHA256SUMS` |
| Tamano del repo | 1,6 GB |
| Entrada de audio | mono, 16 kHz, Float32, relleno a 400.000 muestras |
| Runtime probado | MLX Swift 0.32.3 (export con mlx 0.32.2) |
| Descargas | 66 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

La exportacion conserva la arquitectura del modelo base GigaAM-Multilingual-v2: un encoder tipo Zapformer (variante de conformer orientada a ASR) que procesa características mel y produce frames proyectados, seguido de un decoder RNN-T que combina un predictor recurrente (con estados `h` y `c`) y un módulo de scoring que selecciona el mejor token por frame. El condicionamiento de idioma se mantiene en FP32 para preservar precisión, mientras que el encoder se exporta en FP16 para reducir tamaño y acelerar la inferencia en Apple Silicon.

La exportacion divide el modelo en tres grafos independientes: `encoder.mlxfn` recibe audio y devuelve frames proyectados junto con la longitud válida; `predictor.mlxfn` actualiza el estado recurrente a partir de un token; `score.mlxfn` puntúa 32 frames codificados contra la predicción. El estado del predictor debe reiniciarse desde `initial.safetensors` en cada ventana. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) offline para ruso e inglés con pista de idioma fija `ru-en`.
- Transcripción con cabeza `e2e` que devuelve texto formateado (puntuación y mayúsculas gestionadas por el modelo).
- Procesamiento por ventanas de audio de hasta 400.000 muestras (~25 s a 16 kHz) con reinicio de estado entre ventanas.
- Inferencia nativa en Apple Silicon mediante MLX Swift, sin Python en runtime.
- Ejecución local sin conexión, apta para privacidad de datos de audio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones en macOS: integración en una app Swift que capture audio del micrófono, lo remuestree a 16 kHz mono y lo procese por ventanas de ~25 s reiniciando el estado del predictor entre ventanas.
- Subtitulado local de vídeo en ruso e inglés: el modelo transcribe pistas de audio sin enviar contenido a la nube, útil para editores de vídeo en Apple Silicon.
- Dictado por voz en aplicaciones iOS/macOS: la inferencia MLX Swift permite dictado offline con baja dependencia de red, adecuado para entornos con conectividad limitada.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones para generar índices de texto consultables, aprovechando la ejecución local para cumplir requisitos de privacidad.
- Asistentes de voz embebidos: transcripción previa a un pipeline de NLU en aplicaciones de escritorio, evitando latencia de red y costes por API.
- Cumplimiento y auditoría: transcripción de llamadas o reuniones en entornos regulados donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el paquete ocupa 1,56 GB; se recomienda al menos 2-3 GB de memoria unificada libre para cargar los tres grafos y operar con audio de entrada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni CPU x86.
- Cabe en equipos consumer Apple Silicon con 8 GB o más de memoria unificada.
- Despliegue: MLX Swift (probado con 0.32.3) mediante `importFunction` de los tres grafos; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato `.mlxfn`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| GigaAM Multilingual-v2 MLX Swift (este) | no disponible | ru, en | `.mlxfn` + safetensors | MIT (port) / GigaAM (base) | Apple Silicon (MLX) |
| Whisper large-v3 | ~1.550 M | multilingue (~99) | safetensors, GGUF, etc. | MIT | multiplataforma |
| Parakeet / NeMo Conformer ASR | variable | segun checkpoint | NeMo, ONNX | segun checkpoint | GPU NVIDIA, CPU |
| GigaAM-Multilingual-v2 original (ai-sage) | no disponible | ru, en | safetensors | GigaAM | PyTorch |

La comparativa con Whisper y Parakeet es orientativa: no se dispone de resultados de benchmarks de este port que permitan una comparación cuantitativa de WER. La ventaja principal del port es la ejecución nativa en Apple Silicon con MLX Swift; su limitación es el menor ecosistema de despliegue frente a Whisper.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés con pista de idioma fija `ru-en`; no admite selección dinámica de idioma ni otros idiomas.
- Ventana de audio fija de 400.000 muestras (~25 s); audios más largos requieren segmentación y reinicio del estado del predictor, con riesgo de cortes en fronteras de ventana.
- Solo Apple Silicon: no ejecutable en GPU NVIDIA, CPU x86 ni entornos servidor convencionales.
- La exportación usa FP16 en el encoder y FP32 en decoder; no hay versiones cuantizadas a 8 o 4 bits, por lo que no se reduce más el uso de memoria.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, inherente a los sistemas ASR.
- Sesgos lingüísticos y de dominio no documentados en la información disponible.
- Licencia del port MIT, pero el modelo base se rige por la licencia GigaAM; es necesario revisar `Giga-LICENSE` antes de uso comercial.
- Solo 66 descargas y 0 likes: ecosistema reducido y poca validación comunitaria.
- Dependencia de una versión concreta de MLX Swift (0.32.3); cambios de API pueden romper la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spryka/gigaam-multilingual-v2-mlx-swift
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio del port MLX: https://github.com/aystream/gigaam-mlx
- Pesos MLX de origen: https://huggingface.co/aystream/GigaAM-Multilingual-v2-mlx
- Perfil de Alex Yakovlev: https://github.com/aystream
- Licencia GigaAM: fichero `Giga-LICENSE` en el repositorio
- Licencia del port MLX: fichero `MLX-port-LICENSE` en el repositorio
