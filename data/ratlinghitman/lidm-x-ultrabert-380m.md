# ratlinghitman/lidm-x-ultrabert-380m

## Resumen

LIDM-X (UltraBERT-380M) es un modelo de decisión tipada (*typed-decision model*) en zero-shot desarrollado por el usuario ratlinghitman. A partir de un estado (texto o JSON), una pregunta y un conjunto de opciones escritas en lenguaje natural, devuelve una probabilidad calibrada para cada opción en una sola pasada de encoder, sin generación de texto. Está construido sobre el backbone dmis-lab/UltraBERT-380M, con 413 millones de parámetros reales según el archivo safetensors.

El modelo aborda tres tipos de pregunta: `choice` (elegir entre opciones en lenguaje natural), `noul` (pregunta sí/no que devuelve True o False) y `score` (niveles ordenados de menor a mayor). Su innovación principal es una arquitectura de dos pasadas: lee el estado y la pregunta una vez (pasada A) y cada opción por separado (pasada B), de modo que cada token de opción atiende a las claves y valores del estado en todas las capas del encoder. Esto evita que las opciones compitan por un presupuesto de secuencia y hace que el orden de las opciones no altere las puntuaciones.

Es relevante para tareas de clasificación zero-shot con esquemas nuevos, estados de lectura intensiva y muchas opciones o descripciones largas. No funciona con `pipeline("zero-shot-classification")` ni con el widget alojado del Hub, ya que requiere código propio. La licencia es Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M) con doble pasada estado/opción y atención cruzada por capa |
| Parametros totales | 413.203.505 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se ejecuta en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | transformers (soporte nativo de UltraBERT, probado con 5.22.1) |
| Tipo de tarea | Feature extraction, zero-shot classification, decision model |
| Modelo base | dmis-lab/UltraBERT-380M |
| Tamano del repo | 1.7 GB |
| Requiere codigo propio | Si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura parte del encoder UltraBERT-380M y añade un esquema de decisión en dos pasadas. En la pasada A el modelo lee conjuntamente el estado y la pregunta. En la pasada B lee cada opción de forma independiente, y cada token de opción atiende a las claves y valores del estado en todas las capas del encoder. Las probabilidades resultantes se calibran aplicando por defecto temperaturas ajustadas sobre preguntas de validación reservadas. El modelo expone una API propia con los métodos `decide` y `predict`.

El entrenamiento combina datasets de NLI y clasificación zero-shot (MultiNLI, SNLI, WANLI, VitaminC, UTCD, zero-shot-label-nli, synthetic_zeroshot_mixtral), datos sintéticos de decisiones tipadas (typed-decisions-synth, Open-Jev, tasksource-jev), datos de preferencia y seguridad (HelpSteer2, civil_comments, Aegis-AI-Content-Safety, go_emotions). La model card menciona etapas de entrenamiento (stage-1, stage-2 y una etapa de voto "3a") compartidas con un encoder conjunto de referencia. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación zero-shot con esquemas nuevos: devuelve una probabilidad por opción sin generación de texto.
- Decisiones tipadas en tres modalidades: `choice`, `noul` (sí/no) y `score` (niveles ordenados).
- Manejo de muchas opciones (evaluado con 13-40 opciones y con 150 nombres de intención en CLINC150).
- Descripciones de opción largas sin competir por un presupuesto de secuencia.
- Invariancia al orden de las opciones en las puntuaciones.
- Probabilidades calibradas mediante temperaturas ajustadas en validación.
- Entrada de estado en texto plano o JSON estructurado.
- Comprensión lectora y verificación de respuestas (evaluado en RACE, QuAIL, SQuAD 2.0, BoolQ).
- Razonamiento con negación (evaluado en CondaQA).
- Detección de uso de herramientas a nivel de decisión (evaluado en When2Call).
- No soporta generación de texto, tool calling generativo ni agentes multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un ticket en JSON con metadatos (por ejemplo, nivel de cliente), el modelo decide a qué equipo derivarlo entre opciones descritas en lenguaje natural como "billing: pagos, cargos y reembolsos". Es adecuado porque admite estados JSON y opciones con descripción larga.
- Clasificación de intenciones en asistentes conversacionales: con 150 nombres de intención (evaluado en CLINC150 con 0.686), puede asignar la intención de un turno de usuario sin entrenamiento específico.
- Moderación de contenido: clasificar comentarios según políticas de seguridad usando los datos de civil_comments y Aegis presentes en el entrenamiento, con opciones que describan cada categoría de política.
- Análisis de sentimiento y emoción: decidir entre niveles ordenados (tipo `score`) o etiquetas de emoción (go_emotions) sobre reseñas o mensajes.
- Verificación de respuestas en pipelines RAG: usar la modalidad `noul` para decidir si un contexto respalda una pregunta (evaluado en SQuAD 2.0 con 0.760 y BoolQ con 0.834).
- Clasificación de documentos con muchos esquemas: cuando el número de categorías es alto (13-40 opciones), la arquitectura supera al encoder conjunto en 21.7 puntos, lo que la hace útil para taxonomías amplias sin reentrenar.
- Filtrado previo a llamadas de herramientas: decidir si procede invocar una herramienta (When2Call) antes de un sistema generativo, aunque en esta tarea rinde por debajo del encoder conjunto.

## Benchmarks y rendimiento

Resultados zero-shot comparados con el encoder conjunto (mismo backbone y datos), Laya (convaiinnovations/laya, ModernBERT-large) y bge-base (BAAI/bge-base-en-v1.5):

| Tarea | Este modelo | Encoder conjunto | Laya | bge-base |
|---|---|---|---|---|
| Preguntas con 13-40 opciones | 0.442 | 0.226 | 0.332 | 0.097 |
| RACE (comprensión lectora) | 0.700 | 0.580 | 0.443 | 0.380 |
| CondaQA (negación) | 0.622 | 0.539 | 0.455 | 0.266 |
| SQuAD 2.0 (respondible) | 0.760 | 0.681 | 0.646 | 0.518 |
| BoolQ | 0.834 | 0.771 | 0.765 | 0.425 |
| ANLI | 0.457 | 0.410 | 0.430 | 0.339 |
| QuAIL | 0.674 | 0.629 | 0.474 | 0.423 |
| 40 conjuntos de etiquetas reservados | 0.640 | 0.599 | 0.510 | 0.375 |
| Decisiones tipadas, esquemas no vistos | 0.590 | 0.550 | 0.359 | 0.345 |
| PubMedQA | 0.677 | 0.638 | 0.546 | 0.339 |
| Banking77 (77 opciones con descripción) | 0.664 | 0.625 | 0.405 | 0.624 |
| WANLI | 0.670 | 0.659 | 0.566 | 0.356 |
| VitaminC | 0.841 | 0.837 | 0.642 | 0.411 |
| CLINC150 (150 intenciones) | 0.686 | 0.697 | 0.524 | 0.590 |
| Banking77 (77 nombres de intención) | 0.633 | 0.653 | 0.360 | 0.625 |
| When2Call (uso de herramientas) | 0.340 | 0.365 | 0.142 | 0.353 |
| PAWS (paráfrasis) | 0.631 | 0.691 | No disponible | No disponible |

Frente al encoder conjunto, mejora en 11 de 18 tareas, empata en 6 y empeora en PAWS. La evaluación dedicada de decisiones tipadas da 0.592. Tras un fine-tune con objetivos suaves sobre unas 1.000 decisiones tipadas, el encoder conjunto alcanza 0.791 frente a 0.789 de este modelo.

## Requisitos de hardware

- VRAM estimada: con 413 millones de parámetros, en bfloat16 ocupa aproximadamente 0.8 GB de pesos; en FP32 unos 1.65 GB. El repo pesa 1.7 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM.
- GPU recomendadas para despliegue: RTX 4090, A100, H100 o L4 para mayor throughput en lote.
- Opciones de despliegue: no funciona con `pipeline("zero-shot-classification")`; requiere `transformers` con soporte nativo de UltraBERT (probado con 5.22.1), `torch` y `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIDM-X (este modelo) | 413 M | No disponible | Decisiones tipadas en dos pasadas, calibrado | Apache 2.0 | Hugging Face |
| Encoder conjunto de referencia | No disponible | No disponible | Encoder de secuencia única, misma base y datos | No disponible | No disponible |
| Laya (convaiinnovations/laya) | ModernBERT-large | No disponible | Clasificación zero-shot | No disponible | Hugging Face |
| bge-base-en-v1.5 | Base bi-encoder | No disponible | Similitud coseno estado-opción | No disponible | Hugging Face |

LIDM-X supera a Laya en todas las tareas medidas conjuntamente y a bge-base en todas excepto When2Call. Frente al encoder conjunto, su ventaja se concentra en el uso zero-shot con muchas opciones o estados largos.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- No genera texto: no sirve para tareas generativas, tool calling generativo ni agentes multi-paso.
- No funciona con `pipeline("zero-shot-classification")` ni con el widget del Hub; requiere código propio y `trust_remote_code=True`.
- Riesgo de alucinación no aplica como tal al no generar texto, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Rinde peor que el encoder conjunto en PAWS (paráfrasis frente a sustitución de palabras) y ligeramente peor en CLINC150, Banking77 con nombres de intención y When2Call.
- Para una tarea fija con pocas opciones cortas y datos etiquetados, un fine-tune del encoder conjunto iguala o supera a este modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (HelpSteer2, Aegis, civil_comments, entre otros) por posibles restricciones de uso.
- La model card no detalla sesgos conocidos ni el número de tokens de entrenamiento; no hay datos de latencia ni de contexto máximo.
- El modelo tiene 50 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ratlinghitman/lidm-x-ultrabert-380m
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Laya (referencia): https://huggingface.co/convaiinnovations/laya
- bge-base-en-v1.5 (referencia): https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset synthetic_zeroshot_mixtral_v0.1: https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1
- Dataset zero-shot-label-nli: https://huggingface.co/datasets/tasksource/zero-shot-label-nli
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset VitaminC: https://huggingface.co/datasets/tals/vitaminc
- Dataset UTCD: https://huggingface.co/datasets/claritylab/utcd
- Dataset typed-decisions-synth: https://huggingface.co/datasets/n4ze3m/typed-decisions-synth
- Dataset Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Dataset tasksource-jev: https://huggingface.co/datasets/tasksource/tasksource-jev
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset go_emotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
