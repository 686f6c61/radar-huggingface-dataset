# zeekay/zen-guard-stream-4b

## Resumen
`zeekay/zen-guard-stream-4b` es una edición de investigación personal (denominada "Zach Kelling (zeekay) Research Edition") derivada por ajuste fino del modelo maestro canónico `zenlm/zen-guard-stream-4b`. Pertenece a la colección Zen Guard, la suite de seguridad y moderación de contenido de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (entidad 501(c)(3)). El modelo está orientado a la tarea de clasificación de texto (`text-classification`) para actuar como guardrail de seguridad en flujos de moderación.

El modelo se publica con pesos abiertos bajo licencia Apache 2.0 y un total de 4.025.102.336 parámetros (unos 4.000 millones), lo que sitúa su tamaño en la categoría de modelos pequeños-medianos, adecuados para despliegue en una única GPU. El repositorio ocupa 8,1 GB, consistente con pesos en precisión mixta (fp16/bf16) o combinaciones de cuantización de ese tamaño de modelo. Su relevancia reside en ofrecer una alternativa abierta y de código permisible para guardrails de streaming, un nicho donde dominan servicios propietarios de moderación.

Los metadatos de la model card disponible son muy escasos: no se documentan detalles de arquitectura, dataset de entrenamiento, benchmarks ni requisitos de hardware. Toda la información técnica no explicitada en los metadatos del Hub o en la model card debe tratarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags sugieren base Qwen3; no confirmado en la model card) |
| Parametros totales | 4.025.102.336 (~4,03 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 8,1 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; tags: custom_code, text-embeddings-inference) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste. Los metadatos del Hub incluyen el tag `qwen3`, lo que sugiere que el modelo tiene una base arquitectónica de la familia Qwen3 (transformer con atención estándar o híbrida, según el caso), pero esto no está confirmado en el README del autor. Los tags también indican `base_model: zenlm/zen-guard-stream-4b` con relación `finetune`, es decir, que este checkpoint concreto es un ajuste fino del modelo maestro de Zen LM.

No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación, ni sobre innovaciones como decodificación especulativa o linear attention. `no disponible` en todos estos apartados. La tarea declarada por el pipeline es `text-classification` (clasificación de texto para safety/guardrail), aunque el nombre "stream" y la pertenencia a Zen Guard apuntan a moderación en streaming de contenido.

## Capacidades
- Clasificación de texto orientada a seguridad y moderación de contenido (guardrail), según el pipeline declarado `text-classification` y los tags `safety` y `guardrail`.
- Uso en tiempo real o streaming de moderación, según la nomenclatura "stream" y la colección Zen Guard (no documentado en detalle).
- Soporte multilingüe: únicamente inglés (`language: en`).
- Capacidades de generación, razonamiento, código, matemáticas o visión: no disponibles en la documentación proporcionada (el pipeline es de clasificación, no de generación).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Cualquier capacidad especial (thinking mode, visión, audio): no disponible; solo se documenta la tarea de moderación/guardrail.

## Casos de uso
- Moderación de contenido en plataformas de chat: el modelo se usaría como clasificador de seguridad sobre cada mensaje entrante, filtrando solicitudes o respuestas dañinas antes de que lleguen a producción. Adecuado como guardrail ligero de 4B parámetros desplegable en GPU única.
- Guardrail en streaming de conversación: integrado en un pipeline que evalúa fragmentos o turnos consecutivos de una conversación, permite bloquear contenido sensible en el momento sin esperar a completar la respuesta completa.
- Protección de aplicaciones de IA generativa frente a jailbreaks y prompts maliciosos: usado como capa previa entre el usuario y un LLM, clasificando la intención del prompt y detectando intentos de bypass de políticas.
- Filtrado de contenido generado por usuarios en foros o comentarios: aplicación como clasificador por lotes o en tiempo real para marcar textos que violen las políticas comunitarias (acoso, discurso de odio, contenido para adultos).
- Cumplimiento normativo y trazabilidad de contenido en pipelines empresariales: el modelo registra la etiqueta de seguridad de cada texto para auditoría y cumplimiento, con licencia Apache-2.0 que permite uso comercial sin restricciones especiales.
- Integración en endpoints compatibles con Text Embeddings Inference / endpoints compatibles: los tags `text-embeddings-inference` y `endpoints_compatible` lo orientan a despliegues gestionados o auto-hospedados con TEI y servicios de inferencia compatibles, útil para pipelines de moderación a gran escala.
- Capa de seguridad en asistentes y agentes RAG: antes de inyectar contenido de una fuente externa en la ventana de un LLM, se puede pasar por este guardrail para reducir riesgos de prompt injection o contenido sensible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, ni de moderación (precisión/recall en conjuntos como ToxicChat, Aegis o similares). No se debe inferir rendimiento comparado sin datos.

## Requisitos de hardware
- VRAM estimada para inferencia: no documentada; como referencia del tamaño, con ~4,03 B parámetros en fp16/bf16 se requieren aproximadamente 8-9 GB de VRAM solo de pesos, más overhead de activaciones. En cuantización int8 rondaría 4-5 GB y en int4/nf4 aproximadamente 2,5-3 GB, pero no está confirmado qué cuantizaciones se publican.
- GPU recomendadas: no documentadas. Por tamaño cabría en una RTX 4090 (24 GB) holgadamente en fp16; en consumer GPU de gama media como RTX 4080/4070 Ti es viable en cuantizaciones bajas. En gama enterprise (A100 40/80 GB, H100) se ejecutaría con holgura y permitiría mayor batching.
- ¿Cabe en consumer GPU? Sí, previsiblemente en GPU con 8 GB+ en cuantización y 16 GB+ en precisión completa, pero no hay validación publicada.
- Opciones de despliegue: los tags apuntan a `transformers`, inferencia con `text-embeddings-inference` (TEI) y endpoints compatibles. No hay referencia a vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un clasificador de 4B, se espera latencia baja en streaming, pero sin datos medidos.

## Comparativa con modelos similares
Los metadatos no incluyen listado de benchmarks ni alternativas comparadas. Se pueden citar modelos de nicho similares de moderación, pero la información sobre sus números no forma parte de la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comparación |
|---|---|---|---|---|---|
| zeekay/zen-guard-stream-4b | 4,03 B | no disponible | Apache-2.0 | HF (este repo) | Referencia |
| zenlm/zen-guard-stream-4b (maestro) | no disponible en la info | no disponible | no disponible en la info | HF (enlace en la model card) | Modelo base del que deriva esta edición |
| Alternativas de moderación abiertas (p. ej. Llama Guard, ShieldGemma, Granite Guardian) | varía | varía | varía | varía | no disponible como comparativa cuantitativa |

No se ha proporcionado comparación cuantitativa con alternativas; para un análisis de rendimiento habría que consultar benchmarks propios o de terceros no incluidos aquí.

## Limitaciones y advertencias
- Edición personal de research: la propia model card la describe como "Research Edition" derivada por un individuo (Zach Kelling/zeekay) del modelo maestro. La trazabilidad y reproducibilidad del proceso de ajuste no están documentadas.
- Idiomas: soporte declarado solo en inglés; no hay garantía de funcionamiento en castellano ni en otros idiomas.
- Arquitectura y entrenamiento: sin documentación; riesgos potenciales derivados de un ajuste fino no documentado no pueden evaluarse.
- Alucinación y falsos positivos/negativos: en moderación de contenido, caben tanto falsos positivos (censura excesiva) como falsos negativos (evasión), especialmente frente a ataques adversariales en streaming; no hay métricas de robustez disponibles.
- Sesgos: no documentados; un modelo de moderación puede heredar sesgos del dataset de entrenamiento, que no se describe.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio, tal como indica la model card.
- Estado del repo: sin descargas ni likes en el momento de la consulta; ausencia de validación comunitaria. No apto para producción sin evaluación propia.
- "stream" en el nombre y la colección: la mecánica exacta de moderación en streaming no está documentada.
- Longitud de contexto desconocida: afecta directamente a la evaluación de turnos largos o documentos largos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zeekay/zen-guard-stream-4b
- Modelo maestro: https://huggingface.co/zenlm/zen-guard-stream-4b
- Archivos del modelo maestro: https://huggingface.co/zenlm/zen-guard-stream-4b/tree/main
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- LinkedIn CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn CTO fundador Zach Kelling: https://www.linkedin.com/in/zeekay/
