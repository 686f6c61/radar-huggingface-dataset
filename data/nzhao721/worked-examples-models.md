# nzhao721/worked-examples-models

## Resumen

`nzhao721/worked-examples-models` es una colección de checkpoints experimentales publicados por el usuario nzhao721 como parte del estudio *Same Content, Different Format: QA Augmentation and Faded Worked Examples*. No es un modelo pensado para uso general, sino un conjunto de seis "brazos" (arms) de preentrenamiento continuado que comparan distintos formatos de presentación de contenido matemático (solo problema y respuesta, solución completa paso a paso, y soluciones desvanecidas o *faded* en orden decreciente y aleatorio).

Todos los brazos parten del checkpoint público `allenai/DataDecide-dolma1_7-no-flan-300M`, un modelo OLMo 1 de aproximadamente 371 millones de parámetros convertido al formato Llama de Hugging Face. Cada subcarpeta del repositorio corresponde a un brazo entrenado con un número distinto de pasadas sobre su corpus (de 19 a 298 pasadas según el brazo), lo que permite estudiar el efecto del formato de los datos frente al número de épocas.

Su relevancia es metodológica: sirve para investigar cómo el formato de los ejemplos de entrenamiento (explicaciones completas frente a explicaciones parciales o *faded*) afecta al aprendizaje de razonamiento matemático en modelos pequeños, y no como un modelo listo para producción. El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo OLMo 1 (convertido a formato Llama para Hugging Face) |
| Parámetros totales | ~371M (checkpoint base DataDecide dolma1_7 no-FLAN 300M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `allenai/DataDecide-dolma1_7-no-flan-300M`, un modelo OLMo 1 de aproximadamente 371 millones de parámetros, convertido al formato Llama para su carga con `transformers`. Sobre esa base se realizó preentrenamiento continuado (*continual pretraining*) en seis configuraciones distintas, cada una con un corpus de formato diferente pero el mismo contenido matemático:

- `bare`: solo problema y respuesta final (298 pasadas sobre su corpus).
- `complete`: problema, solución completa paso a paso y respuesta final (97 pasadas).
- `fade_ordered`: soluciones desvanecidas, con el soporte eliminado en orden decreciente (19 pasadas).
- `fade_shuffled`: los mismos documentos desvanecidos en orden aleatorio (19 pasadas).
- `bare_pm`: variante `bare` entrenada con el número de pasadas de los brazos *fade* (19 pasadas).
- `complete_pm`: variante `complete` entrenada con el número de pasadas de los brazos *fade* (19 pasadas).

El diseño experimental iguala el contenido entre brazos y varía el formato y el número de épocas, de modo que las comparaciones entre `bare`, `complete`, `fade_ordered` y `fade_shuffled` a 19 pasadas (`*_pm`) aíslan el efecto del formato. Cada brazo se entrenó una sola vez con una única semilla, por lo que, según el propio autor, los resultados deben interpretarse como direccionales y no como conclusiones estadísticamente robustas. No se documentan detalles de RLHF, DPO ni de composición exacta del dataset de preentrenamiento continuado más allá de que proviene del conjunto de datos del experimento publicado aparte.

## Capacidades

- Generación de texto en inglés sobre problemas matemáticos y sus soluciones.
- Razonamiento matemático elemental en el formato específico con el que fue entrenado cada brazo (respuesta directa o solución paso a paso).
- Capacidad de seguir el formato de *faded worked examples* en los brazos correspondientes (explicaciones con soporte parcialmente eliminado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del formato de solución matemática.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Investigación sobre formato de datos de entrenamiento: comparar sistemáticamente los seis brazos para medir cómo el formato de los ejemplos (respuesta directa, solución completa, *faded*) afecta al rendimiento en matemáticas con el mismo contenido.
- Estudios de *scaling* de épocas en preentrenamiento continuado: los pares `bare`/`bare_pm` y `complete`/`complete_pm` permiten analizar el efecto del número de pasadas (298/97 frente a 19) sobre el mismo formato.
- Reproducción de experimentos académicos: el repositorio incluye código y datos enlazados (`edu-llm/p1-data-formatting` y `nzhao721/worked-examples-data`), lo que facilita replicar el pipeline de preentrenamiento continuado en modelos de ~300M.
- Validación de metodologías de evaluación matemática: usar los checkpoints como línea base para probar conjuntos de evaluación de problemas matemáticos en modelos pequeños.
- Docencia e investigación en didáctica de las matemáticas asistida por IA: los brazos *faded* permiten estudiar si un modelo pequeño aprende a producir explicaciones parciales que retiran andamiaje de forma progresiva.
- Experimentos de ablación de datos: servir como punto de partida para diseñar nuevos formatos de ejemplos resueltos y comparar contra estos seis brazos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,75 GB en precisión completa (fp32) para 371M parámetros; aproximadamente 0,4 GB en fp16/bf16 y menos de 0,3 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo, no en mediciones publicadas).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: carga directa con `transformers` mediante `AutoModelForCausalLM.from_pretrained` indicando el `subfolder` del brazo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al estar en formato Llama podría convertirse a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nzhao721/worked-examples-models` | ~371M | No disponible | No disponible (experimento direccional) | Apache 2.0 | Hugging Face, 6 subcarpetas |
| `allenai/DataDecide-dolma1_7-no-flan-300M` (base) | ~371M | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos OLMo 1 de ~300M | ~300-400M | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al checkpoint base del que derivan estos brazos, ya que no se dispone de datos de rendimiento publicados para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Cada brazo se entrenó una sola vez con una única semilla; los resultados son direccionales y no deben tratarse como evidencia estadística sólida.
- El modelo está especializado en el formato matemático de su corpus de entrenamiento; fuera de ese dominio su calidad como modelo de propósito general es muy limitada.
- Riesgo de alucinación en problemas matemáticos no vistos, especialmente en brazos con muchas pasadas (298 en `bare`), donde puede haber sobreajuste al corpus.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no está diseñado ni validado para aplicaciones en producción.
- El tamaño del repositorio (8,9 GB) se debe a que contiene seis checkpoints completos; descargar solo el subfolder necesario requiere indicar `subfolder` en la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nzhao721/worked-examples-models
- Dataset del experimento: https://huggingface.co/datasets/nzhao721/worked-examples-data
- Código del proyecto: https://github.com/edu-llm/p1-data-formatting/tree/main/worked-examples
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-no-flan-300M
