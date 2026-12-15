# SentienIO/decider-small

## Resumen

Decider Small es un modelo de clasificación de texto en inglés desarrollado por SentienIO, construido mediante fine-tuning del cross-encoder `cross-encoder/nli-MiniLM2-L6-H768`. Su función principal es verificar si una afirmación (claim) está respaldada por un texto de referencia (policy), detectando tanto contradicciones como detalles que la fuente no menciona. Está orientado a la detección de alucinaciones en respuestas de chatbots y a la verificación de hechos contra políticas o documentos internos.

El modelo tiene 82.120.707 parámetros y una ventana de contexto de 256 tokens que cubre conjuntamente ambas entradas (texto de referencia y afirmación). Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 0,3 GB, lo que permite ejecución en CPU. Fue entrenado con 114.455 pares más datos de replay y clasifica cada afirmación en tres etiquetas de inferencia de lenguaje natural (entailment, contradiction y neutral), utilizando un umbral de soporte de 0,3873 para decidir si una afirmación está respaldada.

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU para auditar salidas de modelos generativos contra fuentes controladas, un caso de uso creciente en sistemas RAG y en cumplimiento normativo de asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (cross-encoder MiniLM2-L6, 6 capas, hidden 768) |
| Parametros totales | 82.120.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (conjunto para ambas entradas) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Decider Small es un cross-encoder basado en `cross-encoder/nli-MiniLM2-L6-H768`, un transformer RoBERTa de 6 capas con dimensión oculta de 768. La tarea es de clasificación de secuencias con tres etiquetas de NLI: entailment, contradiction y neutral. Al ser un cross-encoder, el texto de referencia y la afirmación se concatenan y se procesan conjuntamente, lo que permite modelar la interacción entre ambos en lugar de comparar embeddings independientes.

El fine-tuning se realizó sobre 114.455 pares de entrenamiento más datos de replay, según indica la model card. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un archivo `thresholds.json` con un umbral global de soporte de 0,3873, que se usa para convertir la probabilidad de entailment en una decisión binaria de "respaldada" o "no respaldada".

## Capacidades

- Clasificación de afirmaciones en inglés contra un texto de referencia en tres categorías: entailment, contradiction y neutral.
- Detección de contradicciones explícitas entre una afirmación y una política o documento.
- Detección de afirmaciones no respaldadas (neutral), es decir, detalles que la fuente no menciona.
- Verificación de hechos (fact-verification) en pares texto-afirmación.
- Detección de alucinaciones en respuestas generadas por modelos de lenguaje.
- Soporte de umbral configurable (`thresholds.json`) para ajustar la sensibilidad de la decisión de soporte.
- Ejecución en CPU con latencias bajas según la documentación de evaluación del autor.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Auditoría de respuestas de chatbots contra políticas internas: se introduce la política como texto de referencia y cada frase de la respuesta del chatbot como afirmación; el modelo marca como no respaldadas las que contradicen la política o añaden detalles no mencionados, usando el umbral de 0,3873 para la decisión.
- Detección de alucinaciones en pipelines RAG: tras generar una respuesta con un LLM, cada afirmación se contrasta con los fragmentos recuperados como referencia; las puntuaciones de entailment por debajo del umbral señalan posibles alucinaciones antes de mostrar la respuesta al usuario.
- Verificación de cumplimiento normativo en atención al cliente: se compara la transcripción de una respuesta automatizada contra el texto de la normativa para flagrar afirmaciones que prometan condiciones no autorizadas (por ejemplo, devoluciones de artículos en liquidación).
- Moderación de contenido factual en foros o comentarios: se comprueba cada afirmación contra una base de hechos curada y se marcan las contradictorias o no respaldadas.
- Control de calidad en generación de resúmenes: se valida que cada frase del resumen esté respaldada por el documento original, descartando o señalando las que introduzcan información ausente.
- Filtrado previo en sistemas de preguntas y respuestas: dado un documento de referencia y una respuesta candidata, el modelo decide si la respuesta es fiel a la fuente antes de publicarla.
- Evaluación offline de modelos generativos: se usa como métrica automática de fidelidad factual en conjuntos de prueba, comparando afirmaciones generadas contra textos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un archivo `evaluation.md` con benchmarks y tiempos de CPU, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (82 millones de parámetros, aproximadamente 328 MB de pesos) y alrededor de 0,5 GB en fp16; ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) puede ejecutarlo con latencia muy baja.
- Cabe en cualquier GPU consumer y en CPU; la model card incluye un ejemplo de ejecución en CPU.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForSequenceClassification`), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card enlaza a `evaluation.md` con tiempos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentienIO/decider-small | 82,1 M | 256 tokens | NLI / verificación de hechos / detección de alucinaciones | Apache 2.0 | Hugging Face |
| cross-encoder/nli-MiniLM2-L6-H768 (modelo base) | no disponible en la información | no disponible en la información | NLI | no disponible en la información | Hugging Face |
| SentienIO/decider-medium | no disponible en la información | no disponible en la información | NLI / verificación de hechos | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y licencia cuando están disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- La ventana de 256 tokens cubre conjuntamente el texto de referencia y la afirmación; pasajes largos pueden perder evidencia relevante por truncamiento.
- El modelo clasifica en tres etiquetas NLI y depende de un umbral global (0,3873) para la decisión de soporte; umbrales mal calibrados pueden aumentar falsos positivos o falsos negativos.
- Riesgo de alucinación inherente a la tarea: el modelo no genera texto, pero puede clasificar incorrectamente afirmaciones ambiguas o que requieren razonamiento multi-paso.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no está verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del modelo base `cross-encoder/nli-MiniLM2-L6-H768` si se redistribuye.
- El modelo tiene 49 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No soporta tool calling, agentes, visión ni audio; su uso está restringido a clasificación de pares texto-afirmación.

## Enlaces

- Hugging Face: https://huggingface.co/SentienIO/decider-small
- Colección Decider en Hugging Face: https://huggingface.co/collections/SentienIO/decider-6b1ccad65b9fb3c9ec415ce5
- Decider Medium: https://huggingface.co/SentienIO/decider-medium
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- GitHub: https://github.com/sentien-io/decider
- Licencia en GitHub: https://github.com/sentien-io/decider/blob/main/LICENSE
- Demo: https://www.sentien.io/decider
- Notebook público: https://huggingface.co/SentienIO/decider-small/resolve/main/decider.ipynb?download=true
- Colab: https://colab.research.google.com/github/sentien-io/decider/blob/main/examples/decider.ipynb
- Evaluación: https://huggingface.co/SentienIO/decider-small/blob/main/evaluation.md
