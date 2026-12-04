# Reza2kn/Shenava-Rizeh-v1.5-ONNX-fp16

## Resumen

Shenava Rizeh v1.5 ONNX fp16 es la exportación a formato ONNX en precisión media (fp16) del modelo de reconocimiento automático del habla Shenava Rizeh v1.5, desarrollado por Reza2kn. Se trata de un transductor Zipformer2 RNN-T de aproximadamente 60 millones de parámetros, entrenado para transcribir audio en persa (farsi) e inglés. Esta variante está empaquetada específicamente para el motor sherpa-onnx, lo que permite ejecutarla como transductor offline (no streaming) en Android, iOS, macOS, Windows, Linux y WebAssembly.

El modelo resuelve el problema de la transcripción de voz en persa, un idioma con relativamente pocos recursos ASR de calidad en el ecosistema abierto, añadiendo capacidad para inglés en un único modelo compartido. La relevancia de esta ficha concreta radica en su formato: al estar exportado a ONNX fp16 y seguir la interfaz estándar de sherpa-onnx (encoder, decoder y joiner separados más un fichero de tokens), se puede desplegar en dispositivos de borde y en runtimes con soporte fp16 (GPU, Apple Neural Engine) sin necesidad de infraestructura Python pesada.

La arquitectura es un transductor Zipformer2 con vector de idioma persa integrado en el encoder, vocabulario compartido de 2.080 tokens y pesos en fp16 con entradas y salidas en fp32. La licencia es GPL-3.0-or-later, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer2 RNN-T (encoder + decoder + joiner) |
| Parametros totales | ~60 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo offline; procesa el clip completo) |
| Tipos de cuantizacion | fp16 (esta variante); existe variante int8 en el ecosistema sherpa-onnx |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX fp16 (encoder.fp16.onnx 119 MB, decoder.fp16.onnx 4,8 MB, joiner.fp16.onnx 2,1 MB) + tokens.txt (2.080 tokens) |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 RNN-T, una arquitectura de reconocimiento de voz end-to-end que combina un encoder convolucional/atención tipo Zipformer con un decoder predictivo y un joiner que produce la distribución sobre tokens. El vector de idioma para persa está incorporado directamente en el encoder, de modo que no es necesario pasarlo en tiempo de inferencia. Esta exportación concreta divide el modelo en tres grafos ONNX independientes (encoder, decoder y joiner) que sherpa-onnx carga directamente, con pesos en fp16 pero entradas y salidas en fp32 para maximizar compatibilidad.

El modelo base Shenava Rizeh v1.5 fue entrenado principalmente con datos de YODAS v3 (CC BY 3.0), un corpus multilingüe de audio con transcripciones, y el motor de referencia es tinyasr (dkaraush/tinyasr). El código de exportación sigue la plantilla `export-onnx.py` de icefall. No se detalla en la información disponible el número exacto de horas de audio, la composición precisa del dataset por idioma ni si hubo etapas de ajuste fino con RLHF o similares; esos datos no están publicados en la model card.

## Capacidades

- Reconocimiento automático del habla offline (transcripción de clips completos) en persa e inglés.
- Modelo único con vocabulario compartido para ambos idiomas (2.080 tokens).
- Vector de idioma persa integrado en el encoder, sin necesidad de configuración externa.
- Decodificación con `modified_beam_search` (beam 4 en los ejemplos de la model card).
- Ejecución multiplataforma vía sherpa-onnx: Android, iOS, macOS, Windows, Linux y WebAssembly.
- Compatible con runtimes fp16 (GPU, Apple Neural Engine) gracias a los pesos en fp16.
- No soporta streaming (es un transductor offline); no se documentan capacidades de diarización, puntuación ni timestamps.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles persas: el modelo cabe en el repositorio de 0,1 GB y se ejecuta en Android e iOS mediante sherpa-onnx, permitiendo transcribir grabaciones localmente sin enviar audio a la nube.
- Subtitulado de vídeos y pódcasts en persa: al procesar clips completos de forma offline, se puede usar en pipelines por lotes que generan subtítulos para contenido en farsi, con la ventaja de que el modelo también reconoce términos en inglés presentes en el audio.
- Asistentes de voz integrados en aplicaciones de escritorio: la exportación ONNX permite incrustar el reconocedor en apps Windows, macOS y Linux sin dependencias de Python, usando la API de sherpa-onnx.
- Aplicaciones web de transcripción en el navegador: la compatibilidad con WebAssembly permite ejecutar el modelo en el cliente, útil para herramientas de dictado o búsqueda por voz en webs en persa.
- Procesamiento por lotes de archivos de audio en servidores: con sherpa-onnx y beam search se pueden transcribir grandes volúmenes de audio en farsi e inglés en infraestructura Linux, con throughput razonable dado el tamaño de 60 M de parámetros.
- Investigación y evaluación de ASR en persa: sirve como línea base reproducible para comparar con otros sistemas, ya que la model card documenta la paridad con el motor tinyasr y con la variante fp32 (TT 4,309 frente a 4,352 y 4,373).
- Integración en dispositivos de borde sin GPU: el tamaño reducido y el formato ONNX permiten ejecutarlo en Raspberry Pi o dispositivos embebidos con sherpa-onnx, aunque la latencia no está documentada.

## Benchmarks y rendimiento

La model card reporta resultados de paridad sobre la mitad de tuning del benchmark PersianASR Triple Threat (TT oficial, sin modelo de lenguaje, beam 4):

| Motor / variante | TT (menor es mejor) |
|---|---|
| tinyasr engine | 4,309 |
| sherpa-onnx fp32 | 4,352 |
| sherpa-onnx int8 | 4,373 |
| tinyasr con LM persa en beam (referencia completa) | 3,79 |

La model card indica además que la salida fp16 coincide con fp32 en 593 de 600 clips de prueba. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~126 MB de pesos en fp16 el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte fp16 (por ejemplo RTX 4090, A100, H100) para aprovechar los pesos fp16; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: sherpa-onnx (principal, con API para Python, C++, Android, iOS, etc.), y runtimes ONNX genéricos; no se documenta soporte nativo en vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shenava Rizeh v1.5 ONNX fp16 | ~60 M | fa, en | ONNX fp16 | GPL-3.0-or-later | Esta ficha; offline, sherpa-onnx |
| Shenava Rizeh v1.5 (base) | ~60 M | fa, en | No disponible | GPL-3.0-or-later | Motor tinyasr, con LM persa en beam (TT 3,79) |
| Whisper (variantes pequenas) | 39 M – 244 M | Multilingue (incluye fa) | safetensors, GGUF, ONNX | MIT | Referencia generalista; rendimiento en persa no comparado en la información disponible |
| Modelos ASR persa de ESPnet/YODAS | No disponible | fa | No disponible | Variable | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparativas directas con otros modelos ASR en persa más allá de las variantes del propio Shenava Rizeh.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: el uso en productos propietarios o servicios cerrados puede exigir liberar el código que lo integra; revisar implicaciones legales antes de producción.
- Es un modelo offline (no streaming): no apto para transcripción en tiempo real continua sin segmentación previa.
- Solo cubre persa e inglés; otros idiomas no están soportados.
- El rendimiento en persa es inferior al de la variante con modelo de lenguaje en beam del motor tinyasr (TT 3,79 frente a 4,309–4,373), por lo que para máxima precisión conviene usar el build principal.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o vocabulario técnico; no se documentan evaluaciones de robustez.
- Sesgos: no se documentan análisis de sesgo por género, dialecto o edad; el corpus YODAS puede no representar toda la variabilidad del persa.
- La decodificación con sherpa-onnx procesa el clip completo, lo que puede afectar a la precisión en audios muy largos frente a la segmentación por VAD de tinyasr.
- No se documentan soporte de puntuación, mayúsculas, timestamps ni diarización.

## Enlaces

- Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-ONNX-fp16
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- tinyasr: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- icefall (export-onnx.py): https://github.com/k2-fsa/icefall
