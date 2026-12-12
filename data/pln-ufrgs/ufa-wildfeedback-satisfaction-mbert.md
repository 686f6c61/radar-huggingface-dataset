# pln-ufrgs/ufa-wildfeedback-satisfaction-mbert

## Resumen

UFA WildFeedback Satisfaction es un modelo de clasificación de texto multilingüe desarrollado por el grupo PLN-UFRGS (Universidade Federal do Rio Grande do Sul) que detecta el grado de satisfacción del usuario en conversaciones de retroalimentación. Se trata de un fine-tuning de `google-bert/bert-base-multilingual-cased` (mBERT) sobre el split `sat_dsat_annotation` del dataset `microsoft/WildFeedback`, con tres etiquetas: SAT (satisfecho), DSAT (insatisfecho) y sin señal. El modelo forma parte de un trabajo académico (INF01100, Grupo 16) y su código de entrenamiento está publicado en GitHub.

Arquitectónicamente es un transformer encoder BERT-base con 12 capas y 768 dimensiones ocultas, sobre el que se añade una cabeza lineal `nn.Linear(768, 3)` aplicada al token `[CLS]`. No usa `AutoModelForSequenceClassification`, sino una exportación propia con pesos separados del encoder y la cabeza de clasificación. La longitud máxima de entrada durante el entrenamiento fue de 128 tokens, lo que limita el contexto útil a fragmentos cortos de conversación.

La relevancia actual del modelo es limitada: se trata de una corrida académica con métricas modestas (macro F1 medio de 0,5695 en el protocolo oficial), sin descargas ni validación externa, y con el flag `official_result` marcado como `false` hasta que el grupo valide los números para su artículo. Es útil como referencia para tareas de análisis de sentimiento/satisfacción en feedback conversacional multilingüe y como ejemplo de protocolo de evaluación reproducible con múltiples semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base + cabeza lineal `nn.Linear(768, 3)` sobre `[CLS]` |
| Parametros totales | ~178 M (mBERT base, 12 capas, 768 hidden) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se publican versiones GGUF/ONNX) |
| Idiomas soportados | multilingüe (heredado de mBERT, 104 idiomas en el vocabulario base) |
| Licencia | Apache-2.0 (encoder exportado); corpus WildFeedback bajo ODC-By |
| Formato de pesos | safetensors (encoder + `classifier_head.safetensors` + tokenizer) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-multilingual-cased`, un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y vocabulario cased multilingüe. Sobre la representación del token `[CLS]` de la última capa se aplica una capa lineal de 768→3. La pérdida es cross-entropy sin ponderación de clases, con early stopping basado en macro F1 sobre validación. No hay RLHF, DPO ni ajuste por instrucciones: es un fine-tuning supervisado clásico de clasificación.

Los datos provienen del split `sat_dsat_annotation` de `microsoft/WildFeedback`. La partición de test es estratificada con `test_fraction=0.12` y `split_unit=conversation`, usando solo el rol `User`. Se documentan dos configuraciones: el protocolo oficial (`protocol-5000`, 5000 ejemplos por clase, split estricto, validación de 15000) y una ablación (`ablation-perclass10000`, techo de 10000 por clase, SAT ~5110, sin split estricto). El entrenamiento se ejecutó en una RTX 4060 de 8 GB, batch 16, `max_length=128` y fp16. Se entrenaron tres semillas por configuración (seed 0, 1, 2). No se reporta el número total de tokens de entrenamiento ni la composición completa del corpus más allá de los conteos por clase.

## Capacidades

- Clasificación de texto en tres clases: SAT (satisfecho), DSAT (insatisfecho) y sin señal.
- Análisis de satisfacción en feedback conversacional de usuarios, con granularidad por turno del rol `User`.
- Multilingüe por herencia del encoder mBERT (cobertura nominal de ~104 idiomas, aunque el entrenamiento se hizo sobre WildFeedback, mayoritariamente en inglés).
- Inferencia por lotes con `transformers` y `AutoModel` estándar más carga manual de la cabeza.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta agentes, visión, audio ni modo thinking.
- No es un modelo generativo: no produce texto libre, solo logits de tres clases.

## Casos de uso

- Análisis de satisfacción en encuestas y formularios abiertos: el modelo clasifica cada respuesta de usuario como SAT, DSAT o sin señal, permitiendo agregar métricas de satisfacción por producto o canal sin revisión manual.
- Monitorización de feedback en soporte técnico: al procesar los turnos del rol `User` en conversaciones de atención al cliente, se puede detectar automáticamente insatisfacción y disparar alertas o escalados.
- Investigación académica en PLN: sirve como baseline reproducible para tareas de análisis de sentimiento/satisfacción multilingüe, con tres semillas y protocolo documentado.
- Etiquetado asistido de corpus: el modelo puede pre-anotar grandes volúmenes de feedback conversacional para su posterior revisión humana, reduciendo el coste de anotación.
- Análisis de reseñas y comentarios post-interacción: clasificación rápida de comentarios cortos (hasta 128 tokens) en pipelines de analítica de experiencia de cliente.
- Detección de señales de churn: la clase DSAT puede usarse como feature de entrada en modelos de predicción de abandono, combinada con otras señales de comportamiento.
- Filtrado de feedback no informativo: la clase "sin señal" permite descartar turnos sin contenido evaluativo antes de pasarlos a modelos más costosos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test (12% estratificado, `split_unit=conversation`):

| Configuracion | Seed | n test | Precision macro | Recall macro | Macro F1 | SAT F1 | DSAT F1 | Sin senal F1 | Best epoch |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| protocol-5000 (oficial) | 0 | 63000 | 0.5310 | 0.7932 | 0.5844 | 0.3607 | 0.4798 | 0.9127 | 2 |
| protocol-5000 (oficial) | 1 | 62865 | 0.4914 | 0.7937 | 0.5414 | 0.3583 | 0.3927 | 0.8733 | 3 |
| protocol-5000 (oficial) | 2 | 62920 | 0.5226 | 0.7873 | 0.5826 | 0.4399 | 0.4138 | 0.8941 | 1 |
| protocol-5000 (oficial) | media | — | 0.5150 | 0.7914 | 0.5695 | — | — | — | — |
| ablation-perclass10000 | 0 | 63000 | 0.5683 | 0.7927 | 0.6349 | 0.4875 | 0.4901 | 0.9270 | 1 |
| ablation-perclass10000 | 1 | 62865 | 0.5373 | 0.7911 | 0.5971 | 0.4872 | 0.4086 | 0.8954 | 3 |
| ablation-perclass10000 | 2 | 62920 | 0.5378 | 0.8141 | 0.6043 | 0.4536 | 0.4537 | 0.9055 | 1 |
| ablation-perclass10000 | media | — | 0.5478 | 0.7993 | 0.6121 | — | — | — | — |

Observaciones: el rendimiento está fuertemente desbalanceado entre clases. La clase "sin señal" alcanza F1 en torno a 0,87–0,93, mientras que SAT y DSAT quedan en 0,36–0,49. El recall macro alto (≈0,79) junto con precisión macro baja (≈0,51) indica un sesgo hacia predecir las clases mayoritarias. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~700 MB para los pesos (~178 M parámetros); en fp16: ~350 MB.
- VRAM práctica con batch grande: 1–2 GB en fp16 con `max_length=128` y batch de 32–64.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio entrenamiento se hizo en una RTX 4060 de 8 GB.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores; también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (carga manual con `AutoModel` + cabeza safetensors), `optimum`/ONNX Runtime, TorchScript. No hay versiones GGUF ni Ollama publicadas, pero al ser BERT-base es convertible a GGUF con `llama.cpp` si se necesita.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un BERT-base con secuencias de 128 tokens en una RTX 4060 se puede esperar un throughput del orden de miles de secuencias por segundo en fp16, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pln-ufrgs/ufa-wildfeedback-satisfaction-mbert | ~178 M | 128 tokens | Clasificacion satisfaccion 3 clases | 0.5695 (oficial) / 0.6121 (ablacion) | Apache-2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-cased | ~178 M | 512 tokens | Encoder base multilingue | no aplica (no fine-tuned para esta tarea) | Apache-2.0 | Hugging Face, ampliamente usado |
| roberta-base (u otro encoder) | ~125 M | 512 tokens | Clasificacion generica | no disponible para esta tarea | MIT | Hugging Face |
| Modelos de sentimiento multilingues genericos (p. ej. cardiffnlp/twitter-xlm-roberta-base-sentiment) | ~278 M | 512 tokens | Sentimiento 3 clases | no comparable directamente (dataset distinto) | MIT / varios | Hugging Face |

No se dispone de comparaciones directas sobre el mismo split de WildFeedback en la información proporcionada. La comparativa es, por tanto, orientativa en cuanto a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Métricas modestas: macro F1 medio de 0,5695 en el protocolo oficial, con SAT F1 de 0,36–0,44 y DSAT F1 de 0,39–0,48. El modelo falla con frecuencia en distinguir satisfacción de insatisfacción.
- Fuerte desbalance de rendimiento: la clase "sin señal" domina las predicciones; el modelo tiende a sobrepredecirla, lo que infla el recall macro y deprime la precisión macro.
- Ventana de contexto muy corta: 128 tokens, insuficiente para conversaciones largas o feedback extenso; requiere truncado o segmentación.
- Entrenamiento mayoritariamente en inglés (WildFeedback), aunque el encoder base es multilingüe; el rendimiento en castellano u otros idiomas no está validado.
- El flag `official_result` está en `false`: los números no han sido validados por el grupo para su artículo, por lo que deben tratarse como preliminares.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí hay riesgo de clasificaciones erróneas confiadas en dominios distintos al de entrenamiento.
- Licencia Apache-2.0 para los pesos, pero el corpus WildFeedback es ODC-By y requiere citar el dataset en usos derivados.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni de robustez fuera del split de test original.
- El repositorio incluye pesos de la ablación en la raíz (`seed-0/1/2`) que no corresponden al protocolo oficial; es fácil cargar por error la corrida equivocada. Usar `protocol-5000/seed-*` para el protocolo cerrado.
- No es un modelo generativo: no sirve para resumen, extracción de entidades ni diálogo; solo clasificación de tres clases.

## Enlaces

- Hugging Face: https://huggingface.co/pln-ufrgs/ufa-wildfeedback-satisfaction-mbert
- Dataset de resultados del protocolo oficial: https://huggingface.co/datasets/pln-ufrgs/ufa-transformer-protocol-5000-runs
- Dataset WildFeedback: https://huggingface.co/datasets/microsoft/WildFeedback
- Modelo base mBERT: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Código del trabajo: https://github.com/JoaoVitorBaggio/UserFeedbackAnalysis
