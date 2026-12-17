# rthauby/Qwen4-35B-A3B-Gauss8D-12GB-1M

## Resumen

`Qwen4-35B-A3B-Gauss8D-12GB-1M` es una compresión de 2 bits del modelo MoE `Qwen/Qwen4-35B-A3B` (35B parámetros totales, 3B activos) publicada por el usuario `rthauby` bajo la librería propietaria `invram-gauss8d`. El objetivo declarado es ejecutar el modelo completo, con ventana de contexto de 1 millón de tokens, en una única GPU de 12 GB de VRAM, algo imposible con el checkpoint en BF16 o con cuantizaciones GGUF de 2 bits convencionales (que ocupan entre 12,97 y 13,76 GiB).

La ficha del autor reporta dos ediciones del checkpoint: Full-Engram (11,98 GB en GPU más 10,56 GB de "engram" en RAM de CPU) y Zero-Engram (11,97 GB en GPU, sin overhead de CPU). Ambas se distribuyen en formato `.g8d` y requieren el runner propietario `invram-run v0.2.4` (marcado como "Patent Pending"), por lo que no son cargables con llama.cpp, vLLM ni Ollama.

Su relevancia radica en la combinación de tres factores poco habituales: cuantización de 2 bits con evaluación publicada, soporte de contexto de 1M en 12 GB y compatibilidad con clientes de agentes de código mediante API compatible con Anthropic y OpenAI. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los datos de rendimiento provienen exclusivamente del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base `Qwen/Qwen4-35B-A3B` |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 1M tokens (declarado en el nombre y en la model card) |
| Tipos de cuantizacion | 2 bits (formato propietario `gauss8d` / `.g8d`); engram en int4 en la edición Full-Engram |
| Idiomas soportados | No disponible (el campo `language` de Hugging Face está vacío) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.g8d` (formato propietario de InVRAM Labs); no se publican safetensors ni GGUF |

Datos adicionales del repositorio: tamaño del repo 46,5 GB, pipeline `text-generation`, creado y actualizado el 2026-12-17, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento, no un modelo entrenado desde cero. La arquitectura subyacente corresponde a `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo original de Qwen.

La innovación técnica de esta publicación es el esquema de compresión `Gauss8D` (g8d) de InVRAM Labs, que reduce los pesos a 2 bits y los empaqueta en un formato propio. La edición Full-Engram añade un componente llamado "engram" cuantizado a int4 que reside en RAM de CPU (10,56 GB) y se consulta durante la inferencia; la edición Zero-Engram elimina ese componente a cambio de peor perplejidad (10,07 frente a 9,52 en WT2-8K) y peor rendimiento en evaluación. El runner `invram-run v0.2.4` implementa kernels propios (la model card cita mejoras de 6,5× a 17,4× en prefill y de 1,37× a 1,46× en decode respecto a la versión anterior), verificación SHA-256 de pesos, "park ram" para hibernación de GPU y "loop-escape rollback" para evitar truncamientos en generación.

## Capacidades

- Generación de texto en modo chat y completado, con soporte de contexto largo (1M tokens declarados).
- Razonamiento y respuesta a preguntas de dominio científico: el autor reporta 58,1% en GPQA-Diamond (115/198) con la edición Full-Engram.
- Uso como agente de código: la model card lo posiciona explícitamente para Claude Code, Cline/Roo, Aider, Cursor y Open WebUI.
- Compatibilidad con API de Anthropic (`/v1/messages` con SSE) y con API compatible con OpenAI (`/v1`), lo que permite conectarlo a clientes existentes sin adaptadores.
- Soporte de tool calling y flujos multi-paso: el benchmark propio `AgentSmoke-50` mide tareas de agente; el autor reporta 50/50 estricto con Full-Engram y 45/50 con Zero-Engram.
- Capacidad de visión: la model card menciona "0 MiB-idle Vision", pero no detalla el soporte multimodal ni se confirma en los campos del repositorio.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio está vacío y la model card no las menciona.

## Casos de uso

- Asistente de código local en GPU de consumo: con 10,76 GiB de VRAM en boot cabe en tarjetas de 12-16 GB, por lo que se puede usar como backend de Claude Code o Aider en una estación de trabajo sin GPU profesional. La compatibilidad nativa con la API de Anthropic evita reescribir los clientes.
- Agentes de código multi-paso sobre repositorios grandes: la ventana de 1M tokens permite cargar árboles de proyecto completos y ficheros extensos en una sola pasada, algo relevante para tareas de refactorización o búsqueda de bugs que requieren contexto amplio.
- Evaluación de modelos en entornos con VRAM limitada: investigadores que quieran probar un MoE de 35B/3B sin acceso a A100 u H100 pueden desplegarlo en una RTX 3060 de 12 GB o similar, a costa de depender de un runner propietario.
- Procesamiento de documentos largos en local: la combinación de 1M de contexto y 12 GB de VRAM encaja en casos de resumen o extracción sobre contratos, informes o expedientes extensos en máquinas de escritorio.
- Prototipado de pipelines RAG con contexto masivo: al soportar 1M tokens se pueden inyectar muchos fragmentos recuperados sin truncar, útil para comparar estrategias de recuperación frente a ventanas más cortas.
- Inferencia en entornos air-gapped o con requisitos de privacidad: al ejecutarse íntegramente en local con pesos descargados y verificados por SHA-256, es adecuado para organizaciones que no pueden enviar código o datos a APIs externas.
- Servidor local compatible con OpenAI para herramientas internas: el endpoint `/v1` permite sustituir llamadas a la API de OpenAI en scripts y aplicaciones existentes cambiando la URL base y la clave.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card. No hay resultados independientes.

| Benchmark | Full-Engram | Zero-Engram | Unsloth UD-IQ2_XXS (GGUF) | ISTA-DASLab IQ2_S (GGUF) |
|---|---|---|---|---|
| WT2-8K PPL (menor es mejor) | 9,52 | 10,07 | No disponible | No disponible |
| AgentSmoke-50 (estricto) | 50/50 (100,0%) | 45/50 (90,0%) | No disponible | No disponible |
| GPQA-Diamond (198 preguntas) | 58,1% (115/198) | 50,5% (100/198) | 55,0% (n=40) | No disponible |
| TriviaQA-100 | 57-59% | 35% | No disponible | No disponible |
| Huella en GPU | 11,98 GB (10,76 GiB) | 11,97 GB (10,75 GiB) | 12,97 GiB | 13,76 GiB |
| Cabe en 12 GB con 1M de contexto | Sí | Sí | No | No |

Advertencias sobre estos datos: el benchmark `AgentSmoke-50` es propiedad del propio autor (licencia Apache-2.0, repositorio `invram-labs/agent-smoke-50`), la comparación con Unsloth usa n=40 frente a n=198 en GPQA-Diamond, y no se detalla la metodología de evaluación ni el hardware empleado. La model card también incluye una tabla comparativa de `Crusher Pro` sobre `Qwen2.5-32B-Instruct` que corresponde a otro producto y no a este checkpoint.

## Requisitos de hardware

- VRAM: 10,76 GiB en el arranque de la edición Full-Engram y 10,75 GiB en Zero-Engram, según el autor. El objetivo declarado es una GPU de 12 GB con 1M de contexto.
- RAM de CPU: 10,56 GB adicionales para la edición Full-Engram (recomendada con 32 GB o más de RAM del sistema); 0 MB para Zero-Engram, pensada para equipos con 4-32 GB de RAM.
- GPU recomendadas: el autor indica "12-16 GB GPUs". En la tabla de su catálogo menciona una RTX 3060 para el modelo hermano de 8 GB; para este checkpoint no se especifica un modelo concreto de GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), siempre que se use el runner propietario.
- Opciones de despliegue: exclusivamente `invram-run v0.2.4` (instalable con `pip install -U invram-run`), con soporte de ruedas NVIDIA `sm_70`-`sm_120`, `manylinux_2_28` y Python 3.10-3.12. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.g8d` es propietario.
- Latencia y throughput: no se publican cifras de tok/s para este checkpoint en concreto. La model card cita mejoras relativas de 6,5×-17,4× en prefill y 1,37×-1,46× en decode respecto a la versión anterior del runner, pero sin valores absolutos. Para el modelo hermano de 8 GB menciona 108,4 tok/s en JSON y 96,2 tok/s en código sobre RTX 3060, cifras que no son extrapolables a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella en GPU | Licencia | Formato / runtime | Evaluación publicada |
|---|---|---|---|---|---|---|
| `rthauby/Qwen4-35B-A3B-Gauss8D-12GB-1M` | 35B totales / 3B activos | 1M | 10,76 GiB | Apache-2.0 | `.g8d` / `invram-run` (propietario) | GPQA-Diamond 58,1%; AgentSmoke-50 50/50 (autor) |
| `Unsloth` `UD-IQ2_XXS` de Qwen4-35B-A3B | 35B / 3B | No disponible | 12,97 GiB | Apache-2.0 (hereda) | GGUF / llama.cpp, Ollama, vLLM | GPQA-Diamond 55,0% (n=40) |
| `ISTA-DASLab` `IQ2_S` de Qwen4-35B-A3B | 35B / 3B | No disponible | 13,76 GiB | Apache-2.0 (hereda) | GGUF / llama.cpp, Ollama, vLLM | No disponible |
| `InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2` | 35B / 3B | No disponible | 7,98 GiB | Apache-2.0 | `.g8d` / `invram-run` | 108,4 tok/s JSON en RTX 3060 (autor) |

La ventaja diferencial de este checkpoint es la huella de 10,76 GiB con 1M de contexto, por debajo de los 12 GB y de las alternativas GGUF de 2 bits. La desventaja es la dependencia de un runtime propietario con patente pendiente, frente a la portabilidad de GGUF.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos en formato `.g8d` solo se cargan con `invram-run`, marcado como "Patent Pending". No hay ruta de exportación a GGUF ni a safetensors documentada, lo que genera riesgo de bloqueo tecnológico.
- Datos de rendimiento no verificados de forma independiente: todos los benchmarks provienen del autor, uno de ellos con benchmark propio (`AgentSmoke-50`), y la comparación con Unsloth usa una muestra de GPQA-Diamond cuatro veces menor (n=40 frente a n=198).
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.
- Licencia: los metadatos declaran Apache-2.0, pero la model card menciona uso "gratuito para uso local e interno" con `invram-run` y remite a un contacto de empresa para compresión personalizada. Conviene revisar los términos del runner y del formato antes de un despliegue comercial.
- Idiomas no declarados: el campo `language` está vacío, por lo que no hay garantía de rendimiento multilingüe más allá de lo que herede del modelo base.
- Cuantización de 2 bits: la pérdida de precisión es apreciable; el propio autor reporta una caída de 58,1% a 50,5% en GPQA-Diamond y de 57-59% a 35% en TriviaQA-100 al pasar de Full-Engram a Zero-Engram, lo que sugiere sensibilidad alta al esquema de compresión.
- Contexto de 1M: no se detalla el consumo de KV cache ni la degradación de calidad en posiciones lejanas; la afirmación de "1M completo en 12 GB" no va acompañada de mediciones de perplejidad a longitudes largas.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni de tasas de alucinación; al ser un modelo cuantizado a 2 bits, este riesgo es mayor que en el checkpoint original.
- Sesgos: no disponibles; no hay análisis de sesgos ni de seguridad en la información proporcionada.
- Fecha de creación futura (2026-12-17) en los metadatos de Hugging Face, lo que puede indicar un repositorio de reciente publicación o metadatos no convencionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rthauby/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de InVRAM Labs: https://invram.ai
- Runner `invram-run`: https://github.com/invram-labs/invram-run
- Benchmark `agent-smoke-50`: https://github.com/invram-labs/agent-smoke-50
- Especificación del formato `invram-gauss8d`: https://github.com/invram-labs/invram-gauss8d
- Edición hermanada de 8 GB: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2
- Edición DeepSeek-V4.1-Flash-1214-MaxCrush-96GB: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Contacto comercial: enterprise@invram.ai
