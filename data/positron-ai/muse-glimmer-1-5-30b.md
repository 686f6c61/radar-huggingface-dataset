# positron-ai/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B (repositorio `positron-ai/Muse-Glimmer-1.5-30B`) es un espejo literal ("verbatim mirror") del modelo original `meta-models/Muse-Glimmer-1.5-30B`, republicado por Positron AI en la revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` con el unico proposito de servir como fuente de descarga fijada y anonima para integracion continua (CI). No es un modelo nuevo ni un fine-tune: todos los ficheros de pesos, tokenizer y configuracion son byte a byte identicos al upstream, y la unica modificacion es el `README.md` de este repositorio, que anade la tabla de procedencia con los hashes verificados.

El modelo subyacente es un transformer de aproximadamente 29.776.626.688 parametros (unos 29,8 mil millones) distribuidos en 12 shards de safetensors que suman 59,6 GB en el repositorio. Se publica bajo licencia Apache 2.0 y el repositorio incluye un `USAGE_POLICY.md` y un `chat_template.jinja`, lo que indica que el modelo esta orientado a uso conversacional mediante plantilla de chat. La relevancia practica de este repositorio concreto es de infraestructura: permite a pipelines de CI descargar los pesos sin depender de la disponibilidad, el gating o los limites de tasa del repositorio original.

Conviene subrayar que este espejo no publica resultados de evaluacion ni documentacion tecnica propia; toda la informacion sustantiva sobre arquitectura, entrenamiento y capacidades debe consultarse en el repositorio upstream `meta-models/Muse-Glimmer-1.5-30B`, que se conserva integro como `README.upstream.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un espejo; no se documenta en la model card) |
| Parametros totales | 29.776.626.688 (unos 29,8 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no hay GGUF ni cuantizaciones publicadas en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,6 GB en total) + `model.safetensors.index.json` |

Otros ficheros relevantes del repositorio: `config.json` (5179 bytes), `generation_config.json`, `chat_template.jinja` (17034 bytes), `tokenizer.json` (28,1 MB), `tokenizer_config.json` (79967 bytes), `processor_config.json`, `GETTING_STARTED.md`, `USAGE_POLICY.md` y `LICENSE`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. La model card de este repositorio es exclusivamente un documento de procedencia de un espejo de CI y no describe el tipo de transformer, el mecanismo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

Lo unico deducible de los artefactos presentes es que el modelo emplea pesos en formato safetensors repartidos en 12 shards, dispone de tokenizer propio (fichero `tokenizer.json` de 28,1 MB, compatible con la libreria `tokenizers` de Hugging Face), de una plantilla de chat Jinja para formateo de conversaciones y de un `processor_config.json`, lo que sugiere la presencia de un procesador multimodal o de preprocesado de entradas, aunque su naturaleza exacta no se detalla. Para cualquier dato de entrenamiento o arquitectura, debe consultarse el `README.upstream.md` del repositorio `meta-models/Muse-Glimmer-1.5-30B`.

## Capacidades

- Generacion de texto conversacional: la presencia de `chat_template.jinja` y `generation_config.json` indica soporte para inferencia en formato de chat con roles de sistema, usuario y asistente.
- Razonamiento, codigo, matematicas y otras capacidades especificas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible. La existencia de `processor_config.json` sugiere posible soporte de entradas multimodales, pero no se confirma en la documentacion.
- Trazabilidad y reproducibilidad: el repositorio garantiza integridad byte a byte frente al upstream mediante hashes LFS sha256 y git blob sha1 verificados antes y despues de la subida, lo que constituye una capacidad de facto para auditoria de cadena de suministro de modelos.

## Casos de uso

- Integracion continua de pipelines de IA: el proposito declarado del repositorio es servir como fuente de descarga fijada para CI. Un equipo puede apuntar sus tests de inferencia, de carga de pesos o de regresion numerica a esta revision concreta, evitando que un cambio en el repositorio upstream rompa las builds o que el gating y los rate limits del upstream bloqueen las descargas automatizadas.
- Auditoria de cadena de suministro y reproducibilidad: la tabla de procedencia con hashes por fichero permite verificar que los pesos desplegados en produccion coinciden exactamente con los del upstream en una revision determinada, algo util en entornos regulados o en procesos de revision de seguridad de modelos.
- Evaluacion comparativa de revisiones: al fijar una revision concreta (`4bc2b405...`), los investigadores pueden reproducir experimentos de evaluacion sobre un snapshot inmutable del modelo de 29,8 mil millones de parametros sin riesgo de que el upstream cambie entre ejecuciones.
- Despliegue de un modelo de chat de ~30B en infraestructura propia: los 12 shards de safetensors y la plantilla Jinja permiten cargar el modelo con librerias estandar de Hugging Face (Transformers) para servir una API conversacional, siempre que se respete el `USAGE_POLICY.md` del upstream.
- Base para cuantizacion y optimizacion: al tratarse de pesos completos en safetensors, este repositorio puede usarse como origen para generar versiones cuantizadas (por ejemplo, a 8 o 4 bits) mediante herramientas como llama.cpp o AutoGPTQ, aunque el propio espejo no publica cuantizaciones.
- Referencia para desarrollo de plantillas de chat y tokenizacion: los ficheros `chat_template.jinja`, `tokenizer.json` y `tokenizer_config.json` permiten a los desarrolladores integrar el formato de prompt del modelo en aplicaciones propias sin descargar los 59,6 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo indica explicitamente que no se reportan resultados de evaluacion en este repositorio y que ninguno debe atribuirse al mismo; los datos, si existen, corresponderian al repositorio upstream `meta-models/Muse-Glimmer-1.5-30B`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano de pesos (29,8 mil millones de parametros), en precision bf16 los pesos ocupan aproximadamente 59,6 GB, por lo que se necesitarian del orden de 64-70 GB de VRAM contando cache KV y overhead; en cuantizacion de 8 bits rondaria los 30-35 GB y en 4 bits los 16-20 GB, aunque estas cifras son estimaciones genericas y no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible en la documentacion. Por tamano, el modelo en bf16 requeriria GPUs de clase A100 80 GB o H100 80 GB, o bien configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada. En bf16 no cabria en una RTX 4090 (24 GB); solo seria viable en tarjetas de consumo mediante cuantizacion agresiva, opcion que este repositorio no distribuye.
- Opciones de despliegue: no disponible oficialmente. Los formatos presentes (safetensors + tokenizer + chat template) son compatibles con Transformers, vLLM y TGI; llama.cpp y Ollama requeririan conversion previa a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo upstream, por lo que no es posible establecer una comparativa rigurosa con alternativas. La siguiente tabla recoge unicamente los datos verificables de este repositorio frente a su origen:

| Aspecto | positron-ai/Muse-Glimmer-1.5-30B | meta-models/Muse-Glimmer-1.5-30B |
|---|---|---|
| Naturaleza | Espejo literal para CI | Modelo original |
| Parametros | 29.776.626.688 | 29.776.626.688 (identico) |
| Licencia | Apache 2.0 | Apache 2.0 |
| Formato | safetensors (12 shards) | safetensors (12 shards) |
| Revision fijada | `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` | variable |
| Evaluaciones publicadas | Ninguna (explicitamente excluidas) | No disponible en la informacion proporcionada |
| Uso previsto | Descarga anonima para CI | Canonico |

## Limitaciones y advertencias

- Este repositorio no es un modelo independiente: es un espejo de CI. Cualquier atribucion de resultados, mejoras o cambios respecto al upstream seria incorrecta.
- La model card indica que este repositorio nunca debe usarse como canal de adquisicion para procesamiento de pesos ni como `bf16_source`; el sujeto canonico sigue siendo `meta-models/Muse-Glimmer-1.5-30B`.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible; deben consultarse en el upstream.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un `USAGE_POLICY.md` cuyo contenido no se detalla en la informacion proporcionada; conviene revisarlo antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter de recurso interno de CI y no de distribucion comunitaria.
- La fecha de creacion y actualizacion registradas (2026-12-20) son las del espejo, no las del modelo original.
- No se publican cuantizaciones ni formatos GGUF en este repositorio, por lo que el despliegue en hardware limitado requiere trabajo adicional de conversion.
- El pipeline del Hub figura como no disponible, lo que puede afectar a la integracion automatica con algunas herramientas de inferencia.

## Enlaces

- Repositorio del espejo: https://huggingface.co/positron-ai/Muse-Glimmer-1.5-30B
- Repositorio upstream (modelo original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision fijada del upstream: `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`
- Ficheros de referencia en el repositorio: `README.upstream.md`, `GETTING_STARTED.md`, `USAGE_POLICY.md`, `chat_template.jinja`, `config.json`
