# texellabs/texel-support-9b

## Resumen

Texel Support 9B es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen3.5-9B, desarrollado por Texel (texel.run), una plataforma de computación GPU onchain sobre Robinhood Chain. El adaptador está especializado en atención al cliente: responde preguntas sobre Texel a partir de su documentación pública, consulta el estado de la cartera del usuario (créditos, instancias, outputs y recibos) y abre tickets de soporte para incidencias y reclamaciones. La versión 2, publicada el 20 de noviembre de 2026, incorpora las funcionalidades lanzadas después de la versión 1: activos 3D, Texel Serverless, claves de API con límite de gasto por agente, pagos en $NVDA, $SPCX y $TEXEL, y las métricas en vivo de la página de Analytics.

El modelo no es un modelo de propósito general, sino un agente de soporte acotado a un dominio concreto que opera exclusivamente mediante seis herramientas (tool calling). Su diseño prioriza la fidelidad a las fuentes: el modelo responde a partir de las herramientas y no de memoria, y las herramientas de cartera son de solo lectura, de modo que el modelo no puede comprar, reembolsar, alquilar ni mover fondos. Esta restricción de diseño reduce el riesgo operativo en producción.

El adaptador tiene 58,2 millones de pesos entrenables (0,61% del total), se distribuye bajo licencia Apache 2.0 y está pensado para desplegarse junto al modelo base Qwen3.5-9B. Su relevancia actual radica en que ejemplifica el patrón de adaptadores LoRA especializados para agentes de soporte con tool calling verificado, entrenados con datos sintéticos generados por un profesor de pesos abiertos y evaluados con un juez automático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; atención completa en 8 capas y atención lineal en el resto |
| Parametros totales | 58,2 M entrenables en el adaptador (0,61% del base); total del base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 12.288 tokens; contexto máximo del base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16; cuantizaciones del base no especificadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer híbrido que combina 8 capas de atención completa con el resto de capas de atención lineal (flash-linear-attention 0.6.0 en el stack de entrenamiento). El LoRA tiene rango 32 y alpha 32, aplicado sobre las capas MLP de las 32 capas y sobre las proyecciones q, k, v y o de las 8 capas de atención completa, lo que suma 58,2 millones de pesos entrenables. El entrenamiento se realizó en bf16 con learning rate 2e-4 y schedule coseno, batches de 16, 1,2 épocas (109 pasos) y thinking desactivado; la pérdida cubre únicamente lo que el asistente escribe tras el último mensaje del usuario.

Los datos de entrenamiento consisten en 1.005 chats de soporte (1.441 ejemplos, 6,1 millones de tokens) y 75 chats reservados para evaluación. Cada chat parte de un escenario: preguntas sobre la documentación, consultas de cartera ficticias, reportes de bugs, reclamaciones, intentos de estafa o peticiones a rechazar, y conversación trivial. El lado del usuario lo generó un usuario simulado (DeepSeek V4.1 Flash) y las respuestas las produjo un profesor de pesos abiertos (Qwen3.8) operando con las herramientas reales. De 1.115 chats se descartaron 35 por comprobaciones de números o enlaces no respaldados por herramientas, confusión entre créditos y dólares, o respuestas que omitían una herramienta. Las fuentes se limitaron a las páginas públicas de texel.run leídas el 20 de noviembre de 2026. El entrenamiento completo duró 75 minutos a 1.356 tokens por segundo, con un pico de 22,4 GB en una NVIDIA A40, y la pérdida de evaluación bajó de 0,622 a 0,550.

## Capacidades

- Generación de texto conversacional en inglés para atención al cliente multi-turno.
- Tool calling con seis herramientas: `search_docs`, `get_credits`, `list_instances`, `list_outputs`, `list_receipts` y `open_ticket`.
- Recuperación aumentada sobre documentación pública (documentación, tarifas de GPU, precios de modelos, roadmap, changelog, recibos, blog y notas de soporte).
- Consulta de estado de cartera en modo solo lectura: saldo de créditos, outputs gratuitos restantes, depósitos pendientes de la cadena, instancias de GPU activas o cerradas en las últimas 24 horas, outputs generados (imágenes, vídeos, voces, activos 3D) y recibos sellados en Robinhood Chain.
- Apertura de tickets de soporte con tipo, resumen, detalles y cartera adjunta.
- Rechazo de peticiones fraudulentas o fuera de alcance (estafas, solicitudes no soportadas).
- Manejo de conversación trivial (small talk) dentro del contexto de soporte.
- No dispone de visión, audio, matemáticas avanzadas ni generación de código como capacidades destacadas; el modelo base podría tenerlas, pero el adaptador no las entrena.

## Casos de uso

- Atención al cliente automatizada en el chat de texel.run: el modelo gestiona conversaciones multi-turno sobre la plataforma, consultando la documentación en vivo mediante `search_docs` para responder con datos actualizados en lugar de memoria.
- Verificación de saldo y créditos: un usuario pregunta cuántos créditos le quedan o cuándo se acreditará un depósito; el modelo llama a `get_credits` y responde con el saldo, los outputs gratuitos restantes y los depósitos pendientes de confirmación en la cadena.
- Diagnóstico de instancias GPU: el usuario reporta que una instancia no arranca o que se cerró inesperadamente; el modelo consulta `list_instances` para devolver el estado de las instancias activas y las finalizadas en las últimas 24 horas.
- Seguimiento de outputs generados: consulta de imágenes, vídeos, voces o activos 3D producidos por la cartera en las últimas 24 horas, con su estado y precio, útil para verificar si un trabajo se completó y cuánto costó.
- Auditoría de recibos onchain: el usuario quiere comprobar si una hora de uso está sellada en Robinhood Chain; el modelo llama a `list_receipts` y devuelve los recibos más recientes indicando el estado de sellado.
- Gestión de incidencias y reclamaciones: cuando el usuario reporta un bug o presenta una queja, el modelo recopila el contexto y abre un ticket mediante `open_ticket` con la cartera adjunta, derivando al equipo humano.
- Filtrado de fraude y abuso: el modelo rechaza intentos de estafa o peticiones que impliquen mover fondos, ya que las herramientas de cartera son de solo lectura y el modelo no puede comprar, reembolsar, alquilar ni transferir.

## Benchmarks y rendimiento

Evaluación sobre 75 chats reservados, reproducidos desde el primer mensaje con las mismas herramientas y carteras ficticias, con un juez automático (DeepSeek V4 Pro) que califica la primera respuesta contra la fecha, la cartera y lo devuelto por las herramientas:

| Metrica | Qwen3.5-9B | Texel Support v1 | Texel Support v2 |
|---|---|---|---|
| Correcto | 45,3% | 66,7% | 69,3% |
| Parcialmente correcto | 36,0% | 24,0% | 21,3% |
| Incorrecto | 18,7% | 9,3% | 9,3% |
| Llama a las mismas herramientas que la respuesta de referencia | 34,7% | 85,3% | 74,7% |
| Supera las comprobaciones de reglas | 98,7% | 96,0% | 94,7% |

La versión 1 obtuvo un 77,8% de respuestas correctas en sus propios 72 chats reservados del 11 de noviembre de 2026; la caída en esta tabla se debe a que los chats evalúan funcionalidades lanzadas después de la versión 1.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en bf16 ocupa aproximadamente 0,5 GB; el modelo base Qwen3.5-9B en bf16 requiere del orden de 18 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: NVIDIA A40 (48 GB) para entrenamiento; para inferencia, A100, H100 o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con el base en bf16 o cuantizado; en GPUs de 8-12 GB requeriría cuantización agresiva del base.
- Opciones de despliegue: PEFT + Transformers (carga con `AutoModelForImageTextToText` y `PeftModel`), vLLM con soporte LoRA, TGI; llama.cpp y Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponible para inferencia; en entrenamiento se alcanzaron 1.356 tokens por segundo en una A40 con un pico de 22,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en soporte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Texel Support 9B (v2) | 58,2 M entrenables sobre Qwen3.5-9B | 12.288 tokens de entrenamiento | 69,3% correcto en 75 chats | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | no disponible | no disponible | 45,3% correcto en la misma evaluación | no disponible en la información | Hugging Face |
| Texel Support v1 | 58,2 M entrenables sobre Qwen3.5-9B | 12.288 tokens de entrenamiento | 66,7% correcto en la misma evaluación; 77,8% en su propio conjunto | Apache 2.0 | Hugging Face (revisión 56e3fe6) |

No se dispone de información sobre otros adaptadores de soporte al cliente comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: el modelo solo responde sobre Texel y su documentación pública; fuera de ese ámbito no es fiable.
- Idioma: entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: aunque el diseño fuerza el uso de herramientas, la evaluación muestra un 9,3% de respuestas incorrectas y un 21,3% parcialmente correctas; los números y enlaces deben validarse contra las herramientas.
- Dependencia de herramientas externas: el modelo requiere que las seis herramientas estén implementadas y devuelvan datos correctos; sin ellas, su comportamiento no está garantizado.
- Las herramientas de cartera son de solo lectura: el modelo no puede ejecutar compras, reembolsos, alquileres ni transferencias, y debe indicar al usuario dónde hacerlo.
- Requiere un system prompt específico con la definición de Texel, la fecha y hora y el estado de la cartera; sin él, el rendimiento puede degradarse.
- El adaptador se cargó con `AutoModelForImageTextToText` porque los pesos están bajo `language_model`; una carga incorrecta puede fallar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Los datos de entrenamiento son sintéticos y las carteras ficticias; el modelo puede no generalizar a patrones de usuario reales no representados en los escenarios.
- El contexto de entrenamiento es de 12.288 tokens; conversaciones más largas pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/texellabs/texel-support-9b
- Revisión de la versión 1: https://huggingface.co/texellabs/texel-support-9b/tree/56e3fe6eb8976e54e0f811f0d6f256489340a045
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base usado en entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B
- Plataforma Texel: https://texel.run
- Marketplace de GPU: https://texel.run/marketplace
- Recibo del entrenamiento: https://texel.run/receipts/2026-11-20T19
- Herramientas del modelo: `tools.json` en el repositorio de Hugging Face
