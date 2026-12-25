# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b es un modelo omnimodal desarrollado por Kakao que comprende texto, imagen y audio y responde siempre en texto. Forma parte de la serie Kanana-2-o y se construye sobre el LLM kanana-2-1.3b-instruct (1,29B parámetros) al que se le añaden un encoder de visión tiny (98,7M), un encoder de audio tiny (122M) y sus respectivos proyectores, hasta alcanzar unos 1,53B parámetros totales. El modelo está orientado a coreano e inglés.

La versión publicada en este repositorio, Xylolabs/kanana-2-o-1.3b-GGUF, es una cuantización GGUF de solo texto del modelo base, calibrada con una importance matrix bilingüe (coreano, inglés y código) para su uso en llama.cpp estándar. La model card advierte de que se trata de una versión text-only: los encoders de visión y audio del modelo original no forman parte de esta cuantización.

Es relevante ahora porque ofrece capacidades de reconocimiento de voz con streaming, transcripción multi-hablante (hasta 7 hablantes y 20 minutos), traducción coreano-inglés en tiempo real y tool calling desde peticiones habladas o escritas en un tamaño de 1,3B parámetros que puede ejecutarse en hardware de consumo cuando se cuantiza. La cuantización GGUF permite desplegarlo con llama.cpp a partir de 0,64 GB (IQ2_M) hasta 1,55 GB (Q8_0), lo que facilita su integración local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + encoders tiny de vision y audio con proyectores) en el modelo base; la cuantizacion GGUF es solo texto |
| Parametros totales | 1.455.663.936 (metadatos del Hub); ~1,53B en el modelo base incluyendo encoders (LLM 1,29B, vision 98,7M, audio 122M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, licencia "other") |
| Formato de pesos | GGUF (calibrado con imatrix bilingue ko/en/codigo) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b combina el LLM kanana-2-1.3b-instruct con dos encoders específicos: kanana-2-vision-encoder-tiny, un merger de patches 2×2 basado en MLP de 6,8M parámetros, y kanana-2-audio-encoder-tiny con un proyector de audio de tipo 1-D C-Abstra (dato truncado en la información disponible). El modelo completo entiende texto, imagen y audio en una misma petición y responde en texto. No se dispone de detalles sobre datos de entrenamiento, número de tokens, composición del dataset o fases de RLHF/DPO en la información proporcionada.

La cuantización GGUF de Xylolabs se ha calibrado con una importance matrix bilingüe que cubre coreano, inglés y código, y se ha medido frente al BF16 de referencia (kanana-2-o-1.3b-BF16.gguf) sobre WikiText-2 (80×512), Chat (33×512) y un conjunto held-out bilingüe coreano/inglés/código (39×512). Los resultados muestran degradación progresiva de la fidelidad al reducir bits por peso: Q8_0 mantiene un 98,08% de top-1 en WikiText-2, Q4_K_M baja al 89,98% y IQ2_M se sitúa en el 66,42%; las cuantizaciones por debajo de 4,5 bits por peso están etiquetadas como recomendadas solo para entornos con memoria limitada.

## Capacidades

- Generación de texto y chat conversacional en coreano e inglés.
- Comprensión de imágenes y documentos (en el modelo base; no en esta cuantización text-only).
- Reconocimiento de voz con streaming y transcripción en bloques de texto para subtítulos de baja latencia.
- Transcripción multi-hablante de conversaciones de hasta 7 hablantes y 20 minutos, con etiquetas de hablante y marcas de tiempo.
- Traducción en streaming entre coreano e inglés mientras llega el audio.
- Preguntas y respuestas habladas (spoken question answering) sobre audio y combinación de modalidades en una misma petición.
- Tool calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Soporte de plantilla de chat Jinja (`--jinja`) en llama.cpp y compatibilidad con endpoints.

## Casos de uso

- Subtitulado en directo: la transcripción en streaming emite texto en bloques cortos mientras llega el audio, lo que reduce la latencia y permite generar subtítulos para vídeo o eventos en coreano o inglés; la versión GGUF text-only no procesa audio por sí sola, pero puede encargarse de la parte textual del pipeline sobre la salida del ASR externo.
- Traducción simultánea coreano-inglés: el modelo traduce audio entrante en streaming, adecuado para interpretación en vivo entre ambos idiomas dentro de su ventana de contexto de 32.768 tokens.
- Actas de reuniones: la transcripción multi-hablante con etiquetas y marcas de tiempo (hasta 7 hablantes y 20 minutos) permite generar resúmenes y actas estructuradas de reuniones sin post-procesado adicional de diarización.
- Asistentes de voz con tool calling: llamadas a funciones mediante la interfaz `tools` de OpenAI desde peticiones habladas o escritas, útil para controlar aplicaciones o consultar APIs por voz.
- Procesado de documentos escaneados en coreano e inglés: el modelo base combina comprensión de imagen y texto para extraer y responder preguntas sobre documentos; esta cuantización puede usarse para las tareas textuales del flujo si el OCR se realiza por separado.
- Despliegue local en dispositivos con poca memoria: con cuantizaciones de 0,64 a 1,55 GB, el modelo cabe en equipos consumer y permite ejecutar chat y tool calling offline en llama.cpp.
- Clasificación y extracción de información en texto coreano/inglés: el ajuste en ambos idiomas y la ventana de 32k tokens facilitan tareas de extracción de entidades sobre documentos largos.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a kanana-2-o-1.3b-BF16.gguf (6/7 respuestas correctas en la comprobación de respuestas), no benchmarks generales de tarea como MMLU o HumanEval.

| Cuant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08% | 0,001007 | 98,24% | 0,001287 | 97,94% | 6/7 |
| Q6_K | 1,26 GB | 0,003979 | 96,28% | 0,003513 | 96,96% | 0,003609 | 96,67% | 6/7 |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55% | 0,008914 | 95,56% | 0,009948 | 94,80% | 6/7 |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98% | 0,033628 | 91,85% | 0,036189 | 90,50% | 6/7 |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28% | 0,038066 | 91,31% | 0,040387 | 90,41% | 6/7 |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75% | 0,127721 | 84,53% | 0,117037 | 83,89% | 6/7 |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96% | 0,190549 | 81,44% | 0,205491 | 77,70% | 7/7 |
| IQ2_M | 0,64 GB | 0,453208 | 66,42% | 0,463775 | 69,72% | 0,485883 | 67,45% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 0,64 GB (IQ2_M) a 1,55 GB (Q8_0) solo para los pesos; hay que sumar el contexto (KV cache) y el overhead de llama.cpp. Con la ventana completa de 32.768 tokens, el KV cache puede elevar el consumo por encima de los 2-3 GB según el tipo de KV y la longitud real usada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para las cuantizaciones Q4_K_M o inferiores con contextos cortos; para contexto de 32k y mayor velocidad son adecuadas RTX 3060 12GB, RTX 4060/4070/4090, así como A100/H100 si se necesita throughput alto o batching.
- Cabe en GPU consumer: sí, en las cuantizaciones de 0,64 a 1,55 GB y con contexto moderado.
- Opciones de despliegue: llama.cpp stock `b13072` o superior, con `llama-cli` o `llama-server`; el formato GGUF lo hace compatible también con frontends basados en llama.cpp (por ejemplo Ollama o LM Studio) aunque no están mencionados explícitamente en la model card. El ejemplo usa `-ngl 99 -fa on -c 32768 --jinja`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b (base) | ~1,53B (1,29B LLM + encoders) | 32.768 | Texto, imagen, audio (salida texto) | Kanana Open License | Hugging Face (kakaocorp) |
| kanana-2-o-1.3b-GGUF (esta) | 1,455.663.936 (text-only) | 32.768 | Texto | Kanana Open License | Hugging Face (Xylolabs) |
| kanana-2-1.3b-instruct | 1,29B | no disponible | Texto | no disponible | Hugging Face (kakaocorp) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Esta cuantización GGUF es text-only: no incluye los encoders de visión ni de audio, por lo que no puede procesar imágenes ni audio directamente; para esas modalidades hay que usar el modelo base.
- Solo cubre coreano e inglés; no se garantiza calidad en otros idiomas.
- La degradación de fidelidad es notable por debajo de Q4_K_M: IQ2_M baja al 66,42% de top-1 en WikiText-2 y se marca como uso solo para memoria limitada.
- Riesgo de alucinación propio de modelos de 1,3B parámetros; la model card no aporta evaluaciones de seguridad.
- La licencia es la Kanana Open License Agreement, con condiciones específicas; debe revisarse el texto de `LICENSE` antes de uso comercial.
- La longitud de contexto de 32.768 tokens incrementa el consumo de memoria del KV cache de forma apreciable; en equipos con poca VRAM conviene reducir `-c`.
- Requiere llama.cpp `b13072` o superior; versiones anteriores pueden no cargar correctamente las cuantizaciones con imatrix.
- No hay datos de latencia, throughput ni comportamiento en producción publicados.

## Enlaces

- Repositorio HF de la cuantización: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/BENCHMARKS.md
- Tabla CSV de precisión: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/accuracy-by-size.csv
- Repo de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en tags: arxiv:2605.27984 y arxiv:2604.19782
