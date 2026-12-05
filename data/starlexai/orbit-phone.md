# StarlexAI/orbit-phone

## Resumen

Orbit Phone v1 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Starlex AI, un laboratorio de IA fundacional. Se trata de un Conformer de 223 millones de parametros con cabeza CTC, entrenado desde cero (sin componentes preentrenados) y publicado bajo licencia Apache-2.0. Su relevancia radica en que alcanza un 2,60 % de tasa de error de palabra (WER) en LibriSpeech test-clean con decodificacion greedy y sin modelo de lenguaje, un resultado competitivo frente a modelos mucho mas grandes y ampliamente utilizados como Whisper.

El modelo cubre tres idiomas (ingles, aleman y frances) con un sesgo claro hacia el ingles (aproximadamente el 60 % de los datos de entrenamiento). Fue entrenado en unas 12 horas sobre 3 GPU, procesando alrededor de 230.000 horas de audio, lo que lo convierte en una prueba de concepto de entrenamiento eficiente mas que en un producto final. La version 1 no incluye mayusculas, puntuacion, marcas de tiempo ni identificacion de idioma.

La arquitectura combina convoluciones con strides para reducir la resolucion temporal, 16 bloques Conformer con atencion self-attention rotatoria (RoPE) y un vocabulario BPE propio de 1.024 piezas. Todo el codigo y los pesos necesarios para ejecutar el modelo estan incluidos en el repositorio, sin dependencias de checkpoints externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + transformer) con cabeza CTC |
| Parametros totales | 222.923.777 (223M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas fijas de 30 s de audio (audio mas largo se corta en ventanas de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en), aleman (de), frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un Conformer con entrada de audio a 16 kHz convertida en 128 caracteristicas log-mel a 100 Hz, normalizadas por enunciado. La parte convolucional aplica 3 convoluciones con stride que reducen la resolucion temporal 8 veces (hasta 12,5 Hz). Despues, 16 bloques Conformer con dimension 768, 12 cabezas de atencion, self-attention con RoPE, convolucion depthwise de kernel 31 y feed-forward tipo macaron. La salida es una cabeza CTC sobre un vocabulario BPE de 1.024 piezas, con CTC intermedio tras el bloque 8 durante el entrenamiento.

El entrenamiento se realizo desde pesos aleatorios sin componentes preentrenados, usando Muon (momentum ortogonalizado con Newton-Schulz) sobre las matrices 2D y AdamW en el resto, con warmup, fase constante y decaimiento lineal en el ultimo 30 % de un presupuesto de tiempo fijo. Se aplico SpecAugment, precision bf16 y 243.504 pasos. Los datos provienen de LibriSpeech (960 h), subconjuntos de MLS ingles y aleman, VoxPopuli ingles y aleman, y subconjuntos de YODAS-Granary en ingles, aleman y frances, con una mezcla aproximada de 60 % ingles, 30 % aleman y 10 % frances. Una innovacion destacable es el uso de formas de batch fijas: el audio se ordena en 23 buckets de longitud con aproximadamente una hora de audio por paso, lo que acelero el entrenamiento unas 50 veces en su hardware (de 353x a 19.000x tiempo real).

## Capacidades

- Reconocimiento de voz a texto en ingles, aleman y frances.
- Transcripcion de audio de 16 kHz con normalizacion por enunciado.
- Decodificacion CTC greedy sin modelo de lenguaje externo.
- Manejo de audio de hasta 30 s por ventana; audios mas largos se segmentan en ventanas fijas de 30 s.
- Vocabulario BPE propio de 1.024 piezas, sin dependencia de tokenizadores externos.
- Inferencia autocontenida: el repositorio incluye codigo y pesos, sin descargas adicionales.
- No soporta tool calling, function calling, agentes, vision ni audio de salida.
- No incluye identificacion de idioma, mayusculas, puntuacion ni marcas de tiempo en la version 1.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo procesa audio de hasta 30 s por ventana y puede encadenarse para grabaciones mas largas, con buena precision en habla limpia (2,60 % WER en test-clean).
- Subtitulado automatico de contenido en aleman: con un 7,62 % WER en MLS German y 10,27 % en VoxPopuli German, es adecuado para generar subtitulos en bruto que luego se revisan manualmente.
- Preprocesamiento de corpus de voz para investigacion: al ser Apache-2.0 y autocontenido, permite transcribir grandes volumenes de audio en ingles y aleman para construir datasets de texto.
- Prototipado rapido de asistentes de voz: su tamano de 223M y su inferencia ligera permiten desplegarlo en entornos con recursos limitados para validar flujos de voz a texto.
- Analisis de llamadas de atencion al cliente en ingles: la transcripcion sin puntuacion es suficiente para busqueda por palabras clave y analisis de sentimiento posterior.
- Evaluacion comparativa de arquitecturas ASR: sirve como linea base reproducible (codigo y pesos incluidos) para experimentos academicos sobre Conformer y CTC.
- Transcripcion de audio en frances en entornos controlados: con el 10 % de datos de entrenamiento en frances, es util para pruebas exploratorias, no para produccion critica.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, menor es mejor), decodificacion CTC greedy, sin modelo de lenguaje, texto normalizado (minusculas, sin puntuacion). Las cifras de Whisper son resultados publicados por OpenAI y sirven de orientacion, no como comparacion directa, ya que Orbit Phone vio datos de entrenamiento de LibriSpeech y Whisper se evalua zero-shot. Los clips de mas de 30 s se omitieron en la evaluacion.

| Conjunto de test | Orbit Phone | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|
| LibriSpeech test-clean (2.611 enunciados) | 2,60 % | 3,4 % | 5,0 % |
| LibriSpeech test-other (2.932 enunciados) | 6,35 % | 7,6 % | 12,4 % |
| MLS English test (3.769 enunciados) | 9,45 % | no disponible | no disponible |
| VoxPopuli English test (1.830 enunciados) | 7,38 % | no disponible | no disponible |
| MLS German test (3.394 enunciados) | 7,62 % | no disponible | no disponible |
| VoxPopuli German test (1.957 enunciados) | 10,27 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32/bf16 para los 223M de parametros, mas el buffer de activaciones para ventanas de 30 s; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El entrenamiento se realizo en 3 GPU (modelo no especificado).
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el repositorio incluye codigo Python propio (`orbit_phone.py`) que depende de torch, safetensors, tokenizers, soundfile y numpy. No se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput estimados: no disponible de forma oficial; el entrenamiento alcanzo 19.000x tiempo real con formas fijas, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orbit Phone v1 | 223M | en, de, fr | 2,60 % | Apache-2.0 | Hugging Face, pesos safetensors |
| Whisper small (OpenAI) | 244M | multilingue (99 idiomas) | 3,4 % | MIT | Hugging Face, multiples formatos |
| Whisper base (OpenAI) | 74M | multilingue (99 idiomas) | 5,0 % | MIT | Hugging Face, multiples formatos |

Orbit Phone supera a Whisper small y base en LibriSpeech test-clean y test-other, pero la comparacion no es directa: Orbit Phone entreno con LibriSpeech mientras Whisper se evalua zero-shot. Ademas, Whisper cubre 99 idiomas, incluye puntuacion y marcas de tiempo, y tiene un ecosistema de despliegue mucho mas amplio (incluidos formatos GGUF y integraciones con llama.cpp y otras herramientas). Orbit Phone se limita a tres idiomas y no ofrece esas funciones en su version 1.

## Limitaciones y advertencias

- Prueba de concepto tras una noche de entrenamiento; no apta para transcripcion legal o de seguridad critica.
- No genera mayusculas, puntuacion, marcas de tiempo ni identificacion de idioma en la version 1.
- Rendimiento mas debil en nombres poco frecuentes y terminaciones de palabras en aleman.
- Sin modelo de lenguaje en la decodificacion, lo que limita la correccion de errores contextuales.
- El audio de mas de 30 s se corta en ventanas fijas de 30 s, con posible perdida de palabras en los cortes.
- Sesgo hacia el ingles (60 % de los datos); el frances solo representa el 10 %, por lo que su calidad es inferior.
- Riesgo de alucinacion inherente a los sistemas ASR en audio ruidoso o con acentos no representados en el entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias licencias (LibriSpeech CC-BY-4.0, MLS CC-BY-4.0, VoxPopuli CC0, YODAS-Granary CC-BY-3.0), lo que conviene revisar para atribucion.
- No se han publicado evaluaciones de sesgo demografico ni de robustez ante ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarlexAI/orbit-phone
- Orbit-Nano-Compliance-E2B: https://huggingface.co/StarlexAI/Orbit-Nano-Compliance-E2B
- Orbit-Nano-Compliance-E2B-GGUF: https://huggingface.co/StarlexAI/Orbit-Nano-Compliance-E2B-GGUF
- Orbit-Vision: https://huggingface.co/StarlexAI/orbit-vision
- Orbit-Image: https://huggingface.co/StarlexAI/orbit-image
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset MLS English: https://huggingface.co/datasets/parler-tts/mls_eng
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
