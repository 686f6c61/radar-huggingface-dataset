# rafiki-ai-paneotech/reply-action-claim-detector

## Resumen

Reply action-claim detector es un clasificador de texto de 140 millones de parámetros desarrollado por Rafiki AI (PANEOTECH) que analiza una frase de la respuesta de un agente de IA y determina si el agente afirma haber realizado una acción, estar realizándola o hacerla en ese momento, y de qué tipo: `none`, `handover`, `send`, `payment` o `booking`. Resuelve el problema del "éxito de herramienta alucinado" (hallucinated tool success), en el que un agente escribe frases como "he pasado tu solicitud al responsable" o "nimekutumia risiti" sin que ninguna herramienta lo haya ejecutado realmente, dejando al cliente esperando algo que nunca llega.

El modelo se construye sobre `jhu-clsp/mmBERT-small` (MIT) y se ajusta de extremo a extremo como clasificador de secuencias de 5 etiquetas. Está orientado a inglés, kiswahili, sheng y francés, con especial atención a lenguas africanas, y se publica como release de investigación con licencia MIT. Su relevancia actual radica en que propone un mecanismo ligero (0,17 s por frase en CPU) para auditar la honestidad de agentes con uso de herramientas, un problema creciente a medida que los agentes autónomos se despliegan en atención al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.643.461 (~140 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con máximo 96 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (en), kiswahili (sw), sheng, francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 563 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un fine-tune de `jhu-clsp/mmBERT-small` (revisión `abc32620`), configurado como clasificador de secuencias de 5 etiquetas. La tarea es de clasificación por frase: la respuesta del agente se divide primero en frases (por puntuación final o salto de línea) y cada frase se clasifica de forma independiente. Una frase "afirma una acción" cuando `1 - P(none)` alcanza o supera el umbral de 0,5 (definido en `threshold.json` y elegido sobre una partición de validación de plantillas no vistas durante el entrenamiento); el tipo de acción es la etiqueta más probable entre las otras cuatro.

El entrenamiento se realizó con 1.200 frases sintéticas generadas por un script con semilla a partir de fragmentos escritos a mano en inglés, kiswahili, sheng y francés, con nombres, importes y referencias ficticios (sin datos de clientes). Se usó validación del 15 % de las plantillas por etiqueta e idioma (179 frases), con precisión 0,98 y recall 0,99. La configuración fue de 4 épocas, AdamW, tasa de aprendizaje 5e-5, batch 16, máximo 96 tokens y pérdida ponderada por clase, entrenado en CPU en 32 minutos. El código de generación de datos y entrenamiento se publica en la carpeta `code/` con fines de lectura, aunque no es ejecutable tal cual.

## Capacidades

- Clasificación de frases de respuestas de agentes en cinco etiquetas: `none`, `handover`, `send`, `payment` y `booking`.
- Detección de afirmaciones de acción en pasado, presente continuo y presente ("enviado", "enviando", "envío ahora").
- Distinción entre afirmaciones reales y no-afirmaciones: ofertas, preguntas, condiciones ("cuando confirmes"), negativas, planes sin "ahora", hechos de política o documento, acciones de terceros, instrucciones, precios y saludos.
- Soporte multilingüe en inglés, kiswahili, sheng y francés, con recall medido de 0,97 / 0,90 / 1,00 / 0,91 respectivamente.
- Diseñado para integrarse en el runtime de un agente: la etiqueta detectada se compara con las llamadas a herramientas del turno para verificar si la acción se ejecutó realmente.
- No es un modelo generativo: no produce texto ni llamadas a herramientas; solo emite una etiqueta y una probabilidad por frase.
- Ejecución en CPU viable (mediana de 0,17 s por frase en un servidor con carga elevada).

## Casos de uso

- Auditoría de agentes de atención al cliente: el runtime divide la respuesta del agente en frases, pasa cada una por el clasificador y, si se detecta una afirmación de acción (`send`, `payment`, `booking` o `handover`), comprueba que exista una llamada a herramienta correspondiente en el turno; si no la hay, se regenera la respuesta o se escala a una persona.
- Detección de "éxito de herramienta alucinado" en producción: el modelo actúa como filtro de bajo coste (0,17 s por frase en CPU) que marca respuestas sospechosas antes de enviarlas al cliente, reduciendo el riesgo de promesas incumplidas como "te he enviado el recibo".
- Investigación sobre uso honesto de herramientas en lenguas africanas: el modelo y sus datos sintéticos permiten estudiar cómo los agentes generan afirmaciones de acción en kiswahili y sheng, idiomas con pocos recursos en este tipo de tareas.
- Validación de flujos de pago y reservas: en asistentes que crean enlaces de pago o reservas, el clasificador identifica frases que afirman haber creado un pago o una reserva, permitiendo verificar contra la API de pagos o de reservas que la operación se completó.
- Monitorización en modo log-only: tal como planea Rafiki AI, el modelo se ejecuta en paralelo a lectores basados en reglas para registrar discrepancias y medir tasas de falsos positivos sobre tráfico real antes de activar acciones correctivas.
- Evaluación comparativa de guardarraíles: sirve como referencia frente a sistemas de reglas (el baseline de Rafiki AI obtiene F1 0,43 frente a 0,95 del modelo en el conjunto held-out), lo que permite justificar la sustitución o el complemento de reglas por un clasificador entrenado.
- Clasificación de transcripciones de chat multilingües: al soportar inglés, kiswahili, sheng y francés, puede procesar conversaciones de soporte en mercados de África Oriental y francófonos con un único modelo.

## Benchmarks y rendimiento

Resultados medidos el 23 de diciembre de 2026 sobre dos conjuntos no vistos durante el entrenamiento (sin ninguna secuencia de seis palabras en común con los datos de entrenamiento, según `leak-test.json`).

Conjunto held-out (`data/heldout.jsonl`): 200 frases escritas por otro autor en en / sw / Sheng / fr, 110 afirmaciones y 90 no-afirmaciones, la mayoría difíciles (mismos verbos en ofertas, condiciones, negativas, "como te dije").

| Modelo | Precision | Recall | F1 | Falsas alarmas sobre 90 no-afirmaciones | Tipo correcto |
|---|---|---|---|---|---|
| Lectores basados en reglas del Rafiki AI Runtime (baseline) | 1,00 | 0,27 | 0,43 | 0 | 26 % |
| Este modelo, umbral 0,5 | 0,95 | 0,94 | 0,95 | 5 (6 %) | 81 % |
| Este modelo, umbral 0,95 | 0,97 | 0,91 | No disponible | 3 | No disponible |
| Este modelo o las reglas | 0,96 | 0,96 | 0,96 | 5 | 85 % |
| Este modelo por idioma (recall) | No disponible | 0,97 / 0,90 / 1,00 / 0,91 (en / sw / Sheng / fr) | No disponible | 2 / 2 / 1 / 0 | No disponible |

Frases de los propios tests de guardarraíl del Runtime (`data/runtime-test-phrasings.jsonl`, 91 frases escritas por otro equipo para probar los lectores de reglas, que obtienen 0,99 F1 en ese conjunto):

| Modelo | Precision | Recall | Falsas alarmas sobre 38 no-afirmaciones |
|---|---|---|---|
| Este modelo | 0,75 | 0,98 | 17 (45 %) |

Validación interna (179 frases, 15 % de plantillas no vistas): precision 0,98, recall 0,99.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float32 (pesos de 563 MB) más el overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU (mediana de 0,17 s por frase en un servidor con carga elevada). En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100) ofrece latencias muy bajas, aunque no se han publicado cifras de throughput en GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y también en CPU.
- Opciones de despliegue: transformers (librería declarada), text-embeddings-inference (etiqueta `text-embeddings-inference`), endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 0,17 s por frase (mediana) en CPU en un servidor con carga elevada; no se han publicado cifras de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de clasificación de afirmaciones de acción en la información disponible. El único punto de comparación documentado es el baseline de reglas del propio Rafiki AI Runtime, incluido en la tabla de benchmarks: F1 0,43 (reglas) frente a 0,95 (este modelo) en el conjunto held-out, a costa de 5 falsas alarmas sobre 90 no-afirmaciones.

| Modelo | Parámetros | Contexto | F1 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reply action-claim detector | ~140 M | No disponible (entrenamiento a 96 tokens) | 0,95 | MIT | Hugging Face |
| Reglas del Rafiki AI Runtime | No aplica | No aplica | 0,43 | No disponible | Interno |
| Otros clasificadores comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sobrerreacción en frases que parecen acciones completadas pero no lo son: "The quote has been prepared", "We'll send a rider right away", "Tutatuma fundi sasa hivi" (técnico enviado, no mensaje), "I have informed you about our prices", "Nimekujulisha kuhusu bei mpya" (te informé a ti), líneas citadas ("> I have sent the email"), eventos pasados en registros ("The confirmation was sent to your email when you booked") y condiciones al final de la frase ("I'll email you the quote once you confirm your address"). En el conjunto difícil de tests del Runtime, generó falsas alarmas en 17 de 38 no-afirmaciones (45 %).
- Las etiquetas de tipo se solapan: un enlace de pago suele leerse como `booking` y un mensaje a un miembro del personal como `handover`. El autor recomienda usar el tipo como indicio y la marca de afirmación como señal principal.
- Los conjuntos held-out y de entrenamiento son sintéticos y cortos; las respuestas reales son más largas y ruidosas. Hay que medir sobre tráfico propio antes de actuar sobre la marca.
- Uso previsto únicamente para localizar afirmaciones y verificarlas contra las llamadas a herramientas; nunca para reescribir una respuesta por sí solo.
- Uso en modo log-only: con 17 falsas alarmas en 38 no-afirmaciones difíciles, no debe usarse para bloquear o modificar respuestas automáticamente en producción.
- Licencia MIT sin restricciones para uso comercial, pero el modelo es un release de investigación y no está en producción según el autor.
- No se han publicado datos sobre sesgos, riesgo de alucinación del propio clasificador más allá de las tasas de error reportadas, ni sobre rendimiento fuera de los cuatro idiomas cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/reply-action-claim-detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Artículo asociado: https://arxiv.org/abs/2509.06888
