# systemonedev/kenning-large-v0.4

## Resumen

Kenning-large-v0.4 es un modelo de decisión de tipo "System One" desarrollado por systemonedev. No es un modelo generativo: dado un estado del programa (por ejemplo, el contenido de un ticket o un registro JSON) y un conjunto de preguntas tipadas (sí/no, elección múltiple o puntuación), devuelve respuestas tipadas con probabilidades calibradas en un único pase hacia delante. Se construye sobre el cross-encoder `MoritzLaurer/deberta-v3-large-zeroshot-v2.0-c` y se afina específicamente para clasificación zero-shot y toma de decisiones automatizada.

El modelo resuelve el problema de las decisiones binarias o de elección con umbral de confianza en pipelines de automatización: en lugar de generar texto libre, evalúa cada respuesta candidata contra el estado y aplica un softmax con temperaturas ajustadas por tipo de pregunta. Con 435 millones de parámetros y un tamaño de repositorio de 0,9 GB, está pensado para ejecutarse en CPU o en GPU de consumo con latencias de decenas de milisegundos.

Su relevancia actual radica en la combinación de calibración explícita (ECE de 0,025 en datos de entrenamiento) y velocidad (34 ms de latencia p50 en el benchmark general), lo que lo hace adecuado para decisiones de guardarraíl, enrutamiento o filtrado donde no se necesita generación de texto sino una probabilidad fiable. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3-large (transformer) |
| Parametros totales | 435.063.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por par (estado, respuesta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: cada respuesta candidata se puntúa conjuntamente con el estado de entrada, y la distribución de cada pregunta se obtiene como `softmax(scores / T)` con temperaturas ajustadas por tipo de pregunta (`score`: 1,1618; `choice`: 1,2214; `noul`: 1,2214). El límite es de 512 tokens por par (estado, respuesta), por lo que estados más largos se truncan.

El entrenamiento combina datos públicos y sintéticos: 2.000 filas de `fancyzhx/amazon_polarity` (Apache-2.0), 3.000 de `clinc/clinc_oos` (CC-BY-3.0), 20.000 de `nyu-mll/multi_nli` (excluyendo el género de ficción), 2.000 de `google/civil_comments` (CC0-1.0) y dos conjuntos sintéticos generados por Qwen2.5-7B-Instruct (1.985 y 2.793 filas). Además, se aplicó destilación: cada etiqueta se mezcló al 50% con las probabilidades soft de `Cloudflare/clef-flash` (Apache-2.0). La calibración se ajustó sobre datos reservados del pool de entrenamiento.

## Capacidades

- Clasificación zero-shot con preguntas tipadas: sí/no (`noul`), elección múltiple (`choice`) y puntuación (`score`).
- Devolución de probabilidades calibradas en un único pase hacia delante.
- Evaluación de evidencia, sentimiento, toxicidad, prompt injection, intención y tema en texto.
- Decisiones sobre conversaciones (0,958 de precisión en el benchmark general).
- Decisiones de agente: coincidencia de llamada a herramienta, si debe llamarse a una función y si la tarea se completó (0,553 de media).
- Evaluación de reglas sobre registros JSON con números y fechas (0,535).
- Detección de fallos en logs y servicios (0,290).
- No genera texto; no soporta tool calling en el sentido generativo ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket, responder preguntas sí/no como "¿es sobre facturación?" o "¿requiere intervención humana?" con probabilidad calibrada, usando el umbral 0,9/0,1 para automatizar decisiones sin revisión.
- Filtrado de prompt injection: clasificar entradas de usuario como maliciosas o no antes de pasarlas a un LLM generativo, aprovechando la precisión de 0,754 en la familia de texto del benchmark general.
- Moderación de comentarios: evaluar toxicidad y sentimiento en textos cortos con latencia de 34-49 ms, adecuado para filtrar en tiempo real.
- Clasificación de intención en asistentes: usar preguntas `choice` para mapear una utterance a una de varias intenciones predefinidas, con la ventaja de que el modelo devuelve una distribución completa en lugar de una sola etiqueta.
- Guardarraíl de agentes: comprobar si una llamada a herramienta propuesta coincide con la esperada o si una tarea se ha completado, aunque con la advertencia de que el rendimiento en pasos de agente es de 0,553.
- Detección de phishing en correos: clasificar correos como amenaza o no, con la salvedad de que en el conjunto de phishing la precisión fue de 0,78-0,82 y ningún amenaza se cerró automáticamente como negativa.
- Verificación de reglas simples sobre JSON: evaluar condiciones numéricas o de fecha en registros estructurados, aunque el rendimiento en esta familia es bajo (0,535) y requiere validación sobre datos propios.

## Benchmarks y rendimiento

Resultados en el benchmark general (`systemone bench --suite general`, 1.328 ítems reservados, 30 preguntas en 7 familias, precisión macro):

| Familia | kenning-large-v0.4 | Cloudflare clef-flash |
|---|---|---|
| Todas las 30 preguntas | 0,625 | 0,813 |
| Texto (14 preguntas) | 0,754 | 0,841 |
| Conversaciones (1) | 0,958 | 1,000 |
| Calidad de respuesta (2) | 0,377 | 0,447 |
| Decisiones de agente (3) | 0,553 | 0,793 |
| Registros JSON (7) | 0,535 | 0,857 |
| Tablas (1) | 0,480 | 0,860 |
| Logs (2) | 0,290 | 0,740 |
| Latencia p50 | 34 ms | 149 ms |

Resultados en datos reservados del pool de entrenamiento:

| | accuracy | Brier | ECE |
|---|---|---|---|
| Zero-shot (antes de entrenar) | 0,670 | 0,409 | 0,182 |
| Entrenado | 0,927 | 0,040 | 0,025 |
| Entrenado + calibrado | 0,927 | 0,038 | 0,049 |

Resultados en suites de correo electrónico (nunca usadas en entrenamiento):

| Suite | Ítems | Accuracy | Brier | ECE | Automatizado | Amenazas cerradas | Latencia p50 |
|---|---|---|---|---|---|---|---|
| Modern emails 2 (reservado) | 20 | 0,750 | 0,151 | 0,186 | 20% | 0 | 47 ms |
| Modern emails | 20 | 1,000 | 0,024 | 0,106 | 70% | 0 | 49 ms |
| Phishing dataset | 50 | 0,780 / 0,820 | 0,151 | 0,211 | 44% | 0 | 88 ms |
| Layouts (4 formas) | 200 | 0,780 / 0,760 / 0,760 / 0,760 | 0,151 | 0,211 | 38% | 0 | 58 ms |
| Out of domain | 180 | 0,917 / 0,583 / 0,867 | 0,086 | 0,172 | 30% | 1 | 48 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: con 435 millones de parámetros en fp32, aproximadamente 1,7 GB; en fp16, unos 0,9 GB; en cuantización de 8 bits, alrededor de 0,5 GB (estimación, no confirmada en la información disponible).
- GPU recomendadas: el autor reporta ejecución en una RTX 3090; cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU según la model card.
- Opciones de despliegue: `systemone-client[local]` con `Kenning.from_pretrained`, o el servicio `kenning` de SystemOne Builder con endpoint `POST /v1/systemone` mediante `systemone.Client`.
- Latencia: 34 ms p50 en el benchmark general y 47-88 ms p50 en las suites de correo, medidos en una RTX 3090; el modelo es determinista (5/5 idéntico en repeticiones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kenning-large-v0.4 | 435 M | 512 tokens por par | 0,625 (30 preguntas) | Apache-2.0 | Hugging Face |
| Cloudflare clef-flash | no disponible | no disponible | 0,813 (30 preguntas) | Apache-2.0 | Hugging Face |
| TypeSafe Jev | no disponible | no disponible | no disponible en esta ficha | no disponible | mencionado en docs de Kenning |

El modelo base `MoritzLaurer/deberta-v3-large-zeroshot-v2.0-c` (MIT) es el punto de partida; Kenning lo supera en calibración y velocidad para decisiones tipadas, pero queda por detrás de Clef en estado estructurado. La comparativa con TypeSafe Jev está en la documentación de Kenning, no en la información disponible.

## Limitaciones y advertencias

- El estado estructurado es el punto débil: reglas sobre registros, números y fechas, tablas, pasos de agente y logs puntúan entre 0,29 y 0,55 en el benchmark general, frente a 0,74-0,86 de Clef.
- Límite de 512 tokens por par (estado, respuesta): estados más largos se truncan, por lo que decisiones que dependen del final de un log o documento largo no se ven.
- La calibración se ajustó sobre la distribución de entrenamiento; las probabilidades en otros datos son solo puntuaciones hasta recalibrar con `systemone calibrate` sobre datos etiquetados propios.
- Los juicios de calidad de respuesta (si una respuesta es útil o correcta) son difíciles para el modelo (0,377) y también para Clef (0,447).
- En el conjunto de phishing, una amenaza se cerró automáticamente como negativa en la suite out-of-domain; no debe usarse para cierre automático de amenazas sin revisión.
- No genera texto ni soporta razonamiento multi-paso; no es un sustituto de un LLM generativo.
- Los idiomas soportados no están declarados en la información disponible.
- Antes de dejar que el modelo actúe automáticamente, el autor recomienda evaluarlo y recalibrarlo sobre datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/systemonedev/kenning-large-v0.4
- Repositorio SystemOne Builder: https://github.com/systemonedev/systemone-builder
- Documentación de Kenning: https://github.com/systemonedev/systemone-builder/blob/main/docs/kenning.md
- Guía para entrenar para un problema propio: https://github.com/systemonedev/systemone-builder/blob/main/docs/kenning.md#train-for-your-own-problem
- Resultados del suite general: https://github.com/systemonedev/systemone-builder/blob/main/docs/kenning.md#general-suite---suite-general-the-headline
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0-c
- Modelo profesor de destilación: https://huggingface.co/Cloudflare/clef-flash
