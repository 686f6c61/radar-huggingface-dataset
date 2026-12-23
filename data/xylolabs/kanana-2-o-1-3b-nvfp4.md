# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

kanana-2-o-1.3b-NVFP4 es una cuantización en NVFP4 (formato de coma flotante de 4 bits nativo de NVIDIA Blackwell) del modelo omnimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs. El modelo base, desarrollado por Kakao, entiende texto, imagen y audio y responde en texto, con un total de aproximadamente 1,53 mil millones de parámetros (1,29B del LLM, 98,7M del codificador de visión, 122M del codificador de audio y proyectores). Está orientado a coreano e inglés.

La cuantización reduce el peso del repositorio a un único shard de 1,44 GB, lo que permite desplegar el modelo completo en una sola GPU de gama alta o en un equipo NVIDIA DGX Spark. Las 224 proyecciones del decodificador de texto usan FP4 con grupo de 16, mientras que los embeddings, los codificadores de visión y audio y las normalizaciones se mantienen en BF16. Según el autor, la divergencia KL media frente a BF16 es de 0,04998 y la concordancia top-1 es del 88,91 %.

Es relevante porque demuestra que un modelo omnimodal compacto con reconocimiento de voz multi-hablante, comprensión de imagen y tool calling puede cuantizarse agresivamente con pérdida de precisión medida y controlada, y servirse con vLLM o SGLang mediante el plugin de Kakao incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + codificador de visión tiny + codificador de audio tiny) |
| Parametros totales | ~1,53B (1,29B LLM + 98,7M visión + 6,8M proyector visión + 122M audio + 11M proyector audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de despliegue con vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16) en las 224 proyecciones del decodificador de texto; embeddings, codificadores y normas en BF16; formato compressed-tensors |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (un único shard de 1,44 GB), compressed-tensors |

## Arquitectura y entrenamiento

El modelo es una combinación de tres componentes: el LLM kanana-2-1.3b-instruct (1,29B parámetros), el codificador de visión kanana-2-vision-encoder-tiny (98,7M) con un proyector MLP de fusión de parches 2×2 (6,8M), y el codificador de audio kanana-2-audio-encoder-tiny (122M) con un proyector 1-D C-Abstractor (11M). El pipeline es any-to-any: acepta texto, imagen y audio en una misma petición y genera texto.

La cuantización NVFP4 de Xylolabs aplica FP4 con grupo de 16 a las 224 proyecciones del decodificador de texto, dejando en BF16 embeddings, codificadores de visión y audio y normas. La versión actual (actualizada el 2026-12-23) elimina las escalas de activación porque redondear las activaciones penalizaba demasiado la precisión en GPU Blackwell, y unifica las escalas de las capas que vLLM fusiona. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y chat general en coreano e inglés.
- Comprensión de imagen y de documentos (pipeline any-to-any).
- Reconocimiento de voz (ASR) con transcripción multi-hablante de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- STT en streaming y traducción coreano-inglés en streaming, emitiendo texto en bloques cortos para subtítulos de baja latencia e interpretación en directo.
- Preguntas habladas sobre imágenes o documentos (entrada de audio + imagen, salida de texto).
- Tool calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Razonamiento multi-paso y uso de agentes: no disponible en la información proporcionada.
- Capacidades especiales: modo thinking no disponible; visión y audio sí.

## Casos de uso

- Subtitulación en directo: el modelo transcribe audio mientras llega y emite texto en bloques cortos, adecuado para subtítulos de baja latencia en coreano o inglés.
- Interpretación simultánea coreano-inglés: la capacidad de traducción en streaming permite generar traducciones parciales durante una conversación o una emisión.
- Transcripción de reuniones: el ASR multi-hablante con etiquetas y marcas de tiempo cubre conversaciones de hasta 7 personas y 20 minutos, útil para actas automáticas.
- Asistente por voz con tool calling: peticiones habladas disparan funciones mediante la interfaz `tools` de OpenAI, integrable en asistentes de domótica o atención telefónica.
- Comprensión de documentos y preguntas sobre imágenes: el pipeline any-to-any permite responder preguntas habladas o escritas sobre fotos y documentos escaneados.
- Despliegue en hardware compacto: con 1,44 GB de pesos en un único shard, cabe en una DGX Spark o en una GPU de consumo con suficiente memoria, para prototipos y demos locales.
- Clasificación y extracción de información de audio: transcripción con hablantes y timestamps para pipelines de análisis de llamadas o podcasts.

## Benchmarks y rendimiento

Datos de precisión de la cuantización frente a BF16 (80 ventanas de WikiText-2, 35 de chat y 39 held-out de 512 tokens, con las escalas que aplica vLLM):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,44 GB | 0,03920 | 0,06786 | 0,04288 | 0,04998 | 88,91 % | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 38,6 | 43,5 |
| BF16, NVIDIA DGX Spark | - | 36,7 | 41,8 |

Con activaciones también en 4 bits, la perplejidad en la DGX Spark sube a 49,9 y 51,4 en lugar de 38,6 y 43,5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,44 GB en NVFP4; el requisito real de VRAM depende del contexto (hasta 32.768 tokens) y de las cachés KV, no disponible en la información proporcionada.
- GPU recomendadas: NVIDIA DGX Spark (probado por el autor); el formato NVFP4 es nativo de GPU NVIDIA Blackwell.
- GPU de consumo: no disponible si cabe en RTX 4090 u otras; el formato NVFP4 está orientado a Blackwell.
- Despliegue: vLLM 0.34.0 con el plugin de Kakao incluido en el repositorio (carpeta `vllm/`), y SGLang según las etiquetas del modelo. Comando de ejemplo: `vllm serve . --served-model-name kanana-o --trust-remote-code --max-model-len 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-2-o-1.3b-NVFP4 (este) | ~1,53B (cuantizado a 1,44 GB) | 32.768 | kanana-open-license | Hugging Face, vLLM/SGLang |
| kakaocorp/kanana-2-o-1.3b (BF16) | ~1,53B | no disponible | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct (solo texto) | 1,29B | no disponible | no disponible | Hugging Face |

El modelo base BF16 ofrece la referencia de precisión (perplejidad 36,7 frente a 38,6 en WikiText-2) a cambio de un tamaño mayor. La variante solo texto kanana-2-1.3b-instruct no cubre visión ni audio. No se dispone de comparativas con modelos omnimodales de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no hay datos de otros idiomas.
- La cuantización introduce pérdida medible: KL medio de 0,04998 y perplejidad de 38,6 frente a 36,7 en BF16.
- El formato NVFP4 está orientado a GPU NVIDIA Blackwell; el rendimiento en otras arquitecturas no está documentado.
- La versión actual eliminó las escalas de activación por pérdida de precisión en Blackwell; con activaciones en 4 bits la perplejidad empeora notablemente (49,9 y 51,4).
- Requiere `--trust-remote-code` y el plugin de vLLM de Kakao incluido en el repositorio.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: kanana-open-license; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio del plugin vLLM: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4/blob/main/LICENSE
