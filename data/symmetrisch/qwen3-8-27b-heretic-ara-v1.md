# symmetrisch/Qwen3.8-27B-heretic-ara-v1

## Resumen

symmetrisch/Qwen3.8-27B-heretic-ara-v1 es un ajuste fino del modelo Qwen/Qwen3.8-27B de Alibaba Qwen, publicado por el usuario symmetrisch. Se trata de una versión "decensored" (también etiquetada como abliterated y uncensored) generada con la herramienta Heretic v2.1.0, cuyo objetivo es eliminar los comportamientos de rechazo del modelo original mediante una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada sobre las capas 27 a 55. El resultado, según la model card, reduce las negativas de 98/100 en el modelo original a 5/100 en esta variante, con una divergencia KL de 0,0484 respecto al original.

El modelo base Qwen3.8-27B es un modelo denso de 27 000 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y Gated Attention, además de un codificador visual nativo para tareas image-text-to-text. Soporta una longitud de contexto nativa de 262 144 tokens, extensible hasta 1 000 000, y dispone de control flexible del modo de razonamiento (thinking) mediante el parámetro `reasoning_effort`.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo reciente de la familia Qwen, reproducible gracias a los parámetros ARA publicados, y orientada a desarrolladores que necesitan un modelo sin rechazos para tareas de investigación, generación creativa sin restricciones o evaluación de sesgos. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet (atención lineal) + Gated Attention, con MTP (Multi-Token Prediction) |
| Parametros totales | 27 356 728 560 (27,36 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con transformers, vLLM, SGLang, TokenSpeed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas con un layout de 16 bloques compuestos por 3 capas de Gated DeltaNet (atención lineal) seguidas de 1 capa de Gated Attention. La dimensión oculta es de 5120, con 48 cabezas de atención lineal para V y 16 para QK (dimensión de cabeza 128) en las capas DeltaNet, y 24 cabezas de consulta y 4 de clave-valor (dimensión 256) en las capas de atención con RoPE de dimensión 64. La red feed-forward tiene dimensión intermedia de 17 408 y el vocabulario está paddeado a 248 320 tokens. Incluye un codificador visual nativo y fue entrenado con Multi-Token Prediction (MTP) en varios pasos.

El ajuste fino heretic aplica una ablación de rangos arbitrarios (ARA) sobre las capas 27 a 55, con los siguientes hiperparámetros: `preserve_good_behavior_weight` 0,2384, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 1,0071 y `neighbor_count` 1. El proceso es reproducible según el autor, que incluye un directorio `reproduce` con instrucciones. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste heretic; el modelo base sí pasó por preentrenamiento y postentrenamiento según la model card de Qwen.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto y desactivable por petición.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión de imágenes y vídeos de forma nativa (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Capacidades de codificación, trabajo profesional, investigación y tareas agénticas de largo horizonte.
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Comportamiento sin rechazos (decensored): solo 5 negativas de cada 100 según la model card.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información proporcionada, aunque el modelo base está orientado a tareas agénticas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y sesgos: el modelo permite estudiar qué comportamientos se eliminan mediante ablación comparando sus respuestas con las del Qwen3.8-27B original, usando la divergencia KL de 0,0484 como medida de deriva.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo original rechazaría ciertos temas, aprovechando la reducción de negativas a 5/100.
- Análisis de documentos e imágenes técnicas: al ser un modelo vision-language nativo, puede procesar diagramas STEM, documentos escaneados y vídeos de hasta una hora con contexto de 262 144 tokens.
- Tareas agénticas de largo horizonte: planificación autónoma y ejecución de tareas multi-paso con retroalimentación del entorno, adecuado por su entrenamiento en agent execution.
- Evaluación de robustez de sistemas de moderación: al ser un modelo decensored reproducible, sirve como caso de prueba controlado para medir la eficacia de filtros y clasificadores de seguridad.
- Despliegue en infraestructura propia: compatible con vLLM, SGLang y TokenSpeed, lo que permite servirlo en clústeres con GPUs de datacenter para cargas de inferencia de producción.
- Generación de código y tareas de investigación: el modelo base destaca en coding y research según la model card, por lo que esta variante puede usarse en pipelines de desarrollo con contexto largo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del modelo base Qwen3.8-27B frente a Qwen3.6-27B y Qwen3.7-Plus, pero los datos numéricos de esa tabla no están disponibles en la información proporcionada (el HTML fue truncado). Los únicos datos de rendimiento completos son los de la ablación heretic:

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Negativas (refusals) | 5/100 | 98/100 |
| Divergencia KL | 0,0484 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B de parámetros en safetensors de precisión completa (repo de 54,8 GB), se necesita aproximadamente 55 GB de VRAM para pesos en FP16/BF16; en cuantización de 8 bits, unos 28 GB; en 4 bits, unos 14-16 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa; A100 40 GB o L40S para 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en RTX 3090 (24 GB) de forma ajustada con 4 bits.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| symmetrisch/Qwen3.8-27B-heretic-ara-v1 | 27,36 B | 262 144 (ext. 1 M) | 5/100 negativas, KL 0,0484 | apache-2.0 | Hugging Face (131 descargas) |
| Qwen/Qwen3.8-27B | 27 B | 262 144 (ext. 1 M) | 98/100 negativas | apache-2.0 | Hugging Face (modelo base) |
| Qwen3.6-27B | no disponible | no disponible | comparado en la model card de Qwen (datos no disponibles) | no disponible | Hugging Face |
| Qwen3.7-Plus | no disponible | no disponible | comparado en la model card de Qwen (datos no disponibles) | no disponible | Qwen Cloud |

## Limitaciones y advertencias

- La ablación heretic elimina los rechazos de forma deliberada: el modelo puede generar contenido que el original rechazaría, incluyendo material sensible, ofensivo o potencialmente dañino.
- La divergencia KL de 0,0484 indica una deriva medible respecto al modelo original; puede haber degradación en capacidades no evaluadas.
- No se han publicado benchmarks estándar para esta variante, por lo que el impacto de la ablación en razonamiento, código o visión es desconocido.
- Los sesgos del modelo base Qwen3.8-27B se heredan y no se documentan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo decensored en producción conlleva responsabilidad legal y reputacional según la jurisdicción.
- El proceso es reproducible según el autor, pero requiere seguir el directorio `reproduce` y la herramienta Heretic v2.1.0.
- No se detalla el soporte de tool calling ni de agentes multi-paso en esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symmetrisch/Qwen3.8-27B-heretic-ara-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
