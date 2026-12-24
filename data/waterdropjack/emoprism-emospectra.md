# WaterDropjack/EmoPrism-EmoSpectra

## Resumen
EmoPrism-EmoSpectra es un modelo de lenguaje-audio orientado a reconocimiento de emociones en habla, estimación de intensidad emocional, generación de descripciones emocionales (captioning) y similitud emocional, desarrollado por WaterDropjack y publicado en Hugging Face bajo licencia Apache 2.0. El pipeline declarado es `automatic-speech-recognition`, con soporte para inglés y chino, y está pensado para tareas de análisis afectivo sobre audio en tiempo real o por lotes.

El modelo se construye sobre una combinación de pesos de la familia Qwen3: `Qwen/Qwen3-4B-Instruct-2507`, `Qwen/Qwen3-Omni-30B-A3B-Instruct`, `Qwen/Qwen3-ASR-0.6B` y `Qwen/Qwen3-1.7B`. El repositorio ocupa 15,1 GB y requiere acceso restringido (gated) tras aceptar las condiciones en Hugging Face. Los parámetros totales, la arquitectura exacta y los detalles de entrenamiento no están disponibles en la información proporcionada.

Su relevancia radica en que cubre varias tareas afectivas sobre audio (emoción, intensidad, captioning y similitud) en un único paquete multimodal, lo que facilita integrarlo en pipelines de análisis de voz sin orquestar varios modelos especializados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Audio-language model basado en la familia Qwen3 (detalle exacto no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

## Arquitectura y entrenamiento
El modelo se presenta como un audio-language model con cabeza de reconocimiento de emociones en habla, construir sobre componentes de la familia Qwen3: un backbone instruct (`Qwen3-4B-Instruct-2507`), un modelo omni/multimodal (`Qwen3-Omni-30B-A3B-Instruct`), un modelo específico de reconocimiento de habla (`Qwen3-ASR-0.6B`) y un modelo pequeño (`Qwen3-1.7B`). El repositorio incluye código personalizado (`custom_code`), lo que indica que la arquitectura requiere implementación propia más allá de las clases estándar de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni técnicas de decodificación específicas. Tampoco se documentan innovaciones técnicas concretas en el material disponible.

## Capacidades
- Reconocimiento de emociones en habla (speech emotion recognition) a partir de audio.
- Estimación de intensidad emocional (emotion intensity).
- Generación de descripciones emocionales del audio (speech emotion captioning).
- Cálculo de similitud emocional entre muestras de habla.
- Reconocimiento automático de habla (ASR) como pipeline declarado.
- Modelo de lenguaje-audio (audio-language model) con soporte para procesamiento conjunto de audio y texto.
- Soporte multilingüe en inglés y chino.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso
- Análisis de atención al cliente: procesar grabaciones de llamadas para detectar cambios emocionales, intensidad y descripciones del estado afectivo del cliente, usando el modelo como entrada en un sistema de QA.
- Moderación de contenido en audio: identificar emociones hostiles o elevadas en clips de audio en plataformas de UGC, combinando la puntuación de emoción y la intensidad para priorizar revisiones.
- Sistemas de agentes de voz: incorporar etiquetas emocionales del interlocutor al bucle de conversación para que el agente adapte su tono o derive a un operador humano cuando la intensidad emocional supera un umbral.
- Investigación en lingüística afectiva: calcular similitud emocional entre muestras de habla para estudiar variación prosódica o construir corpus etiquetados.
- Búsqueda semántica de audio: generar descripciones emocionales del habla y almacenarlas como embeddings o texto para recuperar clips por estado de ánimo.
- Transcripción con metadatos afectivos: usar la salida ASR junto con la etiqueta emocional para enriquecer transcripciones en archivos de medios o subtitulado.
- Evaluación de calidad en centros de contacto: medir de forma automática la intensidad emocional de conversaciones por agente para planes de formación.
- Análisis de contenidos multimedia en streaming: procesar segmentos cortos de audio para detectar escaladas emocionales en emisiones en directo o podcasts.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 15,1 GB en disco, lo que da una cota inferior para el almacenamiento y una indicación de los pesos que hay que cargar.
- VRAM estimada: no disponible en la información proporcionada. Dependerá en gran medida de los componentes Qwen3 cargados (hasta 30B-A3B omni y 4B instruct).
- GPU recomendadas: no disponibles; por el tamaño del repositorio y los modelos base implicados, se requiere al menos una GPU con varias decenas de GB de VRAM si se carga el componente 30B-A3B, o una GPU consumer de gama alta si se aísla un componente más pequeño.
- Encaje en GPU consumer: no confirmado; el componente `Qwen3-Omni-30B-A3B-Instruct` no cabe en GPUs de consumo típicas (24 GB) sin cuantización agresiva.
- Opciones de despliegue: Hugging Face Endpoints (`endpoints_compatible`), `transformers` con `custom_code`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se identifican en la información proporcionada modelos comparables de la misma categoría con datos suficientes para una tabla comparativa fiable. Alternativas como modelos especializados de reconocimiento de emociones en habla (por ejemplo, variantes Wav2Vec2 o HuBERT afinadas) no se han contrastado en esta ficha por falta de datos.

## Limitaciones y advertencias
- El acceso es restringido (gated): hay que aceptar las condiciones en Hugging Face para descargar los pesos, lo que puede dificultar su uso en pipelines automatizados.
- Solo cubre inglés y chino; el rendimiento en otros idiomas no está documentado.
- No se han publicado benchmarks ni métricas de evaluación, por lo que el rendimiento real y la fiabilidad de las etiquetas emocionales no se pueden verificar.
- La salida de emoción e intensidad depende del modelo base subyacente y puede contener errores o alucinaciones en descripciones generadas.
- No hay documentación sobre sesgos demográficos, culturales o de género en la detección emocional.
- El tamaño del repositorio (15,1 GB) y la mezcla de varios backbones Qwen3 complican el despliegue y la elección de qué componente cargar.
- Compatibilidad con herramientas de inferencia estándar (vLLM, llama.cpp, Ollama) no está confirmada y el uso de `custom_code` limita la portabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaterDropjack/EmoPrism-EmoSpectra
- Modelos base referenciados:
  - https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
  - https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
  - https://huggingface.co/Qwen/Qwen3-ASR-0.6B
  - https://huggingface.co/Qwen/Qwen3-1.7B
