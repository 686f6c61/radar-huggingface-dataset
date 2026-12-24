# turkishai/Qwen3.5-397B-A17B-FP8

## Resumen

Qwen3.5-397B-A17B-FP8 es la versión cuantizada en FP8 del modelo Qwen3.5-397B-A17B, desarrollado por Alibaba (equipo Qwen). Se trata de un modelo multimodal de tipo causal language model con codificador de visión, diseñado para tareas de image-text-to-text, razonamiento, código y agentes. La variante publicada en el repositorio turkishai es un espejo comunitario de la versión oficial, sin cambios en los pesos, que añade únicamente la documentación de atribución y licencia.

El modelo combina una arquitectura híbrida de Gated DeltaNet (atención lineal) y Gated Attention con un Mixture-of-Experts de 512 expertos, activando 10 expertos enrutados más 1 compartido. Con 397.000 millones de parámetros totales y 17.000 millones activos, ofrece una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

Su relevancia actual radica en la eficiencia: la cuantización FP8 con bloques de 128 reduce los requisitos de memoria respecto al modelo original manteniendo métricas de rendimiento casi idénticas, lo que facilita el despliegue de un modelo de esta escala en infraestructuras de inferencia (vLLM, SGLang, KTransformers) y su alineación con los modelos frontera del mismo periodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con Mixture-of-Experts |
| Parametros totales | 397.000 millones |
| Parametros activos | 17.000 millones (MoE, 512 expertos totales) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | FP8 fine-grained con block size de 128 |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

Detalles arquitectónicos adicionales: dimensión oculta de 4096, 60 capas (layout 15 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE))), embedding de tokens de 248.320 (rellenado), 64 cabezas de atención lineal para V y 16 para QK en Gated DeltaNet, 32 cabezas Q y 2 KV en Gated Attention, dimensión de cabeza 128/256 y dimensión RoPE de 64.

## Arquitectura y entrenamiento

La arquitectura alterna bloques de Gated DeltaNet, un mecanismo de atención lineal, con bloques de Gated Attention clásica, intercalados con capas MoE. El MoE usa 512 expertos con dimensión intermedia de 1024; en cada token se activan 10 expertos enrutados más 1 compartido, lo que permite un cómputo efectivo de aproximadamente 17.000 millones de parámetros activos sobre un total de 397.000 millones. El modelo emplea Multi-Token Prediction (MTP) entrenado en varios pasos.

El entrenamiento es multimodal con fusión temprana sobre tokens de imagen y texto, y la model card afirma una eficiencia de entrenamiento multimodal cercana al 100% respecto al entrenamiento solo de texto. El post-entrenamiento incluye reinforcement learning escalado en entornos con millones de agentes y distribuciones de tareas progresivamente más complejas. La cuantización FP8 aplicada en este repositorio es de tipo fine-grained con bloque de 128, y según la documentación del autor las métricas resultantes son casi idénticas a las del modelo sin cuantizar.

## Capacidades

- Generación de texto y razonamiento complejo, con modo de pensamiento (etiquetas think) propio de la familia Qwen3.
- Generación y comprensión de código, matemáticas y tareas de razonamiento lógico.
- Comprensión de imagen y vídeo en flujos image-text-to-text (codificador de visión integrado).
- Agentes multi-paso y uso adaptativo y nativo de herramientas (tool calling y function calling).
- Capacidades multilingües: 201 idiomas y dialectos con comprensión cultural y regional matizada.
- Decodificación con Multi-Token Prediction (MTP) para acelerar la generación.
- Compatibilidad con inferencia gestionada y despliegue local en frameworks de alto rendimiento.

## Casos de uso

- Atención al cliente automatizada: gestión de conversaciones multi-turno con histórico muy largo gracias a la ventana nativa de 262.144 tokens, que permite mantener el estado completo de un cliente sin resumir.
- Generación de código en producción: integración con herramientas de CI/CD y editores mediante function calling, con capacidad de razonamiento multi-paso para depuración y refactorización.
- Agentes autónomos de largo horizonte: ejecución de tareas complejas que requieren planificación y llamadas encadenadas a herramientas, aprovechando el entrenamiento en entornos multagente.
- Análisis documental multimodal: procesamiento de documentos con imágenes, gráficos y tablas en una sola pasada (facturas, informes, historiales médicos) gracias al pipeline image-text-to-text.
- Investigación científica asistida: revisión de bibliografía extensa y extracción de relaciones en corpus de hasta 1.010.000 tokens usando la extensión de contexto.
- Asistencia al desarrollo con contexto de repositorio completo: carga de grandes bases de código dentro de la ventana de contexto para preguntas y reescrituras coherentes a nivel de proyecto.
- Generación y revisión de contenido multilingüe: traducción y localización en 201 idiomas y dialectos con matices culturales.
- Sistemas de visión para inspección y catalogación: descripción y clasificación de imágenes en pipelines de producción.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de benchmarks de lenguaje frente a GPT5.2, Claude 4.5 Opus, Gemini-3 Pro, Qwen3-Max-Thinking y K2.5-1T-A32B, pero en la información proporcionada los valores de las filas están truncados y no se pueden extraer cifras concretas. El autor indica que la cuantización FP8 presenta métricas casi idénticas al modelo original.

| Modelo | Comparación de rendimiento |
|---|---|
| Qwen3.5-397B-A17B-FP8 | Datos concretos no disponibles (tabla truncada) |
| GPT5.2 | Datos concretos no disponibles |
| Claude 4.5 Opus | Datos concretos no disponibles |
| Gemini-3 Pro | Datos concretos no disponibles |
| Qwen3-Max-Thinking | Datos concretos no disponibles |
| K2.5-1T-A32B | Datos concretos no disponibles |

No se han publicado resultados de benchmarks completos en la información disponible; consultar la imagen de resultados en la model card oficial.

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 ocupan aproximadamente 397 GB (397B × 1 byte), por lo que la inferencia completa no cabe en una sola GPU consumer; se requieren al menos 4-8 GPUs profesionales de 80-141 GB según el paralelismo y la longitud de contexto.
- GPUs recomendadas: H100/H200 (80-141 GB), B200, A100 80 GB en configuraciones multi-GPU con tensor parallelism.
- GPU consumer: no es viable en RTX 4090/5090 individuales por capacidad de memoria; posibles solo con cuantizaciones adicionales muy agresivas en conjuntos multi-GPU.
- Opciones de despliegue: vLLM, SGLang, KTransformers y Hugging Face Transformers; también se ofrece inferencia gestionada mediante Alibaba Cloud Model Studio (Qwen3.5-Plus, con 1M de contexto por defecto y herramientas oficiales).
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura híbrida y el MoE están diseñados para alto rendimiento con baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-397B-A17B-FP8 | 397B totales / 17B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (copia comunitaria) |
| K2.5-1T-A32B | 1T totales / 32B activos (según tabla de la model card) | No disponible | No disponible | No disponible |
| Qwen3-Max-Thinking | No disponible | No disponible | No disponible | No disponible |
| GPT5.2 | No disponible | No disponible | Propietaria | API |
| Claude 4.5 Opus | No disponible | No disponible | Propietaria | API |
| Gemini-3 Pro | No disponible | No disponible | Propietaria | API |

La alternativa abierta más directamente comparable es la versión sin cuantizar Qwen3.5-397B-A17B, con idénticos parámetros y licencia pero mayores requisitos de memoria.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan tasas concretas.
- Los benchmarks publicados están truncados en la información disponible, por lo que no se puede verificar el rendimiento numérico frente a los modelos comparados.
- El despliegue completo exige infraestructura multi-GPU de altísimo coste; no está pensado para entornos de una sola GPU consumer.
- La ganancia de la cuantización FP8 debe validarse en la tarea concreta, ya que no se publican degradaciones medidas.
- El repositorio es una copia comunitaria: los pesos no se han reentrenado ni verificado adicionalmente más allá de la atribución; conviene priorizar el repositorio oficial Qwen/Qwen3.5-397B-A17B-FP8 en producción.
- La licencia Apache 2.0 permite uso comercial, pero deben mantenerse los avisos de atribución y licencia.
- El modo de razonamiento prolongado (etiquetas think) puede aumentar la latencia y el consumo de tokens en producción.
- La versión gestionada Qwen3.5-Plus oferta 1M de contexto por defecto; el modelo local requiere configuración explícita para extender más allá de 262.144 tokens.

## Enlaces

- Repositorio del modelo: https://huggingface.co/turkishai/Qwen3.5-397B-A17B-FP8
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio: https://modelstudio.alibabacloud.com/
- Guía de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation
