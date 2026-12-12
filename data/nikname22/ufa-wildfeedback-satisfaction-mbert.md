# nikname22/ufa-wildfeedback-satisfaction-mbert

## Resumen

UFA WildFeedback satisfaction mBERT es un modelo de clasificación de texto multilingüe derivado de `google-bert/bert-base-multilingual-cased` (mBERT), ajustado por el usuario nikname22 para la tarea de clasificación de satisfacción en feedback de usuarios. El modelo clasifica cada mensaje en tres categorías: satisfacción (SAT), insatisfacción (DSAT) y ausencia de señal (sem sinal). El ajuste se realizó sobre el subconjunto `sat_dsat_annotation` del dataset `microsoft/WildFeedback`, en el contexto de un trabajo académico (INF01100, Grupo 16) cuyo código se publica en el repositorio UserFeedbackAnalysis.

La arquitectura es un encoder transformer BERT base multilingüe (12 capas, dimensión oculta 768) con una cabeza lineal de clasificación `nn.Linear(768, 3)` aplicada sobre el token `[CLS]`, en lugar del habitual `AutoModelForSequenceClassification`. El entrenamiento emplea cross-entropy sin ponderación, early stopping por macro F1 en validación y una partición estratificada del 12 % para test, con unidad de división por conversación y rol de usuario.

El modelo es relevante como ejemplo reproducible de clasificación de satisfacción multilingüe sobre feedback real, con protocolo experimental documentado y tres semillas por configuración. Su rendimiento es modesto (macro F1 medio de 0,5695 en la corrida oficial), lo que refleja la dificultad intrínseca de la tarea, especialmente en las clases SAT y DSAT. El repositorio ocupa 4,3 GB e incluye múltiples corridas (protocolo oficial, ablación y semillas heredadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base multilingüe con cabeza lineal `nn.Linear(768, 3)` sobre `[CLS]` |
| Parametros totales | no disponible (mBERT base: ~178 M según arquitectura estándar; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT; el entrenamiento usó `max_length` 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, pt (según metadatos); el encoder base es multilingüe |
| Licencia | apache-2.0 (pesos del encoder); corpus WildFeedback bajo ODC-By |
| Formato de pesos | safetensors (encoder y `classifier_head.safetensors`), tokenizer de transformers |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-multilingual-cased`, un encoder transformer de 12 capas con atención bidireccional y vocabulario multilingüe, y le añade una cabeza lineal de 768 a 3 dimensiones aplicada sobre la representación del token `[CLS]` (`last_hidden_state[:, 0]`). No se usa `AutoModelForSequenceClassification`, sino una exportación manual con `classifier_head.safetensors` y `label_map.json` (0 SAT, 1 DSAT, 2 sem sinal). La función de pérdida es cross-entropy sin ponderación de clases y el early stopping se realiza por macro F1 en validación.

El entrenamiento se realizó sobre el subconjunto `sat_dsat_annotation` de `microsoft/WildFeedback`, con partición estratificada `test_fraction=0.12`, unidad de división por conversación y rol de usuario. Se documentan dos configuraciones: la corrida oficial (protocolo 01/11) con 5000 muestras por clase, validación estricta y `val-size` 15000, y una ablación con techo de 10000 por clase (SAT limitado a ~5110). El entrenamiento se ejecutó en una RTX 4060 de 8 GB, con batch 16, `max_length` 128 y fp16. Se generaron tres semillas por configuración; la agregación de semillas no está cerrada en el protocolo y las medias son descriptivas.

## Capacidades

- Clasificación de texto en tres clases: satisfacción (SAT), insatisfacción (DSAT) y ausencia de señal (sem sinal).
- Procesamiento multilingüe heredado del encoder mBERT, con foco declarado en inglés y portugués.
- Análisis de feedback de usuario a nivel de mensaje individual, con unidad de evaluación por conversación.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Salida determinista de clasificación con etiquetas fijas definidas en `label_map.json`.

## Casos de uso

- Análisis de satisfacción en encuestas abiertas: el modelo clasifica respuestas de texto libre en SAT, DSAT o sin señal, permitiendo agregar métricas de satisfacción a partir de comentarios no estructurados en inglés y portugués.
- Monitorización de feedback en soporte al cliente: integrado en un pipeline que procesa transcripciones de conversaciones (rol de usuario) y etiqueta cada mensaje para detectar insatisfacción temprana y activar escalados.
- Investigación académica en PLN: sirve como baseline reproducible para experimentos de clasificación de satisfacción sobre WildFeedback, con protocolo y semillas documentados.
- Análisis de reseñas de producto: clasificación de reseñas cortas en portugués o inglés para segmentar opiniones positivas, negativas y neutras, con la cautela de la baja F1 en SAT y DSAT.
- Filtrado previo en pipelines de moderación o CX: uso como primera etapa para separar mensajes con señal de satisfacción de los que no la tienen (clase "sem sinal" con F1 ~0,91), reduciendo el volumen a analizar manualmente.
- Estudio comparativo de arquitecturas: el repositorio incluye corridas oficial y de ablación con distintas configuraciones de muestreo, útil para evaluar el efecto del balanceo de clases en tareas de clasificación desbalanceada.

## Benchmarks y rendimiento

Resultados de la corrida oficial (`protocol-5000`, 5000 por clase, strict, val 15000):

| Seed | n test | Precisión macro | Recall macro | Macro F1 | SAT F1 | DSAT F1 | sem sinal F1 | best epoch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 63000 | 0,5310 | 0,7932 | 0,5844 | 0,3607 | 0,4798 | 0,9127 | 2 |
| 1 | 62865 | 0,4914 | 0,7937 | 0,5414 | 0,3583 | 0,3927 | 0,8733 | 3 |
| 2 | 62920 | 0,5226 | 0,7873 | 0,5826 | 0,4399 | 0,4138 | 0,8941 | 1 |
| media | — | 0,5150 | 0,7914 | 0,5695 | — | — | — | — |

Resultados de la ablación (`ablation-perclass10000`, sin strict):

| Seed | n test | Precisión macro | Recall macro | Macro F1 | SAT F1 | DSAT F1 | sem sinal F1 | best epoch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 63000 | 0,5683 | 0,7927 | 0,6349 | 0,4875 | 0,4901 | 0,9270 | 1 |
| 1 | 62865 | 0,5373 | 0,7911 | 0,5971 | 0,4872 | 0,4086 | 0,8954 | 3 |
| 2 | 62920 | 0,5378 | 0,8141 | 0,6043 | 0,4536 | 0,4537 | 0,9055 | 1 |
| media | — | 0,5478 | 0,7993 | 0,6121 | — | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el encoder base (mBERT ~178 M parámetros) más la cabeza lineal; el repositorio completo ocupa 4,3 GB por acumular múltiples corridas y semillas.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM; el entrenamiento documentado se realizó en una RTX 4060 de 8 GB.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` (carga estándar del encoder más la cabeza desde `classifier_head.safetensors`), exportación a ONNX, y potencialmente vLLM o TGI para servir el encoder (aunque no está validado en la información).
- Latencia y throughput estimados: no disponibles. Con `max_length` 128 y batch 16 en RTX 4060, el entrenamiento fue viable, lo que sugiere inferencia en milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ufa-wildfeedback-satisfaction-mbert | no disponible (~178 M) | 512 | Clasificación 3 clases (SAT/DSAT/sin señal) | 0,5695 (oficial) | apache-2.0 | Hugging Face |
| bert-base-multilingual-cased (base) | ~178 M | 512 | Representación general | no aplica (no ajustado) | apache-2.0 | Hugging Face |
| Modelos de análisis de sentimiento multilingües genéricos | variable | variable | Sentimiento positivo/negativo/neutro | no disponible | variable | Hugging Face |

No se dispone de comparativas directas con otros modelos ajustados sobre WildFeedback en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: macro F1 medio de 0,5695 en la corrida oficial y 0,6121 en la ablación; las clases SAT y DSAT presentan F1 bajos (0,36-0,49), lo que limita su uso en producción sin revisión humana.
- Desbalanceo de clases: la clase "sem sinal" domina el rendimiento (F1 ~0,91) mientras SAT y DSAT son difíciles de separar.
- El campo `official_result` de los JSON es `false` hasta que el grupo valide los números para el artículo; los resultados deben tratarse como preliminares.
- La agregación de las tres semillas no está cerrada en el protocolo; medias y desviaciones son descriptivas.
- Las carpetas `seed-0`, `seed-1` y `seed-2` en la raíz corresponden a la ablación de 10k, no a la corrida oficial; usar `protocol-5000/seed-*` para el protocolo cerrado.
- Idiomas declarados: en y pt; el encoder base es multilingüe, pero el ajuste se realizó sobre un corpus concreto y el rendimiento en otros idiomas no está validado.
- Licencia: pesos bajo Apache-2.0, pero el corpus WildFeedback está bajo ODC-By y requiere citar el dataset en usos derivados.
- Riesgo de alucinación: al ser un clasificador, no genera texto; el riesgo se limita a clasificaciones erróneas, especialmente en mensajes ambiguos o sarcásticos.
- Sesgos: no documentados en la información disponible; el corpus WildFeedback puede introducir sesgos de dominio y de idioma.
- No apto para generación, razonamiento, código ni tareas fuera de la clasificación de satisfacción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikname22/ufa-wildfeedback-satisfaction-mbert
- Dataset WildFeedback: https://huggingface.co/datasets/microsoft/WildFeedback
- Dataset de resultados del protocolo: https://huggingface.co/datasets/pln-ufrgs/ufa-transformer-protocol-5000-runs
- Repositorio de código: https://github.com/JoaoVitorBaggio/UserFeedbackAnalysis
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
