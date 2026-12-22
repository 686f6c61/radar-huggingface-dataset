# Shlepgoyslop/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, presentado por el autor de Hugging Face Shlepgoyslop bajo el identificador `Shlepgoyslop/Qwen3.8-27B`. Según su model card, se trata de un modelo denso de 27B parámetros de la familia Qwen, construido sobre la base arquitectónica de Qwen3.5 y orientado a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El repositorio se publica con licencia Apache 2.0 y pipeline `image-text-to-text`.

El modelo combina atención lineal (Gated DeltaNet) con atención clásica con compuerta (Gated Attention) en un diseño híbrido de 64 capas, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Incluye soporte nativo de imagen y vídeo, control flexible del modo de razonamiento (etiquetas think, `reasoning_effort` y `preserve_thinking`) y Multi-Token Prediction (MTP) entrenado con múltiples pasos.

Es relevante ahora porque propone llevar capacidades de modelos frontera de la serie Qwen3.x a un tamaño compacto y desplegable (27B densos), compatible con Transformers, vLLM, SGLang y TokenSpeed, lo que facilita su integración en infraestructura propia sin depender de una API gestionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (27B, según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales de arquitectura: dimensión oculta 5120, 64 capas, embedding de tokens de 248.320 (con padding), dimensión intermedia del FFN de 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 24 cabezas para Q y 4 para KV (dimensión de cabeza 256, RoPE de dimensión 64) y salida LM de 248.320 (con padding). Tamaño del repositorio: 55,6 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido que alterna bloques de Gated DeltaNet (atención lineal) con bloques de Gated Attention (atención clásica con compuerta) en un patrón repetido 16 veces: tres bloques DeltaNet seguidos de un bloque de Gated Attention. Este diseño busca combinar la eficiencia de la atención lineal para contextos muy largos con la capacidad expresiva de la atención tradicional. El modelo incorpora además un codificador de visión para entrada image-text-to-text y MTP (Multi-Token Prediction) entrenado con múltiples pasos, lo que puede acelerar la decodificación especulativa.

Según la model card, el modelo ha pasado por pre-entrenamiento y post-entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Sí se documenta el control flexible del razonamiento: modo think activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención del contexto de razonamiento histórico mediante `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento con modo think configurable (activado por defecto, desactivable por petición).
- Comprensión nativa de imagen y vídeo, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Programación y tareas de terminal agénticas (la model card reporta resultados en Terminal Bench 2.1).
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de razonamiento histórico con `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de contextos muy largos: 262.144 tokens nativos, extensibles a 1.000.000.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno muy largas con historial completo y documentos adjuntos, manteniendo coherencia sin truncar el contexto.
- Generación de código en producción: su orientación a programación y su compatibilidad con harnesses de desarrollo permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos de terminal: el modelo está entrenado para ejecución agéntica con retroalimentación del entorno, por lo que puede operar en tareas de administración de sistemas y automatización de flujos de trabajo con múltiples pasos.
- Análisis de documentos técnicos y diagramas STEM: el codificador de visión nativo permite extraer información de diagramas, figuras y documentos escaneados dentro de flujos de investigación.
- Procesamiento de vídeo de larga duración: con soporte de vídeos de hasta una hora, es adecuado para resumen y extracción de información de grabaciones, reuniones o material audiovisual.
- Investigación asistida con contexto extensible a 1M tokens: útil para analizar corpus grandes, comparar documentos extensos o mantener estado de investigación a lo largo de sesiones largas.
- Asistente de razonamiento con control de coste: el ajuste de `reasoning_effort` y la posibilidad de desactivar el modo think permiten equilibrar latencia y profundidad de razonamiento según la tarea.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, con categorías como Coding y la métrica Terminal Bench 2.1 (Terminus). Sin embargo, los valores numéricos de esa tabla no están disponibles en la información proporcionada (el contenido extraído se corta antes de mostrar las cifras).

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 55,6 GB en safetensors (probablemente en precisión bf16/fp16 para 27B parámetros). En bf16 se necesitarían aproximadamente 55-60 GB de VRAM; con cuantización a 8 bits, en torno a 28-30 GB; con cuantización a 4 bits, en torno a 15-18 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: para bf16 sin cuantizar, GPUs de 80 GB como A100 o H100; para cuantización 4 bits, GPUs consumer de gama alta como RTX 4090 (24 GB) podrían ser suficientes.
- Cabe en consumer GPU: previsiblemente sí con cuantización de 4 bits en RTX 4090 o similares; no disponible confirmación oficial.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

La model card incluye una comparativa con los siguientes modelos de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativo, hasta 1M | Apache 2.0 | Hugging Face (este repo) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | ~30B (según nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica; como todo modelo de lenguaje, existe riesgo inherente, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 262.144 tokens y la extensión a 1M requiere configuración adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; conviene revisar los términos completos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 22 de diciembre de 2026; se trata de una publicación muy reciente sin validación comunitaria.
- La model card menciona un servicio gestionado en Qwen Cloud "coming soon"; no hay confirmación de disponibilidad.
- No se dispone de información sobre cuantizaciones oficiales publicadas ni sobre el proceso de entrenamiento (datos, RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shlepgoyslop/Qwen3.8-27B
- Qwen Cloud (servicio gestionado mencionado en la model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
