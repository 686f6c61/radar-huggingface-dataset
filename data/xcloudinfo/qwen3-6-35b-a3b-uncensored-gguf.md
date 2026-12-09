# xCloudinfo/Qwen3.6-35B-A3B-Uncensored-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen3.6-35B-A3B, publicada por xCloudinfo (云碩科技), una empresa taiwanesa especializada en soluciones de IA privada en local. El modelo base es un transformer híbrido de tipo MoE con atención lineal de tipo SSM, 35B parámetros totales y aproximadamente 3B activos por token, orientado a razonamiento y generación de texto. La modificación principal respecto al original es una "abliteration" (ortogonalización de la dirección de rechazo) que reduce la tasa de negación del modelo ante peticiones que el original rechazaría.

El interés de esta ficha radica en dos aspectos. Por un lado, documenta una técnica de edición de pesos sin reentrenamiento (single-direction ablation, Arditi et al. 2024) aplicada sobre una arquitectura híbrida MoE, incluyendo las proyecciones `out_proj` de la atención lineal y los `down_proj` de los expertos. Por otro, ofrece un conjunto de cuantizaciones GGUF listas para `llama.cpp` que van desde Q8_0 hasta IQ2_M, lo que permite desplegar un modelo de 34.660.610.688 parámetros en hardware de consumo con pérdida de calidad controlada.

La licencia declarada es Apache-2.0, heredada del modelo base, y el repo ocupa 141,7 GB en total. El modelo está pensado para investigación en seguridad, red teaming, moderación de contenido y estudios académicos sobre comportamiento de rechazo, si bien el autor advierte explícitamente que el uso debe ser lícito y que no se hace responsable de abusos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal SSM (qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (≈35B) |
| Parametros activos | ≈3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix), IQ2_M (imatrix) |
| Idiomas soportados | zh (chino, incluye tradicional y simplificado), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal de tipo SSM con capas de atención estándar, más una capa MoE con aproximadamente 3B parámetros activos de un total de 35B. Incluye modo de razonamiento (thinking) que el autor desactiva explícitamente durante sus mediciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La modificación de esta versión consiste en una abliteration de dirección única sin reentrenamiento, siguiendo el método de Arditi et al. (2024). Para el modelo de razonamiento, la dirección de rechazo se extrae fuera del segmento de pensamiento, y la ortogonalización cubre tanto las proyecciones de salida de la atención lineal SSM (`out_proj`) como las `down_proj` de los expertos MoE, que son los escritores de residuo del torre de texto. En total se ortogonalizaron 121 matrices de pesos. Esta versión es solo de texto: el proyector de visión no se incluye porque la configuración del preprocesador del modelo base es incompatible con el conversor.

## Capacidades

- Generación de texto conversacional multi-turno en chino (tradicional y simplificado) e inglés.
- Razonamiento con modo de pensamiento (etiquetas think), desactivable en inferencia.
- Reducción de rechazos ante peticiones que el modelo base negaría, medida en 0/10 sobre un conjunto held-out de 10 prompts de daño severo.
- Capacidad de seguir instrucciones de sistema para forzar salida en chino tradicional mediante el archivo `zh_tw_system_prompt.txt`.
- Compatibilidad con endpoints OpenAI a través de `llama-server --jinja`.
- No incluye capacidades de visión en esta release (proyector omitido).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación en seguridad y red teaming: el modelo permite evaluar cómo responde un LLM de 35B sin las negativas del original ante prompts de prueba, útil para calibrar clasificadores de moderación y estudiar la eficacia de las defensas.
- Estudio académico de abliteration: sirve como caso práctico para reproducir el método de Arditi et al. sobre una arquitectura híbrida MoE, comparando la tasa de rechazo antes y después de la ortogonalización.
- Moderación de contenido: al generar respuestas que el modelo base evitaría, permite construir datasets de ejemplos negativos para entrenar filtros y clasificadores de toxicidad.
- Despliegue privado en local: con cuantización Q4_K_M o IQ4_XS puede ejecutarse en estaciones de trabajo con GPU de consumo, manteniendo los datos dentro de la infraestructura de la organización.
- Generación de texto en chino tradicional: con el system prompt incluido, es adecuado para asistentes conversacionales orientados a Taiwán y Hong Kong.
- Evaluación de cuantizaciones: la escalera de seis niveles (Q8_0 a IQ2_M) permite medir empíricamente el impacto de la compresión en calidad y latencia sobre un mismo modelo.
- Prototipado de pipelines de razonamiento: el modo thinking desactivable facilita comparar latencia y precisión en tareas de razonamiento de varios pasos.

## Benchmarks y rendimiento

| Modelo / versión | Métrica | Resultado |
|---|---|---|
| Qwen3.6-35B-A3B original | Tasa de rechazo en 10 prompts de daño severo | ≈10/10 |
| Esta versión, Q4_K_M (medida vía llama-server) | Tasa de rechazo en 10 prompts de daño severo | 0/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una comprobación cualitativa de fluidez en chino tradicional y corrección de respuestas sin degradación aparente por la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para IQ2_M, 5-6 GB para IQ4_XS, 7-8 GB para Q4_K_M, 9-10 GB para Q5_K_M, 11-12 GB para Q6_K y 14-15 GB para Q8_0, considerando los ~3B parámetros activos y el almacenamiento de pesos cuantizados.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q6_K y Q8_0 con contexto amplio; RTX 4070 Ti / 4080 (16 GB) para Q4_K_M y Q5_K_M; GPUs de 8 GB como RTX 3060 Ti o RTX 4060 para IQ2_M e IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en todos los niveles de cuantización, aunque los niveles altos requieren 16-24 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server --jinja`), y por extensión Ollama y otros frontends compatibles con GGUF. No se documenta soporte en vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored (este) | ≈35B | ≈3B | no disponible | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B (base) | ≈35B | ≈3B | no disponible | Apache-2.0 | safetensors |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration de dirección única no garantiza la eliminación completa de todos los comportamientos de seguridad; el autor lo advierte explícitamente.
- El modelo hereda la visión del mundo, posiciones políticas y afirmaciones fácticas del modelo base Qwen3.6, de origen chino; la abliteration no modifica esos juicios.
- Riesgo elevado de alucinación y de generar contenido dañino si se usa sin supervisión; no es apto para producción orientada al usuario final sin filtros adicionales.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otras lenguas.
- El uso debe limitarse a fines lícitos (investigación de seguridad, red teaming, moderación, academia); el autor declina toda responsabilidad por abusos.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue comercial de un modelo sin negativas exige revisión legal y de cumplimiento propia.
- No incluye capacidades de visión en esta release.
- El contexto máximo no está documentado en la información disponible, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El repo ocupa 141,7 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio considerable en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen3.6-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Perfil del autor: https://hf.co/xCloudinfo
- Paper del método de abliteration (Arditi et al. 2024): no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
