# orca-zhang/SonicJev-0.8B

## Resumen

SonicJev-0.8B es un modelo de decisión multimodal y enrutamiento de herramientas (tool routing) de tamaño ultra reducido, desarrollado por el usuario orca-zhang y publicado bajo licencia Apache 2.0. Se obtiene mediante destilación del modelo Cloudflare/clef-2 (57B de parámetros) sobre un backbone Qwen3.5-0.8B, y se distribuye comprimido con la técnica propietaria ARQ (Sensitivity-Guided Mixed-Precision Quantization) en formato GGUF.

El modelo está diseñado para ejecutarse en entornos de borde (edge AI) y realizar una única pasada de inferencia para tomar decisiones de enrutamiento de herramientas o clasificación multimodal, en lugar de generar texto libre extenso. Con 752 millones de parámetros totales y un archivo GGUF de 448,2 MiB (más 195,5 MiB para el proyector multimodal `mmproj`), es relevante ahora por su extrema compacidad y su enfoque en tareas de decisión estructurada, donde modelos mucho mayores resultarían sobredimensionados.

La serie SonicJev incluye también variantes de 2B y 4B con el mismo propósito, todas destiladas desde clef-2 y cuantizadas con ARQ. La información disponible no detalla la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre backbone Qwen3.5 (destilado de Cloudflare/clef-2) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ARQ IQ3_XS (plan de 3,55 bpw); GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal y `mmproj` para visión en f16) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5-0.8B y se destila desde Cloudflare/clef-2, un modelo de 57B de parámetros, para especializarlo en tareas de decisión multimodal y enrutamiento de herramientas. La destilación busca transferir la capacidad de decisión del modelo docente a un estudiante mucho más pequeño, orientado a una única pasada de inferencia (single-pass) en lugar de generación autoregresiva larga.

La compresión se realiza mediante ARQ (Sensitivity-Guided Mixed-Precision Quantization), una técnica que asigna precisión de forma guiada por sensibilidad por capa o tensor, con un plan objetivo de 3,55 bits por peso (IQ3_XS) para la variante de 0,8B. El modelo incorpora un proyector multimodal (`mmproj`) separado en precisión f16 para el procesamiento de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Enrutamiento de herramientas (tool routing): selección de la herramienta o acción adecuada en una única pasada de inferencia.
- Decisión multimodal: clasificación y toma de decisiones sobre entradas que combinan texto e imagen (evaluado en `beans` y `cifar10`).
- Decisión general sobre texto: clasificación de tareas de texto (evaluado en `ag_news` y `sst2`).
- Modo conversacional: la etiqueta `conversational` figura entre las etiquetas del modelo.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.
- Ejecución en borde (edge AI): pensado para despliegue en dispositivos con recursos limitados.
- No se documentan capacidades de generación de código, matemáticas avanzadas ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo recibe la consulta del usuario y decide qué herramienta invocar en una sola pasada, lo que reduce la latencia frente a modelos generativos de mayor tamaño en dispositivos de borde.
- Clasificación de tickets de soporte: con una ventana de decisión compacta, puede categorizar incidencias entrantes (por ejemplo, en tareas similares a `ag_news`/`sst2`) antes de escalarlas a un modelo mayor.
- Filtrado multimodal en cámaras o dispositivos IoT: el proyector `mmproj` permite clasificar imágenes (como en `beans`/`cifar10`) en el propio dispositivo sin enviar datos a la nube.
- Pre-enrutado en pipelines de agentes: actuar como primera capa que decide si una petición requiere visión, texto o una herramienta concreta, derivando después al modelo especializado correspondiente.
- Asistente de voz o chat en dispositivos con poca VRAM: al ocupar 448,2 MiB en GGUF IQ3_XS, cabe en GPUs de consumo y en equipos embebidos para decisiones rápidas de conversación.
- Moderación o triaje de contenido: clasificación rápida de texto e imagen en servidores de borde para decidir si un contenido pasa a revisión humana o a un modelo mayor.
- Servicio de inferencia ligero con `llama-server`: despliegue mediante `llama.cpp` con modo `--embedding` para servir decisiones a baja latencia en una red interna.

## Benchmarks y rendimiento

Resultados medidos por el autor en benchmarks no vistos (held-out), según la model card:

| Modelo | Base | Cuantización ARQ | Tamano GGUF | Tamano `mmproj` | Tool-Route (`eval.json`) | Decisión general (`ag_news`+`sst2`) | Decisión visual (`beans`+`cifar10`) |
|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | ARQ IQ3_XS (plan 3,55 bpw) | 448,2 MiB | 195,5 MiB | 6/11 (54,5%) | 17/20 (85,0%) | 20/20 (100,0%) |
| SonicJev-2B | Qwen3.5-2B | ARQ IQ2_XS (plan 2,75 bpw) | 902,5 MiB | 637,3 MiB | 7/11 (63,6%) | 16/20 (80,0%) | 19/20 (95,0%) |
| SonicJev-4B | Qwen3.5-4B | ARQ IQ2_XS (plan 2,65 bpw) | 1784,1 MiB | 641,3 MiB | 7/11 (63,6%) | 15/20 (75,0%) | 19/20 (95,0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los tamaños de muestra de las evaluaciones son reducidos (11 y 20 ejemplos por tarea), por lo que los porcentajes deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF principal ocupa 448,2 MiB y el `mmproj` 195,5 MiB; con overhead de contexto y buffers de inferencia, el consumo total es de aproximadamente 1 GB o menos en modo texto y algo más con visión.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 2 GB de VRAM es suficiente; también cabe en CPU mediante `llama.cpp`.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `llama.cpp` (incluido `llama-server` con `--mmproj` y `--embedding`), y presumiblemente cualquier runtime compatible con GGUF; no se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. El diseño de una única pasada de inferencia sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tool-route) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicJev-0.8B | 752M | no disponible | 6/11 (54,5%) | Apache 2.0 | Hugging Face (GGUF) |
| SonicJev-2B | no disponible (variante 2B) | no disponible | 7/11 (63,6%) | Apache 2.0 | Hugging Face (GGUF) |
| SonicJev-4B | no disponible (variante 4B) | no disponible | 7/11 (63,6%) | Apache 2.0 | Hugging Face (GGUF) |
| Cloudflare/clef-2 (docente) | 57B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en enrutamiento de herramientas: 6/11 (54,5%) en `eval.json`, lo que indica que falla en casi la mitad de los casos de prueba.
- Evaluaciones con muestras muy pequeñas (11 y 20 ejemplos), por lo que la fiabilidad estadística de los porcentajes es baja.
- No se documentan sesgos conocidos, pero al derivar de un backbone Qwen3.5 y de un docente de 57B, puede heredar sesgos de ambos.
- Riesgo de alucinación en tareas fuera del dominio de decisión para el que fue destilado; no está pensado para generación de texto libre extensa.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- La cuantización agresiva (IQ3_XS, 3,55 bpw) puede degradar la precisión frente al modelo sin cuantizar; no se ofrecen métricas de la versión f16.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones del modelo docente original (clef-2), cuya licencia no se detalla.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-0.8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
