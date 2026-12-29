# tngx/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo imagen-texto a texto desarrollado por el equipo Qwen (Alibaba) y cuantizado en formato GGUF por terceros (distribución tngx). Se trata de un modelo causal de lenguaje con codificador de visión integrado, diseño híbrido de atención lineal y atención dispersa, y arquitectura MoE (Mixture of Experts) de 35B parámetros con 3B activos, complementado con una tabla de n-gram embeddings de 20B parámetros y un módulo MTP (multi-token prediction) de 2B para decodificación especulativa.

La relevancia del modelo reside en su ventana de contexto nativa de 1.000.000 tokens combinada con un coste de cache drásticamente reducido por el uso de Gated DeltaNet y Qwen Sparse Attention. La arquitectura está optimizada para despliegue local y self-hosted, con soporte de offload del componente Engram a SSD para reducir el consumo de memoria, permitiendo ejecutar cuantizaciones de 3 bits en tan solo 18 GB de RAM. Las cuantizaciones GGUF dinámicas v3.5 de la distribución prometen ~10-20% menos tokens de razonamiento con mayor precisión.

El modelo se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 747,9 GB (incluyendo múltiples cuantizaciones GGUF) y metadatos de pesos completos que reportan 56.376.690.560 parámetros. Es especialmente relevante para workloads agénticos de largo horizonte, desarrollo de código y aplicaciones de escritorio asistidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention; MoE; MTP integrado |
| Parametros totales | 35B activables + 20B n-gram embeddings + 2B MTP (56,376,690,560 parámetros reportados en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | GGUF dinámico v3.5 (incluye 3-bit y otras cuantizaciones; set completo de bits no detallado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otros detalles de arquitectura disponibles: hidden dimension 2048, token embedding de 248.320 (padded), n-gram embedding de 10.000.000 bigramas/trigramas en la capa 2, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, head dim 128. Qwen Sparse Attention con 16 cabezas para Q y 2 para KV, head dim 256, RoPE dim 64, indexer MQA con 4 query heads.

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de atención: Gated DeltaNet (atención lineal) y Qwen Sparse Attention, intercalados en bloques de cuatro capas con MoE. Este diseño busca eficiencia en secuencias largas: menor huella de cache KV y mayor velocidad de inferencia a medida que crece el contexto. Además, incorpora n-gram embeddings (bigramas y trigramas en la capa 2) que mejoran la calidad sin añadir coste de cómputo o memoria de acelerador, y un módulo MTP opcional para decodificación especulativa.

El modelo se entrenó en dos fases (pre-entrenamiento y post-entrenamiento), si bien el número exacto de tokens y la composición del dataset no están disponibles en la información proporcionada. El pipeline es `image-text-to-text`, lo que confirma la capacidad multimodal. El post-entrenamiento (RLHF/DPO) no se detalla explícitamente. La cuantización dinámica v3.5 (Unsloth) aplica decisiones de precisión por capa, y el componente Engram admite offload a SSD, sustitución de n-gramas y reduce la memoria requerida.

## Capacidades

- Generación de texto multimodal: procesa imagen y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento de largo horizonte y tareas agénticas multi-paso, con thinking conciso a distintos niveles de esfuerzo.
- Generación de código, incluido código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas de software profesional.
- Codificación y manipulación de contexto largo de hasta 1.000.000 tokens.
- Tool calling y uso de agentes en flujos de trabajo prolongados (capacidades inferidas por el enfoque en "long-horizon agentic", no detalladas en la ficha del modelo).
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Conversacional (tag `conversational`).
- Capacidad de sustituir n-gramas del componente Engram y offload a SSD.
- Idiomas: no disponible (no se detalla el listado).

## Casos de uso

- **Asistentes agénticos de escritorio**: con 1M tokens de contexto y un MTP que acelera la inferencia, el modelo puede mantener sesiones prolongadas en las que recuerda el estado de archivos, tareas y conversaciones anteriores, ejecutándose localmente en equipos con RTX 5090 a >400 tok/s según la documentación de Unsloth.
- **Agentes de coding con CI/CD**: el bajo ratio de activación (3B sobre 35B) reduce el coste por token y permite invocar el modelo en pipelines para revisión, sugerencias de parche y generación de tests con cantidades grandes de contexto de repositorio.
- **Desarrollo frontend y creativo asistido**: la combinación de encoder de visión y generación de código lo hace adecuado para tareas que analizan capturas de UI y producen HTML/CSS/JS, o que alimentan pipelines de modelado 3D y desarrollo de juegos.
- **Procesamiento de documentos extensos**: la ventana nativa de 1M tokens permite analizar informes, contratos o bases de código sin trocear, con menor coste de memoria cache gracias a la atención lineal.
- **Atención al cliente multi-turno en local**: despliegue self-hosted para sectores con requisitos de privacidad, gestionando conversaciones largas con historial extenso y respuestas concisas.
- **Asistencia a la investigación sobre corpus técnicos**: ingesta de artículos, documentación y papers en un único contexto para extracción estructurada y comparativa, aprovechando la baja huella de cache.
- **Prototipado en memoria limitada**: con cuantización de 3 bits y offload del Engram a SSD, puede ejecutarse en máquinas de 18 GB de RAM, útil para demos y pruebas en equipos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información proporcionada más allá de la mención cualitativa a "Terminal Bench 4.1" para las cuantizaciones dinámicas v3.5 (sin cifras accesibles) y la referencia a "400+ tok/s" en RTX 5090 con Unsloth Desktop.

| Benchmark | Qwen4-35B-A3B | Comparativas |
|---|---|---|
| Terminal Bench 4.1 | Disponible solo como imagen de benchmark (v3.5 dinámicos "los más fuertes") | no disponible |
| MMLU, HumanEval, GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible con precisión (depende de la cuantización elegida del set GGUF; el modelo base en BF16 ocupa aproximadamente 70 GB para los 35B activables más las tablas n-gram y MTP).
- GPU recomendadas: RTX 5090 (reportada >400 tok/s en Unsloth Desktop), A100/H100 para cargas de producción; no se detallan configuraciones válidadas para RTX 4090.
- Cabe en consumer GPU: sí, con cuantización de 3 bits puede ejecutarse en 18 GB de RAM si se activa el offload de Engram a SSD (según la model card).
- Despliegues compatibles: llama.cpp y Unsloth Desktop documentados; vLLM, Ollama y TGI no se confirman en la información disponible.
- Latencia y throughput estimados: >400 tok/s en RTX 5090 con Unsloth Desktop (cuantización y configuración concretas no detalladas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | Hugging Face (Qwen) | no disponible |
| Qwen4-Max | Ultra-sparse (tamaño no especificado) | no disponible | no disponible | Flagship, blog Qwen | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de otros modelos de la misma categoría en la información proporcionada. Los modelos listados arriba son referencias de la familia Qwen4 mencionadas en la model card, no necesariamente alternativas equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo multimodal y multilingüe, es esperable que refleje sesgos de sus datos de entrenamiento, no cuantificados aquí.
- Riesgo de alucinación: no se detalla ninguna evaluación de fidelidad ni tasa de alucinación; se recomienda validación en producción.
- Contexto e idioma: el soporte multilingüe no está documentado (idiomas = "no disponible"); la ventana de 1M tokens reduce el coste de cache pero no garantiza razonamiento perfecto sobre los 1M tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la cuantización (procedente de Unsloth) y de las herramientas que la generan.
- Cuantizaciones GGUF dinámicas: no son bit a bit equivalentes al modelo original; pueden degradar rendimiento en tareas sensibles. La model card advierte de "10-20% menos razonamiento" frente a otras cuantizaciones, es decir, no se limita a preservar, sino que modifica el comportamiento del modelo.
- Engram con offload a SSD introduce dependencia de almacenamiento y latencias variables; el rendimiento en 18 GB de RAM solo se garantiza con la configuración de Unsloth Desktop.
- No se han publicado métricas de seguridad, ni evaluación de jailbreaks, ni de tool calling en el material disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/tngx/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución (Unsloth): https://unsloth.ai/docs/models/qwen4
- Cuantizaciones dinámicas v3.0/v3.5: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Blog Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord Unsloth: https://discord.gg/unsloth
