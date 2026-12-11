# ProKope-AI/ProKope-SecAudit-4B

## Resumen

ProKope-SecAudit-4B es un modelo de lenguaje especializado en auditoría de seguridad de código, desarrollado por ProKope-AI mediante ajuste fino supervisado del modelo Qwen3-4B-Instruct-2507. Su propósito es detectar vulnerabilidades en código fuente, clasificarlas según el catálogo CWE (Common Weakness Enumeration) y proponer remediaciones automatizadas, devolviendo la respuesta en JSON estructurado para facilitar su integración en pipelines de análisis estático. Con 4.022.468.096 parámetros, se posiciona en la gama de modelos pequenos que pueden desplegarse en hardware modesto.

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones. Está entrenado exclusivamente en inglés y su ventana de contexto hereda la del modelo base Qwen3-4B-Instruct-2507. Es relevante ahora porque combina un tamano contenido con una tarea muy específica (detección de CWE y remediación) y un formato de salida estructurado, lo que reduce la fricción de integración en herramientas DevSecOps.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; los detalles de entrenamiento, benchmarks y cuantizaciones no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros, y se ajusta mediante fine-tuning supervisado (SFT) para la tarea de auditoría de seguridad. La model card no detalla la composición exacta del dataset ni el número de tokens de entrenamiento; sí referencia tres conjuntos de datos: hitoshura25/cvefixes, ismailtasdelen/SecureCodePairs y colin/PrimeVul, orientados a pares de código vulnerable y código corregido, y a la clasificación de debilidades CWE.

No se documenta el uso de RLHF, DPO ni innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.). La aportación principal es la especialización del modelo base en detección de vulnerabilidades y generación de remediaciones con salida JSON estructurada, etiquetada en la model card como "structured-json" y "automated-remediation".

## Capacidades

- Detección de vulnerabilidades en código fuente y clasificación según CWE.
- Generación de remediaciones automatizadas para el código afectado.
- Salida en JSON estructurado, adecuada para consumo programático.
- Análisis estático asistido por LLM (static-analysis) sobre fragmentos de código.
- Conversación multi-turno (tag "conversational") para refinar hallazgos o solicitar aclaraciones.
- Generación de texto general heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Revisión de pull requests en CI/CD: el modelo puede analizar los diffs de código y devolver hallazgos en JSON con el CWE correspondiente, integrándose como paso de calidad de seguridad antes del merge.
- Auditoría de código legacy: permite escanear repositorios antiguos sin herramientas SAST configuradas, clasificando debilidades y sugiriendo parches concretos.
- Generación de informes de seguridad: al producir JSON estructurado, los resultados pueden volcarse directamente en paneles o tickets (Jira, GitHub Issues) sin post-procesado complejo.
- Formación y concienciación de desarrolladores: el modelo explica la vulnerabilidad detectada y propone la corrección, sirviendo como tutor en revisiones de código.
- Priorización de hallazgos: la clasificación CWE permite ordenar vulnerabilidades por tipo y orientar el esfuerzo de remediación en equipos pequeños.
- Asistencia en entornos con recursos limitados: con 4.000 millones de parámetros, puede desplegarse en una única GPU consumer, lo que facilita su uso en equipos sin infraestructura dedicada.
- Pre-análisis antes de herramientas SAST comerciales: filtra falsos positivos o reduce el volumen de alertas que llegan a los analistas humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye la etiqueta "eval-results", pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K ni de métricas específicas de detección de vulnerabilidades.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en fp16 y en tarjetas con 4-6 GB en cuantización de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-SecAudit-4B | 4,02 B | No disponible | Detección de vulnerabilidades CWE y remediación | Apache 2.0 | Gated en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Propósito general, instrucciones | Apache 2.0 | Abierto en Hugging Face |
| Modelos SAST basados en LLM de tamaño similar | No disponible | No disponible | Detección de vulnerabilidades | Variable | Variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de ProKope-SecAudit-4B frente a alternativas especializadas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: el rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- Riesgo de alucinación: puede generar clasificaciones CWE incorrectas o remediaciones que no compilan o introducen nuevos problemas; requiere validación humana.
- Sesgos del dataset: los conjuntos CVEfixes, SecureCodePairs y PrimeVul tienen sesgos propios de su composición; el modelo puede no cubrir todas las familias de vulnerabilidades.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen3-4B-Instruct-2507.
- No se documentan cuantizaciones oficiales ni pesos GGUF; el despliegue en hardware limitado requiere generar dichas cuantizaciones por cuenta propia.
- No se publican métricas de evaluación, por lo que la fiabilidad en producción no puede contrastarse con datos objetivos.
- El modelo no sustituye a un SAST maduro ni a una revisión de seguridad profesional; debe usarse como capa de asistencia.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-SecAudit-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset CVEfixes: https://huggingface.co/datasets/hitoshura25/cvefixes
- Dataset SecureCodePairs: https://huggingface.co/datasets/ismailtasdelen/SecureCodePairs
- Dataset PrimeVul: https://huggingface.co/datasets/colin/PrimeVul
