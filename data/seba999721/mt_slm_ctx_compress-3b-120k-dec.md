# seba999721/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino (fine-tune) del modelo IBM Granite 4.0 H Micro, desarrollado por el usuario seba999721. Su propósito es muy específico: comprimir la sesión de un agente de programación en un resumen estructurado de nueve encabezados, una tarea típica de gestión de contexto en sistemas agénticos que necesitan condensar historiales largos sin perder información operativa. El modelo conserva la arquitectura y el número de parámetros del modelo base, ya que el entrenamiento se realizó con LoRA (r=64 sobre todas las capas lineales) y posteriormente se fusionó a bf16.

El modelo base, Granite 4.0 H Micro, es un transformer híbrido de tipo MoE (granitemoehybrid) de aproximadamente 3.190 millones de parámetros, lo que sitúa a este fine-tune en la categoría de modelos pequeños desplegables en hardware de consumo. La relevancia actual radica en la creciente demanda de modelos especializados en tareas de infraestructura agéntica, donde un modelo pequeño y barato puede encargarse de la compactación de contexto mientras el modelo principal se reserva para razonamiento y generación.

La información publicada es muy escasa: no hay datos sobre idiomas soportados, benchmarks generales ni detalles del dataset de entrenamiento más allá del registro en la carpeta `training/`. El autor reporta una evaluación en dev held-out con una puntuación media de 0,844 y una tasa de aprobación de 0,952 sobre 400 elementos, lo que sugiere un ajuste funcional para la tarea concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer híbrido con mezcla de expertos, según el tag del modelo base) |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 120k, sin confirmación oficial) |
| Tipos de cuantización | no disponible (pesos en bf16 tras la fusión LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del IBM Granite 4.0 H Micro, etiquetada como `granitemoehybrid`, lo que indica un diseño híbrido con componentes de mezcla de expertos. El fine-tune se realizó con LoRA de rango 64 aplicado a todas las capas lineales y posteriormente se fusionó a bf16, de modo que la arquitectura y el recuento de parámetros permanecen idénticos al modelo base (3.191.396.096 parámetros). No se especifican en la información disponible los detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de este modelo no está en la arquitectura, sino en la especialización: se entrena para producir un resumen de nueve encabezados a partir de una sesión de agente de programación. El autor indica que el registro de entrenamiento se encuentra en la carpeta `training/` del repositorio, pero no se detalla su contenido en la model card. La evaluación en dev held-out reporta `score_mean` de 0,844, `pass_rate` de 0,952 sobre 400 elementos, lo que constituye el único dato de rendimiento publicado.

## Capacidades

- Compactación de contexto: genera un resumen estructurado en nueve encabezados a partir de una sesión de agente de programación.
- Especialización en tareas de infraestructura agéntica: pensado para condensar historiales largos y preservar información operativa.
- Generación de texto: capacidad heredada del modelo base Granite 4.0 H Micro.
- Razonamiento y código: capacidades del modelo base, no evaluadas de forma independiente en este fine-tune.
- Tool calling / function calling: no confirmado en la información disponible; probablemente heredado del modelo base, sin verificación.
- Soporte de agentes y razonamiento multi-paso: orientado a su uso dentro de pipelines agénticos, aunque la model card no detalla modos de razonamiento.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo recibe el historial de una sesión de un agente de código y produce un resumen de nueve encabezados que puede reinyectarse como contexto condensado en la siguiente interacción. Es su caso de uso principal y el único documentado por el autor.
- Gestión de memoria a largo plazo en asistentes de código: integrar el modelo como paso de compresión periódica cuando el historial de un agente supera la ventana del modelo principal, reduciendo el coste de tokens en conversaciones largas.
- Pipelines de CI/CD con agentes: usar el modelo para resumir la traza de una sesión de depuración automática y adjuntar el resumen al informe de un pull request o a un ticket.
- Herramientas de documentación de sesiones: generar resúmenes estructurados de sesiones de pair programming o de depuración para su archivo y revisión posterior.
- Orquestación multi-agente: actuar como nodo de compresión entre agentes especializados, pasando un resumen compacto en lugar del historial completo para reducir el consumo de contexto.
- Experimentación en investigación sobre compresión de contexto: servir como baseline reproducible (licencia Apache 2.0, pesos safetensors) para estudiar técnicas de condensación de historiales agénticos.
- Despliegue en hardware modesto: al tratarse de un modelo de ~3,2 mil millones de parámetros, puede ejecutarse en GPUs de consumo para tareas de resumen en lote.

## Benchmarks y rendimiento

| Evaluación | Métrica | Valor | Elementos |
|---|---|---|---|
| Dev held-out (tarea de compactación) | score_mean | 0,844 | 400 |
| Dev held-out (tarea de compactación) | pass_rate | 0,952 | 400 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 3.191.396.096 parámetros requieren aproximadamente 6,4 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 3,2 GB y en 4 bits a unos 1,6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para inferencia en bf16 sin problemas de memoria.
- GPU de consumo: cabe en GPUs con 8 GB o más en bf16 (por ejemplo, RTX 3070/4060 Ti), y en GPUs de 4-6 GB si se cuantiza, aunque no hay GGUF oficial publicado.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversión a GGUF, no disponible en el repositorio); Ollama requeriría una conversión manual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | no disponible | Compactación de contexto agéntico | Apache 2.0 | Hugging Face (5 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | ~3,19 B | no disponible | Propósito general | Apache 2.0 | Hugging Face (oficial IBM) |
| Modelos de resumen de propósito general de ~3 B | ~3 B | variable | Resumen genérico | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una única tarea (resumen de sesión en nueve encabezados); su rendimiento en tareas generales no está evaluado y podría degradarse respecto al modelo base.
- Sesgos conocidos: no disponibles; al heredar el modelo base, podría arrastrar los sesgos de Granite 4.0 H Micro, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado; en tareas de resumen, existe riesgo de omitir o inventar detalles del historial, especialmente con sesiones muy largas.
- Limitaciones de contexto: la longitud de contexto efectiva no está confirmada; el nombre del modelo sugiere 120k, pero no hay verificación oficial.
- Idiomas: no disponible; no se confirma soporte multilingüe ni el idioma de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 5 descargas y 0 likes, lo que indica escasa validación comunitaria.
- Madurez: repositorio creado y actualizado el mismo día (2026-12-09), sin versiones cuantizadas ni documentación adicional más allá de la model card.
- Producción: la evaluación reportada es solo en dev held-out (400 elementos) del propio autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seba999721/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
