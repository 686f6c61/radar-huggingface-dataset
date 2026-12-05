# scottlowry/ThinkingCap-Qwen3.8-27B-oQ4e-mtp

## Resumen

ThinkingCap-Qwen3.8-27B-oQ4e-mtp es una versión cuantizada en formato MLX del modelo ThinkingCap-Qwen3.8-27B, desarrollado por bottlecapai y cuantizado por el usuario scottlowry mediante la herramienta oQ (oMLX v0.7.4.dev1), que emplea cuantización de precisión mixta. El modelo base es un modelo denso de 27,78 mil millones de parámetros de la familia Qwen 3.8, y esta variante añade una cabecera MTP (multi-token prediction) para acelerar la generación mediante decodificación especulativa, además de un componente de visión de 0,461B de parámetros.

La relevancia de esta ficha radica en que se trata de un modelo cuantizado pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX, con un tamaño de checkpoint de solo 17,5 GB gracias a una media efectiva de 5,044 bits por peso. Esto lo hace accesible para estaciones de trabajo con GPUs integradas de Apple con suficiente memoria unificada, sin recurrir a infraestructura de centro de datos. La cuantización mixta (oQ) distribuye los bits de forma adaptativa: la mayoría de los pesos a 4 bits, capas más sensibles a 5, 6 u 8 bits, y una pequeña fracción en BF16, lo que equilibra calidad y tamaño.

Al ser una cuantización de terceros de un modelo base, la información disponible es limitada: no se publican benchmarks, idiomas soportados ni detalles del entrenamiento del modelo original en la model card del repositorio de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.8), con cabecera MTP y módulo de visión |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (modelo denso; todos los parámetros se activan) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: 4-bit (69,8% de pesos), 5-bit (23,7%), 6-bit (4,6%), 8-bit (0,04%), BF16 (1,9%); media efectiva 5,044 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base, ThinkingCap-Qwen3.8-27B de bottlecapai, pertenece a la familia Qwen 3.8 y es un transformer denso de aproximadamente 27,8 mil millones de parámetros. El checkpoint cuantizado conserva tres componentes diferenciados: el modelo de lenguaje (26,896B de parámetros), un módulo de visión (0,461B) y una cabecera MTP de predicción multi-token (0,425B). La cabecera MTP permite decodificación especulativa, es decir, predecir varios tokens por paso para aumentar el throughput en inferencia; esta técnica es conocida por su uso en modelos como DeepSeek-V3 y en versiones recientes de Qwen.

No hay información en la model card sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre la variante "ThinkingCap" o el sufijo "Qwen3.8". La innovación técnica principal de este repositorio es la cuantización: se empleó oQ, un esquema de cuantización afín por grupos (group size 64) con precisión mixta, que asigna 4 bits a la mayoría de tensores, 5 bits a un 23,7% de pesos, 6 bits a capas sensibles, 8 bits a un porcentaje marginal y BF16 a un 1,9% de los pesos. El resultado es un checkpoint de 16,314 GiB (17,517 GB) con una media efectiva de 5,044 bits por peso.

## Capacidades

- Generacion de texto: como modelo de lenguaje de la familia Qwen 3.8 de ~28B, en principio soporta la generación de texto general, aunque la model card no detalla capacidades específicas.
- Multimodalidad (vision): incluye un módulo de visión de 0,461B de parámetros, lo que sugiere capacidad de comprensión de imágenes (vision-language), aunque no se detalla el tipo de soporte (resolución, OCR, etc.).
- Decodificacion especulativa (MTP): la cabecera de predicción multi-token permite acelerar la generación cuando el runtime soporta MTP (por ejemplo, MLX con soporte de draft/speculative decoding).
- Razonamiento: el nombre "ThinkingCap" sugiere capacidades de razonamiento extendido, posiblemente mediante etiquetas think, aunque no hay confirmación en la model card.
- Tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 17,5 GB lo hacen idóneo para Mac Studio o MacBook Pro con 32-64 GB de memoria unificada, permitiendo ejecutar un modelo de ~28B sin GPU dedicada de centro de datos.
- Prototipado de aplicaciones multimodales: dado que incluye módulo de visión, se puede usar para experimentar con tareas de descripción de imágenes o análisis visual-documental en local, con la ventaja de privacidad de los datos.
- Aceleración de generación por lotes: la cabecera MTP permite aumentar el throughput de tokens/segundo en tareas de generación larga (redacción de informes, resúmenes extensos) si el runtime explota la predicción multi-token.
- Evaluacion de cuantizacion mixta: para investigadores interesados en comparar el impacto de esquemas de cuantización adaptativos (oQ) frente a cuantizaciones uniformes (por ejemplo, 4-bit puro), este checkpoint sirve como caso de estudio con distribución de bits documentada.
- Razonamiento en local con privacidad: si el modelo base implementa razonamiento extendido mediante etiquetas think, sería adecuado para tareas de razonamiento matemático o lógico donde no se desee enviar datos a APIs externas.
- Integracion en pipelines locales con MLX: se puede integrar en scripts de automatización o agentes locales que aprovechen el ecosistema MLX en macOS, por ejemplo para clasificación semántica, extracción de información de documentos o asistentes personales offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribución de bits de la cuantización, no evaluaciones de calidad (MMLU, HumanEval, GSM8K, etc.) ni mediciones de latencia.

## Requisitos de hardware

- VRAM / memoria necesaria: el checkpoint completo ocupa 16,314 GiB (17,517 GB); se recomienda disponer de al menos 24-32 GB de memoria unificada para dejar margen al KV cache y a la activación del modelo, especialmente con contextos largos.
- GPUs recomendadas: al ser un modelo MLX, el objetivo son GPUs integradas de Apple Silicon (M1/M2/M3/M4 series). No es un checkpoint CUDA nativo; para uso en NVIDIA habría que convertirlo a otro formato (por ejemplo, GGUF o safetensors estándar) a partir del modelo base.
- Consumer hardware: cabe en Macs Apple Silicon con 32 GB de memoria unificada de forma ajustada (sin contextos muy largos); con 48 GB o 64 GB la ejecución es cómoda. No es viable en GPUs de consumo típicas de 8-16 GB de VRAM sin una cuantización adicional más agresiva.
- Despliegue: pensado para el ecosistema MLX (mlx-lm). No se menciona soporte directo para llama.cpp, Ollama, vLLM o TGI en el checkpoint; para esos runtimes habría que recurrir al modelo base bottlecapai/ThinkingCap-Qwen3.8-27B y conversiones de terceros.
- Latencia y throughput: no disponible. La presencia de la cabecera MTP sugiere mejora de throughput frente a decodificación estándar, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Contexto | Licencia |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-oQ4e-mtp | 27,78B | MLX safetensors | oQ mixta (~5,04 bits/peso), 17,5 GB | no disponible | no disponible |
| Qwen3-30B-A3B (referencia de familia) | 30,5B (3,3B activos, MoE) | safetensors / GGUF | variadas | 32K-128K | Apache 2.0 |
| Gemma 3 27B (referencia de tamaño similar) | 27B | safetensors / GGUF | variadas | 128K | Licencia Gemma (uso comercial con condiciones) |

Nota: la comparativa se basa en modelos de referencia de tamaño similar; los datos de rendimiento concreto del modelo cuantizado no están disponibles, por lo que la comparación es estructural y no de calidad medida.

## Limitaciones y advertencias

- Informacion escasa: la model card no documenta licencia, idiomas, longitud de contexto ni capacidades exactas del modelo base; conviene verificarlos en el repositorio de bottlecapai/ThinkingCap-Qwen3.8-27B antes de uso en producción.
- Licencia indeterminada: al no constar licencia, no se puede confirmar si el uso comercial está permitido; es un bloqueante para despliegues comerciales hasta que se aclare.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de esta clase, puede generar contenido incorrecto con apariencia plausible; no hay datos de benchmarks que permitan estimar su fiabilidad.
- Cuantizacion de terceros: la cuantización oQ no es la oficial del autor del modelo base; la degradación de calidad respecto al modelo en precisión completa no está cuantificada publicadamente.
- Compatibilidad de runtime: el formato MLX con esquema oQ y cabecera MTP puede requerir versiones recientes de mlx-lm/uMLX (oMLX v0.7.4.dev1); versiones anteriores de las librerías podrían no cargar el checkpoint.
- Vision sin documentar: el módulo de visión existe en los pesos, pero no hay instrucciones publicadas sobre su uso (plantillas de prompt, preprocesado de imágenes).
- Sesgos conocidos: no disponible; heredará presumiblemente los sesgos del modelo base y de su dataset de entrenamiento, no documentados aquí.
- Contexto: la longitud de contexto no está publicada; asumir límites generosos sin verificarlo puede provocar truncado silencioso de entradas largas.

## Enlaces

- Modelo cuantizado: https://huggingface.co/scottlowry/ThinkingCap-Qwen3.8-27B-oQ4e-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
