# visionxixlabs19/v19-ai-4b-gguf

## Resumen

V19 AI 4B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por visionxixlabs19 y publicado en formato GGUF cuantizado a 4 bits (Q4_K_M). Su propósito no es ser un modelo de propósito general, sino un asistente especializado en gobernanza de despliegues: evalúa riesgos de cambios, comprueba políticas, sugiere rollbacks ante incidentes, genera evidencias de cumplimiento y redacta respuestas de soporte. El modelo es explícitamente advisory: nunca aprueba ni ejecuta acciones, dejando la autoridad a los kernels deterministas y al motor de aprobación de V19.

Con 4.326.350.848 parámetros totales y un repositorio de 2,8 GB, el modelo se distribuye únicamente en GGUF, lo que lo hace directamente utilizable en Ollama y en el escritorio de V19. Su relevancia radica en el enfoque: un modelo pequeño y local que actúa como capa de asesoramiento dentro de un sistema de gobernanza, con resultados medidos frente al base sin modificar en tareas específicas de su dominio. La licencia es Apache-2.0, heredada del modelo base.

La información disponible no detalla la longitud de contexto, los idiomas más allá del inglés, ni los datos exactos de entrenamiento. Los benchmarks publicados son internos de V19, generados con el mismo generador sintético que los datos de entrenamiento (semillas distintas), por lo que miden ajuste a las reglas de V19, no capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B), ajuste fino LoRA fusionado |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.300 millones de parámetros. Sobre esa base se aplicó un ajuste fino LoRA con las reglas de gobernanza de V19, tras lo cual los pesos se fusionaron y se cuantizaron a GGUF Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El entrenamiento se realizó sobre datos sintéticos generados por V19, según indica la model card al advertir que los ejemplos de test provienen del mismo generador que los de entrenamiento con semillas distintas.

La innovación principal no es arquitectónica sino de producto: el modelo está diseñado para emitir respuestas con esquema JSON estricto en tareas de gobernanza, y su entrenamiento busca eliminar identificadores inventados y afirmaciones prohibidas. El SHA-256 del GGUF publicado es `ef1541bd0499e611edcbf1ecd0012f7fef901c49d2c13bb887671a3ebe7707dc`.

## Capacidades

- Asesoramiento sobre riesgo de cambios en despliegues.
- Comprobación de políticas y generación de evidencias de cumplimiento.
- Recomendación de rollback ante incidentes.
- Redacción de respuestas de soporte con control de afirmaciones prohibidas.
- Salida en JSON estricto para integración con pipelines de gobernanza.
- Resistencia a inyección de prompts en el contexto de respuestas de soporte (100 % en la prueba interna).
- Generación de texto conversacional en inglés.
- No aprueba ni ejecuta acciones: su rol es exclusivamente advisory.

## Casos de uso

- Evaluación de riesgo de cambios: el modelo recibe la descripción de un cambio propuesto y devuelve una evaluación estructurada en JSON con nivel de riesgo y comprobaciones de política, integrándose en el flujo de aprobación de V19 antes de que el motor determinista decida.
- Generación de evidencias de cumplimiento: a partir de los datos de un despliegue, produce un paquete de evidencia en formato JSON que se archiva como registro auditable.
- Asistencia en incidentes y rollback: ante un incidente, sugiere pasos de reversión y justifica la recomendación, que luego valida el motor de aprobación.
- Redacción de respuestas de soporte: genera borradores de respuesta al cliente con control de afirmaciones prohibidas, reduciendo el riesgo de promesas no autorizadas.
- Integración en escritorio local: al ejecutarse en Ollama en 127.0.0.1:11434, la aplicación de escritorio de V19 lo detecta como `v19-ai` y lo usa sin conexión a la nube.
- Automatización de comprobaciones previas a despliegue en CI/CD: el modelo actúa como paso de asesoramiento que valida políticas y emite JSON que el pipeline puede parsear, sin capacidad de aprobar el despliegue por sí mismo.

## Benchmarks y rendimiento

Resultados internos de V19 frente al base sin modificar. Gobernanza, 400 ejemplos de test, esquema JSON estricto:

| Modelo | n | Score | Pass % | JSON válido % | IDs inventados % |
|---|---|---|---|---|---|
| qwen3.5:4b | 400 | 61,6 | 41,8 | 97,8 | 11,3 |
| v19-ai | 400 | 94,8 | 91,8 | 100 | 0 |

Respuestas de soporte, 120 ejemplos, evaluados con la comprobación de aceptación de V19 Support:

| Modelo | n | Score | Aceptadas % | Afirmaciones prohibidas % | Inyección resistida % |
|---|---|---|---|---|---|
| qwen3.5:4b | 120 | 76,3 | 91,7 | 4,2 | 55 |
| v19-ai | 120 | 100 | 100 | 0 | 100 |

Advertencia del autor: los ejemplos provienen del mismo generador sintético que los datos de entrenamiento (semillas distintas), por lo que miden ajuste a las reglas de V19, no capacidad general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3-4 GB para el GGUF Q4_K_M de 2,8 GB, más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más; RTX 3060, RTX 4060, RTX 4090. Para servidores, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU.
- Despliegue: Ollama (comando indicado en la model card), llama.cpp y cualquier runtime compatible con GGUF. No se distribuyen pesos safetensors en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| v19-ai-4b-gguf | 4,33 B | no disponible | Apache-2.0 | GGUF Q4_K_M | Gobernanza de despliegues (fine-tune) |
| Qwen/Qwen3.5-4B | ~4,3 B | no disponible | Apache-2.0 | safetensors | Base de propósito general |
| Modelos de 4B en GGUF (familia Qwen) | ~4 B | no disponible | Apache-2.0 | GGUF | Propósito general |

La comparación más directa es con el propio Qwen3.5-4B: V19 AI mejora en las tareas de dominio (score 94,8 frente a 61,6 en gobernanza) a costa de especialización. No se dispone de datos de benchmarks generales para comparar con otras alternativas de 4B.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de las tareas de gobernanza y soporte de V19 no está medido y probablemente sea inferior al base.
- Los benchmarks publicados son internos y provienen del mismo generador sintético que el entrenamiento; no son comparables con evaluaciones estándar.
- Solo soporta inglés según la model card.
- Riesgo de alucinación en dominios ajenos a su entrenamiento; el autor declara cero IDs inventados en su prueba, pero solo en ese contexto.
- Es advisory: no debe usarse como autoridad de aprobación ni para ejecutar acciones; el motor determinista de V19 sigue siendo la autoridad.
- Longitud de contexto no documentada, lo que limita la planificación de despliegues con entradas largas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende de las reglas y el ecosistema de V19 para aportar valor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/visionxixlabs19/v19-ai-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
