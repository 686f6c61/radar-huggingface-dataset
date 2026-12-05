# webmp3/Sakura-LFM3-1.7B-GGUF

## Resumen

Sakura-LFM3-1.7B-GGUF es una cuantización comunitaria en formato GGUF del modelo LiquidAI/LFM3-1.7B, desarrollado originalmente por Liquid AI. El modelo base emplea la arquitectura `lfm3` y cuenta con 1.728.801.600 parámetros totales (aproximadamente 1,7 mil millones). Esta versión, publicada por el usuario webmp3, ofrece cuatro niveles de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) generados mediante las herramientas estándar de llama.cpp con una matriz de importancia (imatrix).

El propósito principal de esta ficha es facilitar el despliegue local del modelo en hardware modesto: la cuantización Q4_K_M ocupa 1,1 GB (un 68 % menos que el GGUF BF16 original de 3,5 GB), lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. El autor declara explícitamente que se trata de una cuantización independiente y no de un lanzamiento oficial del autor original.

La relevancia actual radica en que permite evaluar y desplegar un modelo de 1,7B con licencia LFM 1.0 en entornos con recursos limitados, con verificación de integridad (hashes SHA-256), prueba real de inferencia en llama.cpp y métricas de divergencia respecto al modelo BF16 de referencia. Los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm3 (según metadatos del GGUF) |
| Parámetros totales | 1.728.801.600 (≈1,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF, con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `lfm3`, correspondiente al modelo base LiquidAI/LFM3-1.7B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas específicas del modelo base (tipo de atención, decodificación especulativa, etc.).

En cuanto al proceso de cuantización, esta versión se generó mediante **requantización de un GGUF existente** (no desde el checkpoint BF16/safetensors original). Se partió del fichero `LFM3-1.7B-BF16.gguf` (SHA-256 `39158a79...`) del repositorio LiquidAI/LFM3-1.7B-GGUF en el commit `b3f2ae5d...`. La matriz de importancia se calculó con `llama-imatrix` a partir de un texto de calibración fijo (`hfqa-original-calibration-v2`, 6144 bytes de inglés, alemán y chino, código y formatos de datos; 12 fragmentos de 128 tokens) y se aplicó con `llama-quantize --imatrix`. Las herramientas se compilaron desde el commit `19ff817f...` de ggml-org/llama.cpp, ya que ninguna release oficial incluía aún esta arquitectura. El autor advierte que el texto de calibración es corto y no reclama mejoras de calidad sin benchmark.

## Capacidades

- Generación de texto conversacional (el modelo está etiquetado como `conversational`).
- Soporte multilingüe limitado a inglés y chino según la model card.
- Capacidad de razonamiento y generación de código inferida del uso de texto de calibración con código, aunque no se documenta explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Inferencia verificada en llama.cpp para los cuatro ficheros (carga y generación de texto correcta).

## Casos de uso

- **Asistentes conversacionales locales en hardware modesto**: con Q4_K_M (1,1 GB) el modelo cabe en GPUs de consumo e incluso en CPU, permitiendo desplegar un chatbot local sin conexión a servicios en la nube.
- **Prototipado rápido de aplicaciones de chat**: el tamaño reducido y la compatibilidad con llama.cpp permiten iterar rápidamente en entornos de desarrollo sin necesidad de infraestructura GPU dedicada.
- **Procesamiento de texto en inglés y chino**: adecuado para tareas de generación y resumen en estos dos idiomas, que son los declarados por la model card.
- **Despliegue en dispositivos edge o embebidos**: la cuantización Q2_K (0,8 GB) permite ejecutar el modelo en dispositivos con memoria muy limitada, aceptando la pérdida de calidad asociada (perplejidad 1,59× respecto al BF16).
- **Evaluación comparativa de cuantizaciones**: los cuatro niveles publicados con métricas de perplejidad, KL y coincidencia de top-token permiten estudiar el impacto de la cuantización en un modelo de 1,7B.
- **Integración en pipelines de CI/CD para pruebas de inferencia**: el modelo puede usarse como componente ligero en tests automatizados de generación de texto dentro de flujos de integración continua.
- **Educación e investigación sobre cuantización GGUF**: sirve como caso de estudio reproducible del flujo `llama-imatrix` + `llama-quantize` con hashes y verificaciones documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente métricas de divergencia respecto al GGUF BF16 de origen, medidas con `llama-perplexity` sobre dos textos de dominio público no usados en calibración (inglés: *Pride and Prejudice*; chino: *Hongloumeng*; 64 ventanas de 512 tokens). La perplejidad del BF16 de referencia es 84,459.

| Cuantización | Tamaño | Perplejidad | Ratio vs. fuente | KL media | Mismo top token |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,8 GB | 134,771 | 1,5957 ± 0,0316 | 1,00500 | 46,16 % |
| Q3_K_M | 0,9 GB | 92,416 | 1,0942 ± 0,0140 | 0,41925 | 64,11 % |
| Q4_K_M | 1,1 GB | 87,582 | 1,0370 ± 0,0085 | 0,16863 | 76,63 % |
| Q5_K_M | 1,3 GB | 85,276 | 1,0097 ± 0,0050 | 0,06080 | 85,03 % |

El autor advierte que estas cifras describen únicamente la concordancia con la fuente en esos textos y no constituyen benchmarks de tareas ni dicen nada sobre otros idiomas o tareas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 0,8 GB (Q2_K) y 1,3 GB (Q5_K_M) solo para pesos; añadir overhead de contexto KV cache según la longitud de contexto utilizada.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M/Q5_K_M; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- **Cabe en GPU de consumo**: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU con memoria unificada suficiente.
- **Opciones de despliegue**: llama.cpp (verificado por el autor con el commit `19ff817f...`), y por extensión Ollama, LM Studio u otros frontends compatibles con GGUF. vLLM y TGI no están verificados en la información disponible.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de tareas que permitan una comparativa rigurosa con alternativas. A continuación se comparan únicamente aspectos estructurales con el modelo base y con otras cuantizaciones del mismo modelo:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-LFM3-1.7B-GGUF (Q4_K_M) | 1,7B | no disponible | GGUF | lfm1.0 | Hugging Face (comunidad) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | safetensors/BF16 GGUF | lfm1.0 | Hugging Face (oficial) |
| LiquidAI/LFM3-1.7B-GGUF (oficial) | 1,7B | no disponible | GGUF | lfm1.0 | Hugging Face (oficial) |

No se dispone de información sobre modelos de otros autores comparables en la misma categoría.

## Limitaciones y advertencias

- **Cuantización no oficial**: es una versión comunitaria; el autor original no la respalda ni la ha validado.
- **Pérdida de calidad medible**: Q2_K presenta un ratio de perplejidad de 1,59× y solo un 46 % de coincidencia en el top-token respecto al BF16; no recomendable para tareas sensibles a la calidad.
- **Calibración corta**: el texto de calibración tiene solo 6144 bytes, por lo que el autor no reclama mejoras de calidad sin benchmark.
- **Idiomas limitados**: solo inglés y chino declarados; el rendimiento en castellano no está documentado.
- **Contexto desconocido**: no se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este modelo.
- **Sesgos**: no documentados en la información proporcionada.
- **Licencia LFM 1.0**: es una licencia "other" con condiciones específicas; debe revisarse el enlace de licencia antes de uso comercial.
- **Requisito de versión de llama.cpp**: necesita una build reciente (commit `19ff817f...` o posterior) que soporte la arquitectura `lfm3`; releases antiguas pueden no cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Model card del commit de referencia: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/b3f2ae5d73cd3c91bf40e8ba752c648aa05dffdf/README.md
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/b3f2ae5d73cd3c91bf40e8ba752c648aa05dffdf/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/19ff817fb25e9a1b838b1d7f9f4325f7bf9779c4
