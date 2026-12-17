# Thox-ai/ThoxAir-0.6B-Heretic-v2

## Resumen

ThoxAir-0.6B-Heretic-v2 es un modelo de lenguaje de texto de 0,6 mil millones de parámetros desarrollado por THOX.ai LLC, destilado por conocimiento a partir del profesor ThoxOpen-8B-Heretic (en cuantización Q8_0) sobre la base Qwen/Qwen3-0.6B. El objetivo es ofrecer un modelo compacto para chat local, resúmenes breves y borradores que pueda ejecutarse en dispositivos con recursos muy limitados, incluidos placas Allwinner A733 y entornos Apple con MLX en 4 bits.

La relevancia del modelo reside en su enfoque de despliegue en el borde (on-device): la model card publica builds GGUF en tres tamaños (Q4_0, Q4_K_M y Q8_0) para Ollama, además de una build MLX 4-bit para Apple Silicon e iPhone, con contextos configurados de 4.096 tokens y estimaciones de memoria de ejecución de entre 1.078 MiB y 1.316 MiB. La licencia Apache-2.0 y la disponibilidad de pesos abiertos lo hacen adecuado para integraciones locales sin dependencia de API.

La información disponible es limitada en varios aspectos clave: no se publican resultados numéricos de benchmarks por cuantización, no se detallan los idiomas soportados más allá de la etiqueta `en`, y la model card mezcla el identificador ThoxAir-0.6B-Heretic-v2 con el alias ThoxHeretic-0.6B-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B (no se detalla variante interna) |
| Parametros totales | 0,6B (según el identificador del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados en Ollama |
| Tipos de cuantizacion | Q4_0 (382 MB), Q4_K_M (397 MB), Q8_0 (639 MB); MLX 4-bit para Apple |
| Idiomas soportados | Inglés (`en` en la model card); no se listan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3-0.6B y se obtiene mediante destilación de conocimiento desde el profesor ThoxOpen-8B-Heretic (Q8_0). Según la model card, el estudiante aprende de las respuestas y preferencias de tokens del profesor manteniendo su arquitectura base. El entrenamiento consistió en un ajuste fino completo (full fine-tuning) de 1 época y 250 pasos de optimizador, sobre el dataset HuggingFaceH4/ultrachat_200k.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que las evaluaciones base-versus-estudiante se realizaron en NVIDIA A10G con el modo de razonamiento desactivado (etiquetas think deshabilitadas), midiendo acuerdo con el profesor y divergencia KL, aunque los valores numéricos no están presentes en la información proporcionada.

## Capacidades

- Generación de texto para chat local, resúmenes breves y borradores.
- Modo de razonamiento con etiquetas think, que la model card recomienda desactivar (`--think=false`) para reproducir los ajustes de generación reportados.
- Conversión conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling nativo, evaluado en la model card con métricas de llamadas nativas y exactas (sin resultados numéricos publicados).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Distribución on-device: builds GGUF para Ollama y MLX 4-bit para Apple Silicon e iPhone.
- No se declaran capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Chat local en dispositivos de borde: el modelo cabe en 1.078 MiB (Q4_K_M) con contexto de 4.096 tokens, lo que permite ejecutar conversaciones en placas Allwinner A733 con 4-12 GB de RAM mediante Ollama sin conexión a la nube.
- Asistente de borradores en aplicaciones iPhone: la build MLX 4-bit está pensada para runtimes Apple compatibles, de modo que una app nativa puede ofrecer generación de texto y resúmenes sin enviar datos a servidores externos.
- Resumen de notas de proyecto: con 4.096 tokens de contexto, el modelo puede condensar notas, actas o correos breves en un endpoint local (`/api/chat` de Ollama) para pipelines internos.
- Generación de checklists y plantillas: la model card propone como ejemplo la creación de listas de verificación para organizar notas, un caso de uso de texto estructurado de baja latencia.
- Integración en flujos de CI/CD para documentación: al soportar tool calling y ejecutarse localmente, puede invocarse desde scripts para generar descripciones de cambios o resúmenes de issues sin coste de API.
- Prototipado de asistentes conversacionales: su tamaño reducido permite iterar rápidamente en entornos de desarrollo con recursos limitados antes de escalar a modelos mayores.
- Evaluación educativa de destilación: al publicar comparativas base-versus-estudiante, sirve como caso de estudio para investigar el efecto de la destilación de conocimiento en modelos de 0,6B.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks por cuantización (GSM8K, MATH L1–4, ARC-C, Tool calls nativas/exactas) para Q4_0, Q4_K_M y Q8_0, pero todas las celdas aparecen vacías y se indica explícitamente que "Per-quant benchmark scores are unavailable". Los resultados base-versus-estudiante se describen como medidos en NVIDIA A10G, pero los valores numéricos no están en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (texto + caché de 4K + margen de runtime, excluyendo SO y proyector de visión): 1.078 MiB con Q4_K_M y 1.316 MiB con Q8_0.
- Tamaños de archivo: Q4_0 382 MB, Q4_K_M 397 MB, Q8_0 639 MB; build MLX 4-bit incluida en el repo (tamaño total del repo: 1,8 GB).
- GPU recomendadas: no se especifican GPU de datacenter en la model card; las evaluaciones se hicieron en NVIDIA A10G. Para inferencia local, cualquier GPU consumer con más de 2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en Apple Silicon con MLX.
- Dispositivos de borde verificados: Allwinner A733 con 4 GB (ThoxAir, Q8_0), Allwinner A733 con 12 GB (ThoxMini y ThoxClip, Q4_K_M).
- Opciones de despliegue: Ollama (`Thox-ai/thoxheretic-0.6b-v2:latest`, `v2-q4_k_m`, `v2-q8_0`), MLX para Apple, transformers con safetensors, GGUF en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.6B-Heretic-v2 | 0,6B | 4.096 | Apache-2.0 | HF, Ollama, MLX | Destilado de ThoxOpen-8B-Heretic; solo inglés declarado |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | Apache-2.0 | HF | Modelo base del que deriva; arquitectura y pesos originales |
| ThoxOpen-8B-Heretic | 8B (según nombre) | No disponible | No disponible | No disponible | Profesor usado en la destilación; mucho mayor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con seguridad; se recomienda revisar el material generado antes de usarlo en tareas consecuentes.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin benchmarks numéricos publicados por cuantización; las cifras de rendimiento no son verificables con la información disponible.
- La evaluación de rechazos (refusal) se basa en marcadores de texto sobre dos conjuntos de prompts y no mide corrección factual ni seguridad real.
- La model card mezcla los identificadores ThoxAir-0.6B-Heretic-v2 y ThoxHeretic-0.6B-v2, lo que puede generar confusión en despliegues.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones heredadas del modelo base Qwen/Qwen3-0.6B.
- El modo de razonamiento (etiquetas think) debe desactivarse para reproducir los ajustes reportados; su comportamiento con razonamiento activado no está documentado.
- Las notas del fundador y de la CAO incluyen afirmaciones de política editorial que no constituyen garantías técnicas ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Referencia arXiv citada en tags (destilación de conocimiento): https://arxiv.org/abs/1503.02531
- Repositorio de assets de la model card: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2/resolve/main/assets/
