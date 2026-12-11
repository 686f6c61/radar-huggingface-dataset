# PunkyTiger/Superion-S1

## Resumen

Superion S1 es un modelo de decisión ("decision model") desarrollado por PunkyTiger (Punky Tiger Labs), afinado a partir de google/gemma-4-26B-A4B-it. No es un modelo generativo de chat: su función es recibir un texto y un conjunto de preguntas tipadas y devolver, en una sola llamada, una probabilidad calibrada por pregunta, sin generar texto. El objetivo es sustituir los pipelines frágiles de "LLM como clasificador" (pedir al modelo que escriba una respuesta, parsearla y confiar en que la confianza signifique algo) por una interfaz determinista cuyos resultados pueden entrar directamente en una condición `if`.

El modelo se distribuye exclusivamente como API alojada; no se publican pesos. Internamente se sirve sobre Gemma 4 26B-A4B con expertos cuantizados a INT4, y admite tres tipos de pregunta: `noul` (sí/no), `choice` (entre 2 y 255 opciones) y `score` (entre 2 y 16 niveles ordenados). Está orientado a clasificación de texto en inglés, moderación de contenido, enrutamiento de LLM, triaje de tickets, puntuación de leads y clasificación de intenciones.

Su relevancia actual radica en el enfoque "System One": decisiones rápidas, de menos de un segundo por petición, con probabilidades reproducibles dentro de una versión fijada del modelo y con contexto de hasta 32K tokens por pregunta. Según el autor, ocupa el primer puesto de 214 modelos en el benchmark público S1MB English v1 (12 de noviembre de 2026), con una media de tarea de 75,06 y un Borda de 89,82.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de google/gemma-4-26B-A4B-it), con expertos en INT4 |
| Parámetros totales | 26B (heredado del modelo base) |
| Parámetros activos | 4B (heredado del modelo base, sufijo A4B) |
| Longitud de contexto | Hasta 32K tokens por pregunta |
| Tipos de cuantización | INT4 en expertos (versión servida: `superion-s1-v6-int4e-vllm-kv1@sha256:e6dc49dc`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `superion-s1-api-terms` (licencia propia, enlazada en punkytigerlabs.com/s1/terms) |
| Formato de pesos | No disponible; solo se distribuye como API, sin pesos publicados |

## Arquitectura y entrenamiento

Superion S1 se construye mediante fine-tuning sobre google/gemma-4-26B-A4B-it, un modelo Mixture of Experts con 26B parámetros totales y 4B activos. La versión servida emplea cuantización INT4 en los expertos y se ejecuta sobre vLLM con una versión fijada por hash (`@sha256:e6dc49dc`), lo que garantiza determinismo: la misma petición contra la misma versión devuelve las mismas probabilidades.

El modelo no genera texto; produce directamente probabilidades calibradas por pregunta, lo que elimina el parseo de salidas y las etiquetas alucinadas. El autor no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La evaluación se realiza sobre S1MB English v1, un conjunto de 137 benchmarks de clasificación con decisiones tipadas (`noul`, `choice`, `score`).

## Capacidades

- Clasificación zero-shot con preguntas tipadas: sí/no (`noul`), elección entre 2 y 255 opciones (`choice`) y puntuación ordinal en 2 a 16 niveles (`score`).
- Salida de probabilidades calibradas por pregunta, aptas para umbralizar directamente en código.
- Múltiples decisiones en una sola llamada sobre el mismo texto (intención, urgencia, sentimiento, reembolso, etc.), pagando el texto una sola vez.
- Contexto de hasta 32K tokens por pregunta.
- Respuestas deterministas dentro de una versión fijada del modelo, orientadas a auditoría y reproducibilidad.
- Formato de respuesta estándar System One con `choice`, `score`, `confidence`, `legend` y `request_id`.
- Latencia inferior a un segundo por petición, sin tokens de salida facturables.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso como tal; su función es la decisión clasificatoria.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket y preguntar en una sola llamada si requiere reembolso, el sentimiento y la urgencia; con umbrales sobre las probabilidades se enruta automáticamente a la cola adecuada.
- Moderación de contenido: clasificar mensajes de usuario con preguntas `noul` y `choice` sobre categorías de riesgo, usando la probabilidad calibrada para decidir entre bloqueo automático, revisión humana o publicación.
- Enrutamiento de LLM (LLM router): decidir qué modelo o pipeline atenderá una consulta según la intención y complejidad detectadas, con una decisión de menos de un segundo antes de invocar el modelo generativo.
- Guardrails de agentes: comprobar antes de ejecutar una acción si la petición del usuario cumple ciertos criterios (por ejemplo, si solicita una operación destructiva o si contiene datos sensibles), actuando como filtro determinista.
- Puntuación de leads: asignar un `score` ordinal al interés de un contacto a partir de su mensaje o formulario, con niveles ordenados que alimentan la priorización comercial.
- Clasificación de intenciones en asistentes conversacionales: mapear cada turno del usuario a una de hasta 255 intenciones predefinidas con una única llamada, sin coste de generación.
- Análisis de voz del cliente a escala: procesar grandes volúmenes de reseñas o encuestas con varias preguntas por documento y contexto largo, aprovechando el plan gratuito de 20 M tokens/día y el precio de 0,042 USD por millón de tokens de entrada con salida gratuita.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Benchmark | Métrica | Valor | Posición |
|---|---|---|---|
| S1MB English v1 (137 benchmarks, split test) | Task Average | 75,06 | #1 de 214 (12 nov 2026) |
| S1MB English v1 (137 benchmarks, split test) | Borda | 89,82 | #1 de 214 (12 nov 2026) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Al distribuirse solo como API, no hay requisitos de hardware para el usuario final; la inferencia se ejecuta en la infraestructura del proveedor.
- El modelo servido se ejecuta sobre vLLM con expertos en INT4; el autor no publica la GPU concreta utilizada.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: API alojada en `https://api.punkytigerlabs.com/v1/systemone`; el autor menciona instancias dedicadas bajo contrato. SDKs disponibles en GitHub.
- Latencia y throughput: latencia inferior a un segundo por petición según el autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia del ecosistema, cabría contrastar con clasificadores zero-shot dedicados (por ejemplo, modelos de la familia DeBERTa o clasificadores NLI) y con el uso de LLM generativos como clasificadores, pero no se han publicado métricas comparativas en la información disponible.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superion S1 | 26B totales / 4B activos | 32K por pregunta | Decision model con probabilidades calibradas | `superion-s1-api-terms` | Solo API |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- No genera texto: no sirve para tareas generativas, resumen, redacción ni razonamiento multi-paso.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tratarse con cautela.
- No se publican pesos ni detalles de entrenamiento (tokens, composición del dataset, alineamiento), lo que limita la reproducibilidad y la auditoría externa.
- La licencia `superion-s1-api-terms` es propia y restringe el uso; es necesario revisar los términos antes de un despliegue comercial.
- El determinismo solo se garantiza dentro de una versión fijada del modelo; cambiar de versión puede alterar las probabilidades y romper automatizaciones.
- El modelo base Gemma puede arrastrar sesgos presentes en sus datos de entrenamiento; el autor no documenta evaluaciones de sesgo.
- Dependencia de un proveedor externo (API alojada): latencia, disponibilidad y precio quedan sujetos al servicio.
- Las probabilidades calibradas no eliminan el riesgo de error; se recomienda umbralizar con margen y derivar casos dudosos a revisión humana.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/PunkyTiger/Superion-S1
- Leaderboard S1MB: https://huggingface.co/datasets/hotchpotch/s1mb-result
- Dataset S1MB English v1: https://huggingface.co/datasets/hotchpotch/S1MB-english-v1
- Registro y clave API: https://punkytigerlabs.com/s1/#signup
- Documentación: https://punkytigerlabs.com/s1/docs
- Demo en vivo: https://huggingface.co/spaces/ZamnaMx/superion-s1-demo
- SDKs en GitHub: https://github.com/PunkyTigerLabs/superion-s1
- Términos de licencia: https://punkytigerlabs.com/s1/terms
- Contacto para modelos personalizados: alvaro.lopez@punkytigerlabs.com
