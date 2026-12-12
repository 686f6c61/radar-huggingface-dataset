# Xylolabs/Pine-1-NVFP4

## Resumen

Pine-1-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Pine-1 de Xylolabs, un Mixture-of-Experts híbrido de 35B de parámetros totales con 3B activos por token, fine-tuneado a partir de `Qwen/Qwen4-35B-A3B` para razonamiento, código y uso de herramientas en coreano e inglés. Este checkpoint concreto aplica una cuantización de precisión mixta ModelOpt NVFP4 sobre las proyecciones de los expertos enrutados, manteniendo en BF16 el resto de componentes críticos (atención, expertos compartidos, torre de visión, embeddings y cabezal de lenguaje).

La relevancia de esta variante reside en que reduce el peso del repositorio a 46,9 GB (11 shards de safetensors) manteniendo una divergencia KL muy baja respecto al modelo original en BF16: 0,036644 en WikiText-2 y 0,043156 en datos de chat, con una tasa de coincidencia top-1 del 91,81% y 92,36% respectivamente. Esto permite desplegar un modelo multimodal de 35B con contexto largo en infraestructura más modesta que la requerida por el checkpoint BF16 completo.

El modelo combina Gated DeltaNet (atención lineal) con atención dispersa en un patrón de 3:1, incorpora una torre de visión para entrada image-text-to-text y conserva el módulo nativo de decodificación especulativa (MTP) con 31 tensores en BF16. La licencia Apache-2.0 facilita su uso comercial, y el soporte explícito para vLLM, SGLang y TensorRT-LLM lo posiciona como una opción práctica para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaNet + atención dispersa) + codificador de visión + MTP nativo |
| Parametros totales | 56.823.261.843 (según safetensors); 35B de parámetros del modelo + 20B de embedding n-gram |
| Parametros activos | 3B activos por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de grupo-16 FP8 E4M3 y escalas de tensor FP32) en expertos enrutados; FP8 E4M3 en embedding PLE n-gram; BF16 en el resto |
| Idiomas soportados | Coreano e inglés (según model card del modelo base); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 46,88 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por 3 capas de Gated DeltaNet (atención lineal con 32 cabezas de valor y 16 de query/key, dimensión de cabeza 128) seguidas de 1 capa de atención dispersa (16 cabezas de query, 2 de key/value, dimensión de cabeza 256). La dimensión oculta es de 2.048 y el vocabulario de 248.320 tokens con cabezal LM no atado. El MoE cuenta con 256 expertos enrutados de dimensión 512, de los cuales se activan 8 más 1 compartido por token. Incluye además hiper-conexiones y un módulo MTP nativo de 31 tensores para decodificación especulativa.

El proceso de cuantización de esta variante es el elemento técnico diferencial: las 30.720 proyecciones de expertos enrutados (40 capas × 256 expertos) se calibran con Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, refit de escalas FP8 E4M3 y descenso de coordenadas Schur-complement E2M1, logrando una reducción del 61,50% del MSE Full-H respecto a una cuantización RTN de ModelOpt del mismo tamaño. Los 128 shards del embedding PLE n-gram se cuantizan a FP8 E4M3 con escala global escalar 0,005127. Atención, atención lineal, expertos compartidos, normalizaciones e hiper-conexiones permanecen en BF16, al igual que `embed_tokens`, `lm_head`, la torre de visión (333 tensores) y `mtp.*` (31 tensores), que se conservan bit-exactos (cos=1,000000). No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el pipeline de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con fine-tune específico para tareas de razonamiento.
- Generación de código y uso de herramientas (tool calling / function calling), según la model card del modelo base.
- Procesamiento multimodal image-text-to-text mediante torre de visión conservada en BF16 bit-exacta.
- Decodificación especulativa nativa mediante el módulo MTP de 31 tensores, con paridad verificada en las métricas de cuantización.
- Soporte de contexto largo (longitud exacta no disponible en la información proporcionada).
- Capacidades de agente y razonamiento multi-paso, derivadas del fine-tune del modelo base para tool use.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests y explicación de errores, apoyándose en el soporte de tool calling y en la cuantización NVFP4 para reducir coste de inferencia.
- Atención al cliente bilingüe coreano-inglés: gestiona conversaciones multi-turno con contexto largo y puede invocar herramientas de consulta a sistemas internos, con un peso de 46,9 GB que permite desplegarlo en una sola GPU de 80 GB.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados y combinarla con razonamiento textual en el mismo paso.
- Agentes autónomos multi-paso: el módulo MTP nativo acelera la decodificación especulativa, lo que resulta adecuado para bucles de agente con muchas llamadas cortas y requisitos de latencia ajustados.
- Generación asistida de código en IDE: el bajo coste por token de un MoE 35B-A3B con cuantización FP4 permite servir autocompletado y refactorización a múltiples usuarios concurrentes mediante vLLM o SGLang.
- Análisis de repositorios y documentación técnica: la ventana de contexto larga y las capacidades de razonamiento permiten resumir, indexar y responder preguntas sobre bases de código extensas.
- Despliegue en entornos con restricciones de memoria: la variante NVFP4 de 46,88 GB cabe en GPUs de 48 GB con margen limitado o en 80 GB con holgura, frente al checkpoint BF16 completo.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad de cuantización (divergencia KL y coincidencia top-1) frente al modelo BF16, no a benchmarks de tareas estándar como MMLU o HumanEval.

| Metrica | NVFP4 (W4A16) | NVFP4 (W4A4) |
|---|---|---|
| Tamano | 46,88 GB | 46,88 GB |
| WikiText-2 KL | 0,036644 | 0,063364 |
| WikiText-2 top-1 | 91,81% | 89,23% |
| Chat KL | 0,043156 | 0,070984 |
| Held-out KL (coreano/código/prosa) | 0,039100 | 0,067767 |
| Held-out top-1 | 92,36% | 89,82% |
| Answer check | 7/7 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 47 GB solo para pesos en NVFP4; con caché KV y overhead de runtime, se recomienda un mínimo de 60-64 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200, o GPUs profesionales de 48 GB con margen ajustado.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no es suficiente para los pesos completos. Sería necesario offloading o variantes de cuantización más agresivas no publicadas.
- Opciones de despliegue: vLLM (`--quantization modelopt`), SGLang (`--quantization modelopt_fp4`) y TensorRT-LLM, todos con soporte Qwen4 y ModelOpt MIXED_PRECISION NVFP4. Requiere `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería mejorar el throughput respecto a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Pine-1-NVFP4 | 56,8B (35B + 20B embedding) | 3B | no disponible | NVFP4 / FP8 / BF16 mixta | Apache-2.0 | Hugging Face |
| Xylolabs/Pine-1 (base) | 35B + 20B embedding | 3B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (upstream) | 35B | 3B | no disponible | BF16 y variantes | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo en tareas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al BF16: KL de 0,036644 en WikiText-2 y top-1 del 91,81%, lo que implica que aproximadamente 1 de cada 12 tokens difiere del modelo original en esa métrica.
- La variante W4A4 empeora notablemente la fidelidad (KL 0,063364, top-1 89,23%); solo debe usarse si el ahorro de activaciones compensa la pérdida.
- Idiomas limitados a coreano e inglés según el fine-tune; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se han publicado benchmarks de tareas estándar, por lo que la calidad en razonamiento, código y matemáticas no puede verificarse de forma independiente con los datos disponibles.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Requiere versiones de vLLM, SGLang o TensorRT-LLM con soporte Qwen4 y ModelOpt MIXED_PRECISION NVFP4, lo que puede limitar la compatibilidad con stacks más antiguos.
- El flag `--trust-remote-code` es necesario, lo que implica ejecutar código del repositorio; conviene auditar antes en entornos sensibles.
- Longitud de contexto no documentada; debe verificarse en el repositorio del modelo base antes de diseñar aplicaciones que dependan de ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Xylolabs/Pine-1-NVFP4
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Xylolabs: https://xylolabs.com/en/
- Organización en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Pine-1-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Pine-1-NVFP4/blob/main/accuracy-by-size.csv
