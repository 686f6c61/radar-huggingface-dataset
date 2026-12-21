# Petrouil/cohere-transcribe-2.0-nano-greek

## Resumen

Cohere Transcribe 2.0 Nano — Greek Enhanced es un ajuste fino (finetune) del modelo CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario Petrouil. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado a la transcripción, con especial énfasis en la mejora del rendimiento en griego moderno sin degradar de forma significativa el resto de idiomas soportados. El modelo conserva la arquitectura original de codificador-decodificador FastConformer con aproximadamente 456 millones de parámetros.

El modelo mantiene el inventario multilingüe de 14 idiomas del modelo base (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), la selección automática de idioma y la capacidad de generar marcas de tiempo a nivel de palabra. Se distribuye en formato Transformers estándar (safetensors) junto con grafos ONNX cuantizados en INT4 para inferencia en CPU, lo que lo hace adecuado para despliegues en entornos con recursos limitados.

La relevancia de esta versión radica en que ofrece una alternativa práctica para transcripción en griego con una licencia permisiva (Apache 2.0) y con resultados de WER medidos en varios conjuntos de evaluación griegos (STOMA, VoxForge, Common Voice 17 y FLEURS), además de mantener el rendimiento en inglés medido sobre LibriSpeech.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (Cohere ASR v2) |
| Parámetros totales | 455.985.527 (~456 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (almacenamiento), FP32 (ejecución), ONNX INT4 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer encoder-decoder propia de la familia Cohere Transcribe 2.0 Nano, con aproximadamente 456 millones de parámetros. El codificador FastConformer procesa la señal de audio y el decodificador genera la transcripción. El modelo base fue desarrollado por CohereLabs y este ajuste fino fue realizado por Petrouil para mejorar el reconocimiento del griego.

Los datos de entrenamiento del ajuste fino incluyen los conjuntos de datos STOMA (aangelakis/STOMA), Google FLEURS, Mozilla Common Voice 17.0 y OpenSLR LibriSpeech ASR, según los metadatos del repositorio. No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset de ajuste ni sobre el uso de técnicas de optimización como RLHF o DPO. El modelo conserva la selección automática de idioma y el soporte de marcas de tiempo a nivel de palabra del modelo base.

Una innovación destacable es la inclusión de grafos ONNX cuantizados en INT4 para inferencia en CPU, lo que reduce los requisitos de memoria y permite ejecutar el modelo en hardware sin GPU. El repositorio incluye además un toolkit opcional (`cohere_nano_asr` 1.2.0) con backends explícitos, transcripción por lotes, vocabulario contextual, segmentación VAD para audio largo y diagnóstico offline.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas, con énfasis en griego.
- Selección automática de idioma.
- Modos de transcripción limpia y verbatim.
- Marcas de tiempo a nivel de palabra (requiere torchaudio).
- Inferencia en CPU y GPU desde la misma familia de modelos.
- Cuantización INT4 mediante grafos ONNX para despliegue en CPU.
- Toolkit opcional con transcripción por lotes, vocabulario contextual y segmentación VAD para audio de larga duración.
- Interfaz estándar de Transformers sin necesidad del toolkit opcional.

## Casos de uso

- Transcripción de audio en griego para atención al cliente: el modelo puede transcribir conversaciones telefónicas o grabaciones de soporte en griego con un WER medido de 5,43 en STOMA, lo que lo hace adecuado para sistemas de análisis de calidad y generación de actas.
- Subtitulado y generación de transcripciones con marcas de tiempo: la capacidad de generar timestamps a nivel de palabra permite alinear texto y audio para subtítulos o búsqueda dentro de grabaciones.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: los grafos ONNX INT4 permiten ejecutar la transcripción en CPU, reduciendo costes de infraestructura en entornos de volumen medio.
- Análisis de llamadas y reuniones multilingües: con 14 idiomas y selección automática de idioma, el modelo puede procesar grabaciones que mezclan idiomas sin configuración manual.
- Integración en pipelines de accesibilidad: transcripción de contenido audiovisual para generar subtítulos en griego y otros idiomas europeos con licencia Apache 2.0, sin restricciones de uso comercial.
- Evaluación comparativa de ASR en griego: los resultados publicados en STOMA, VoxForge, Common Voice 17 y FLEURS permiten usar el modelo como referencia en estudios de reconocimiento de voz en griego.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Métrica | Valor | Detalles |
|---|---|---|---|
| STOMA Greek test | WER | 5,43 | 1.478 enunciados; hablantes in-domain |
| VoxForge Greek test | WER | 9,99 | 674 enunciados |
| Common Voice 17 Greek | WER | 10,77 | 1.701 enunciados |
| FLEURS Greek | WER | 7,56 | 650 enunciados |
| LibriSpeech test-clean | WER | 2,37 | 2.620 enunciados |
| LibriSpeech test-other | WER | 4,41 | 2.939 enunciados |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~456 M de parámetros en FP16 el peso ocupa aproximadamente 873 MiB (915.556.427 bytes según la model card).
- GPU recomendadas: no disponible; el modelo soporta ejecución en CPU y GPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (~456 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers estándar, ONNX Runtime (grafos INT4 para CPU), toolkit `cohere_nano_asr` 1.2.0 con CLI y backends explícitos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano — Greek Enhanced | ~456 M | no disponible | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~456 M | no disponible | no disponible | Hugging Face |
| Whisper (variantes) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El rendimiento en griego varía notablemente según el dominio: WER de 5,43 en STOMA frente a 10,77 en Common Voice 17.
- No se dispone de información sobre sesgos conocidos ni sobre el riesgo de alucinación en transcripciones.
- La longitud de contexto no está documentada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- El modelo está orientado a transcripción; no se documentan capacidades de visión, audio más allá de ASR ni razonamiento multi-paso.
- La versión 1.1.0 es byte-idéntica a la 1.0.0 en pesos y grafos; los cambios se limitan a benchmarks y toolkit.

## Enlaces

- Hugging Face: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de investigación: https://github.com/PetrouilFan/cohere-nano-quantization-research
- Preprint académico: https://github.com/PetrouilFan/cohere-nano-quantization-research/releases/download/v1.3.1/cohere_nano_preprint.pdf
- Material suplementario: https://github.com/PetrouilFan/cohere-nano-quantization-research/releases/download/v1.3.1/cohere_nano_supplementary.pdf
- Informe técnico: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.3.1/paper/technical_report.pdf
- Artículo de ingeniería: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.3.1/docs/ENGINEERING_ARTICLE.md
- CHANGELOG: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek/blob/main/CHANGELOG.md
