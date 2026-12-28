# StatsGary/deberta-v3-base-squad2-extractive-qa

## Resumen

StatsGary/deberta-v3-base-squad2-extractive-qa es un modelo de respuesta de preguntas extractiva en inglés, obtenido por ajuste fino (fine-tuning) de microsoft/deberta-v3-base sobre 80.000 preguntas del conjunto SQuAD 2.0. Dada una pregunta y un pasaje de texto, el modelo devuelve el fragmento exacto del pasaje que contiene la respuesta, o indica que no hay respuesta cuando el pasaje no la incluye.

El autor (StatsGary) lo publica como tutorial dentro de la serie hug-and-tune (cuaderno 13), con una evaluación detallada e intervalos de confianza por bootstrap. Con 183.833.090 parámetros y un repositorio de 0,7 GB en formato safetensors, es un modelo base de tamaño medio pensado para tareas de QA extractiva sobre textos cortos o medianos.

Su relevancia actual es de referencia didáctica y de línea base reproducible: documenta el proceso completo de ajuste con un solo paso sobre 80.000 preguntas, compara sistemáticamente contra un modelo de referencia (RoBERTa-base SQuAD 2.0 de deepset) y publica resultados tanto en SQuAD 2.0 como en un dominio distinto (COVID-QA), lo que permite calibrar expectativas sobre transferencia de dominio antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2/DeBERTa-v3-base (transformer encoder, atención desenredada), modelo base microsoft/deberta-v3-base |
| Parametros totales | 183.833.090 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de 384 tokens y stride 128; máximo nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; se puede cuantizar con herramientas estándar de transformers/bitsandbytes, no documentado por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Arquitectura encoder de tipo DeBERTa-v3-base, fine-tuned para question answering extractivo con dos cabezas estándar (inicio y fin del span) y detección de pregunta sin respuesta. El ajuste se hizo en una sola pasada sobre 80.000 preguntas de entrenamiento de SQuAD 2.0, con ventanas de 384 tokens y stride 128, optimizador AdamW, learning rate 3e-05 (10 % de warm-up y decaimiento lineal), tamaño de lote 16 y precisión fp16. El entrenamiento completo duró 57 minutos en una única GPU T4.

El umbral de "sin respuesta" se ajustó en una mitad del conjunto de desarrollo (partición por artículo) y se evaluó en la otra mitad: en la evaluación del autor se predice "no answer" cuando (puntuación de no-answer − puntuación del mejor span) > −2,156. El modelo no incluye innovaciones adicionales propias (ni RLHF/DPO ni decodificación especulativa); es un fine-tuning supervisado clásico con protocolo de validación documentado.

## Capacidades

- Respuesta de preguntas extractiva en inglés: devuelve el span del pasaje que responde a la pregunta.
- Detección de preguntas sin respuesta (SQuAD 2.0), con umbral configurable.
- Manejo de pasajes más largos que la ventana mediante ventanas solapadas (384 tokens, stride 128).
- Integración directa con `pipeline("question-answering")` de transformers (`handle_impossible_answer=True`).
- No soporta tool calling, function calling ni uso como agente.
- No soporta generación de texto libre, razonamiento multi-paso, visión ni audio.
- Solo inglés (tag `en`), sin capacidades multilingües documentadas.

## Casos de uso

- Búsqueda de respuestas dentro de documentación técnica en inglés: dado un fragmento de manual o README y una pregunta concreta ("¿qué parámetro controla el timeout?"), el modelo devuelve el span exacto, adecuado por su ventana de 384 tokens con solapamiento para dividir la documentación en trozos.
- Extracción de campos en formularios o contratos en inglés: se formula la pregunta ("¿cuál es la fecha de inicio del contrato?") sobre el párrafo relevante y se obtiene el valor literal sin necesidad de generación.
- Verificación de citas y soporte documental: el modelo autoriza o rechaza una afirmación buscando el span que la respalda, útil como componente de pipelines de evaluación de RAG.
- Filtrado de preguntas sin respuesta en asistentes sobre base documental: la detección de "no answer" (F1 0,901 en preguntas sin respuesta de SQuAD 2.0) permite derivar a un humano o a otra etapa del pipeline.
- Clasificación y enrutado de consultas de soporte: identificar si una consulta puede responderse con la FAQ disponible antes de invocar un modelo generativo más costoso.
- Línea base educativa para experimentos de QA: el notebook de la serie hug-and-tune sirve como plantilla reproducible para fine-tuning sobre SQuAD 2.0 con un único entrenamiento de 57 minutos en T4.
- Extracción sobre texto científico en inglés (con cautela): útil para preguntas concretas sobre fragmentos de papers, aunque el rendimiento cae notablemente en dominios especializados (ver benchmark COVID-QA).

## Benchmarks y rendimiento

SQuAD 2.0, mitad de test del dev set (5.956 preguntas; partición por artículo para evitar fuga), intervalos de confianza al 95 % por bootstrap:

| Sistema | EM | F1 (IC 95 %) | F1 con respuesta | F1 sin respuesta |
|---|---|---|---|---|
| Always no answer | 0,485 | 0,485 (0,473–0,497) | 0,000 | 1,000 |
| Best-overlapping sentence | 0,002 | 0,104 (0,100–0,108) | 0,201 | 0,000 |
| DeBERTa-v3-base fine-tuned (este modelo) | 0,834 | 0,863 (0,855–0,871) | 0,828 | 0,901 |
| RoBERTa-base SQuAD 2.0 (deepset, referencia) | 0,803 | 0,833 (0,824–0,842) | 0,787 | 0,881 |

Diferencia frente a la referencia: F1 +0,030 con IC 95 % +0,022 a +0,039. Errores en la mitad de test: 287 preguntas sin respuesta contestadas, 281 spans parcialmente correctos, 364 preguntas con respuesta respondidas como "sin respuesta" y 59 spans erróneos.

COVID-QA (800 preguntas expertas sobre papers completos de COVID-19, dominio no visto en entrenamiento):

| Sistema | EM | F1 (IC 95 %) |
|---|---|---|
| Always no answer | 0,000 | 0,000 |
| Best-overlapping sentence | 0,005 | 0,310 (0,289–0,330) |
| DeBERTa-v3-base fine-tuned (este modelo) | 0,291 | 0,505 (0,477–0,534) |
| DeBERTa-v3-base fine-tuned, forzado a responder | 0,301 | 0,526 (0,499–0,555) |
| RoBERTa-base SQuAD 2.0 (deepset, referencia) | 0,281 | 0,487 (0,456–0,516) |
| RoBERTa-base SQuAD 2.0 (deepset), forzado a responder | 0,296 | 0,521 (0,491–0,550) |

La caída de F1 de 0,828 (SQuAD, con respuesta) a 0,526 (COVID-QA, forzado a responder) cuantifica la brecha de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8–1,2 GB solo para pesos; en fp16 o bf16, alrededor de 0,4 GB de pesos, con 1–2 GB totales considerando activaciones para ventanas de 384 tokens.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el propio autor entrenó en una T4, y la inferencia funciona en GPU consumer de gama baja y media (GTX 1650, RTX 3060, RTX 4090 sobrada).
- Cabe en GPU consumer sin cuantización en fp16/bf16; en CPU también es viable para volumen moderado, aunque con mayor latencia.
- Opciones de despliegue: `pipeline("question-answering")` de transformers, servidores TGI o vLLM (compatibilidad estándar de encoder en transformers; no documentada por el autor para este modelo), ONNX Runtime, o despliegue en Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la información proporcionada. El único dato temporal publicado es el entrenamiento (57 minutos en una T4 para 80.000 preguntas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrenamiento | F1 SQuAD 2.0 (test half, del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/deberta-v3-base-squad2-extractive-qa | 183,8 M | Ventanas de 384 tokens, stride 128 | 0,863 | CC BY-SA 4.0 | Hugging Face |
| deepset/roberta-base-squad2 | no disponible en la información proporcionada | no disponible | 0,833 | no disponible en la información proporcionada | Hugging Face |
| DeBERTa-v3-base de Microsoft (base model) | no disponible (modelo base) | no disponible | no aplica (sin ajuste a SQuAD 2.0) | MIT | Hugging Face |

## Limitaciones y advertencias

- Exclusivamente extractivo: solo copia un span del pasaje; no puede combinar hechos, contar ni razonar entre varios pasajes.
- Desplazamiento de dominio: F1 cae de 0,828 (SQuAD con respuesta) a 0,526 (COVID-QA forzado a responder); en texto científico o biomédico hay que validar con documentos propios.
- Errores confiados: algunos spans erróneos y respuestas a preguntas sin respuesta obtienen puntuaciones altas; no se debe usar la respuesta sin mostrar el pasaje que la respalda.
- Solo inglés: cualquier uso con textos en castellano u otros idiomas requiere otro modelo.
- Licencia CC BY-SA 4.0: se permite uso comercial, pero obliga a atribución y a compartir bajo la misma licencia las obras derivadas que se realicen con el modelo; hay que revisar el cumplimiento antes de producción.
- El umbral de evaluación del autor (−2,156) no coincide con la regla `handle_impossible_answer` del pipeline de transformers, por lo que los resultados pueden variar ligeramente.
- El modelo base (microsoft/deberta-v3-base, MIT) tiene su propia licencia; el conjunto SQuAD 2.0 también es CC BY-SA 4.0.
- Sesgos: no disponible en la información proporcionada; no hay auditoría de sesgos documentada.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/deberta-v3-base-squad2-extractive-qa
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Serie de tutoriales del autor: https://github.com/StatsGary/hug-and-tune
- Conjunto de datos SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Paper de SQuAD 2.0: Rajpurkar, Jia y Liang, *Know What You Don't Know: Unanswerable Questions for SQuAD*, ACL 2018
- Paper de DeBERTa-v3 (He et al.) citado por el autor: no se proporciona enlace directo en la información disponible
- COVID-QA (Möller et al., 2020): no se proporciona enlace directo en la información disponible
