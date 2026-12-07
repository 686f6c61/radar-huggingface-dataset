# nokkela-ai/Qwen3.8-27B-FP8

## Resumen
Qwen3.8-27B-FP8 es una versión cuantizada en FP8 del modelo Qwen3.8-27B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta ficha concreta corresponde a una copia independiente publicada por nokkela-ai bajo licencia Apache 2.0. Se trata de un modelo denso de 27.781 millones de parámetros, de tipo causal language model con codificador de visión, lo que lo convierte en un modelo nativo de imagen-texto y vídeo-texto.

El modelo se apoya en la arquitectura Qwen3.5 e introduce mejoras en tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Su contexto nativo es de 262.144 tokens, extensible hasta 1.000.000, y ofrece control flexible del modo de razonamiento mediante parámetros como `reasoning_effort` y `preserve_thinking`.

La relevancia de esta variante FP8 reside en que reduce el peso del repositorio a 30,9 GB y permite desplegar un modelo de 27B con visión en hardware de una sola GPU profesional, manteniendo según el autor un rendimiento casi idéntico al del modelo original. Es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model con codificador de visión; layout híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | FP8 con cuantización fine-grained y tamaño de bloque 128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |

## Arquitectura y entrenamiento
El modelo emplea un transformer híbrido con 64 capas y dimensión oculta de 5120. El layout se organiza en 16 bloques repetidos, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention, todas con su FFN correspondiente. La Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La FFN tiene dimensión intermedia de 17.408, y el embedding de tokens y la salida LM son de 248.320 entradas (con padding). Incorpora Multi-Token Prediction (MTP) entrenado en varios pasos.

El entrenamiento incluye fases de preentrenamiento y postentrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización FP8 se aplica sobre el modelo postentrenado con bloques de 128, y el autor afirma que las métricas de rendimiento son prácticamente idénticas a las del modelo original.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento activado por defecto y desactivable por petición.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas de trabajo profesional e investigación.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling / function calling (mencionado en el contexto de la API alojada con herramientas integradas).

## Casos de uso
- Análisis de documentos técnicos y diagramas STEM: el codificador de visión permite extraer información de figuras, tablas y esquemas en artículos científicos y manuales, combinándolo con el contexto largo para resumir documentos extensos.
- Procesamiento de vídeo de larga duración: con contexto de hasta 262.144 tokens nativos puede analizar vídeos de hasta una hora para generar resúmenes, transcripciones estructuradas o detección de eventos.
- Agentes autónomos de desarrollo: su planificación multi-paso y manejo de feedback del entorno lo hacen adecuado para pipelines que requieren ejecutar tareas de código, validar resultados y corregir errores de forma iterativa.
- Asistencia en programación en producción: integrable en vLLM o SGLang para servir completaciones de código y revisiones con tool calling hacia repositorios y sistemas de CI/CD.
- Investigación asistida: razonamiento con profundidad ajustable para tareas de análisis, síntesis de literatura y verificación de hipótesis con contexto largo.
- Atención al cliente con contexto extenso: conversaciones multi-turno con historial largo gracias a la ventana de 262K tokens y al modo de pensamiento configurable para equilibrar latencia y calidad.
- Despliegue en infraestructura propia: la cuantización FP8 y los 30,9 GB del repositorio permiten servir el modelo en una sola GPU profesional sin recurrir a APIs externas.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de rendimiento en texto frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero el contenido extraído está truncado y no permite recuperar los valores numéricos de forma fiable. No se presentan cifras verificables en la información disponible.

No se han publicado resultados de benchmarks completos y legibles en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8: aproximadamente 28-31 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 40 GB para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB, RTX 6000 Ada 48GB. En GPUs de 24 GB (RTX 4090) no cabe en FP8 sin offloading o cuantización adicional.
- Cabe en GPU consumer únicamente con cuantizaciones más agresivas (por ejemplo GGUF de 4-8 bits) y renunciando a parte del contexto.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-FP8 (esta ficha) | ~27,8B | 262K (ext. 1M) | Sí | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (original) | ~27,8B | 262K (ext. 1M) | Sí | Apache 2.0 | Hugging Face |
| Qwen3.6-27B | ~27B | No disponible | No disponible | No disponible | Hugging Face |
| Muse Glimmer-30B | ~30B | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento comparativo de la model card están truncados; no se dispone de cifras verificables para completar la comparativa de benchmarks.

## Limitaciones y advertencias
- La model card no detalla sesgos conocidos ni evaluación de alucinación; debe validarse en el dominio de despliegue.
- No se especifican los idiomas soportados; el multilingüismo no está garantizado más allá de lo que indique la documentación del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El contexto extensible hasta 1.000.000 tokens puede no estar disponible por defecto en esta variante; la model card menciona que esa longitud es característica de la versión alojada en Qwen Cloud.
- La cuantización FP8, aunque el autor la describe como casi idéntica al original, puede introducir degradaciones menores en tareas sensibles a precisión numérica.
- El repositorio tiene muy pocas descargas (56) y ningún like en el momento de la consulta; es una copia de terceros, no la publicación oficial de Qwen.
- Requiere hardware profesional para FP8; en GPUs de consumo es necesario recurrir a cuantizaciones adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/Qwen3.8-27B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión FP8 oficial de referencia: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Servicio alojado Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
