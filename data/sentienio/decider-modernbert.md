# SentienIO/decider-modernbert

## Resumen

Decider ModernBERT es un modelo de clasificación de texto en inglés desarrollado por SentienIO, especializado en inferencia de lenguaje natural (NLI), verificación de hechos y detección de alucinaciones. Se trata de un fine-tuning del modelo base `tasksource/ModernBERT-base-nli`, orientado a comprobar si una afirmación está respaldada por un texto de referencia que se le proporciona al modelo.

El modelo resuelve un problema concreto: verificar si la respuesta de un chatbot contradice una política interna o añade detalles que la política no menciona. Con 149,6 millones de parámetros y una ventana de 512 tokens que cubre ambos inputs (texto de referencia y afirmación), está pensado para integrarse en pipelines de validación de salidas de modelos generativos en producción.

Su relevancia actual radica en que ofrece una capa de verificación determinista y ligera (ejecutable en CPU) sobre sistemas basados en LLM, con licencia Apache 2.0 y umbral de decisión configurable, lo que facilita su despliegue como guardarraíl en aplicaciones de atención al cliente, cumplimiento normativo o generación aumentada por recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), fine-tuning para clasificación de secuencias |
| Parametros totales | 149.607.171 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (cubre ambos inputs: referencia y afirmación) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | tasksource/ModernBERT-base-nli |
| Pipeline | text-classification |
| Librería | transformers |
| Etiquetas de salida | entailment, contradiction, neutral (inferidas del código de ejemplo) |
| Umbral de decisión | 0.3919 (global, en thresholds.json) |

## Arquitectura y entrenamiento

El modelo parte de `tasksource/ModernBERT-base-nli`, un encoder ModernBERT ajustado previamente para NLI. Sobre esa base, SentienIO realizó un fine-tuning adicional con 114.455 pares de entrenamiento más datos de replay, orientado a la tarea de verificación de afirmaciones contra un texto de referencia. La salida es una clasificación de secuencia con etiquetas de inferencia de lenguaje natural (entailment, contradiction, neutral), donde la puntuación de `entailment` se compara con un umbral global (0.3919) para decidir si una afirmación está respaldada.

La innovación práctica del modelo no está en la arquitectura (que hereda de ModernBERT, un encoder eficiente con atención optimizada), sino en el pipeline de decisión: el modelo expone un `decision_max_length` en su configuración y un archivo `thresholds.json` que permite calibrar la sensibilidad de la detección. El truncado se aplica con `truncation="only_first"`, lo que preserva la afirmación completa y trunca el texto de referencia si excede el límite. No se documenta en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Clasificación de texto en inglés para inferencia de lenguaje natural (NLI): determina si una afirmación se sigue del texto de referencia (entailment), lo contradice (contradiction) o es neutral.
- Verificación de hechos: comprueba si una afirmación está respaldada por un pasaje proporcionado.
- Detección de alucinaciones: identifica respuestas de chatbot que contradicen una política o añaden detalles no mencionados en la fuente.
- Salida con puntuación de probabilidad (`p_supported`) y decisión booleana mediante umbral configurable.
- Ejecución en CPU con dependencias estándar (`torch>=2.6`, `transformers>=5.24.1`).
- Integración con pipelines de Hugging Face (`text-classification`) y compatibilidad con `text-embeddings-inference` y endpoints.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador, no un generador.

## Casos de uso

- **Validación de respuestas de chatbot contra políticas internas**: el modelo recibe la política (por ejemplo, condiciones de devolución) y la respuesta generada por un LLM, y devuelve si la afirmación está respaldada. Es adecuado porque el umbral configurable permite ajustar la sensibilidad a contradicciones y omisiones.
- **Guardarraíl en sistemas RAG**: tras recuperar pasajes y generar una respuesta, se pasa cada afirmación junto con el pasaje recuperado para detectar si el modelo generativo añadió información no presente en la fuente. La ventana de 512 tokens cubre pasajes cortos típicos de recuperación.
- **Cumplimiento normativo y revisión de comunicaciones**: verificación de que borradores de respuestas a clientes no contradicen términos y condiciones o documentación regulatoria. Al ejecutarse en CPU, puede desplegarse en entornos con restricciones de GPU.
- **Control de calidad en generación de documentación técnica**: comprobar que las afirmaciones de un resumen o manual están respaldadas por la especificación de referencia antes de publicarlas.
- **Filtrado de salidas en pipelines de atención al cliente**: clasificación automática de respuestas candidatas como soportadas o no soportadas antes de enviarlas al usuario, con umbral ajustable según el riesgo del dominio.
- **Evaluación offline de modelos generativos**: uso como métrica automática de fidelidad en experimentos de evaluación, comparando afirmaciones generadas contra contextos de referencia.
- **Detección de contradicciones en bases de conocimiento**: verificación de consistencia entre entradas de una base documental, marcando pares contradictorios para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un documento `evaluation.md` con benchmarks, tiempos en CPU y limitaciones, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 149,6 M de parámetros en safetensors (repo de 0,6 GB), la inferencia en fp32 requiere aproximadamente 0,6 GB de memoria; en fp16/bf16, alrededor de 0,3 GB.
- **GPU recomendadas**: no se especifican GPU concretas en la información disponible. Por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, etc.).
- **Cabe en consumer GPU**: sí, con amplio margen, en cualquier GPU consumer moderna.
- **Ejecución en CPU**: soportada explícitamente; la model card incluye un ejemplo "Try it on CPU".
- **Opciones de despliegue**: `transformers` (AutoModelForSequenceClassification), `text-embeddings-inference` (tag presente), endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada (la model card remite a `evaluation.md` para tiempos en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentienIO/decider-modernbert | 149,6 M | 512 tokens | NLI / verificación / detección de alucinaciones | Apache 2.0 | Hugging Face |
| tasksource/ModernBERT-base-nli | No disponible en la información | No disponible | NLI | No disponible en la información | Hugging Face (modelo base) |
| SentienIO/decider-small | No disponible en la información | No disponible | NLI / verificación | No disponible en la información | Hugging Face (variante del mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; los benchmarks quedan como no disponibles.

## Limitaciones y advertencias

- **Solo inglés**: el modelo está entrenado y etiquetado únicamente para inglés (`language: en`); su uso en castellano u otros idiomas no está soportado.
- **Límite de 512 tokens para ambos inputs**: textos de referencia largos pueden perder evidencia relevante al truncarse. El truncado con `only_first` preserva la afirmación pero recorta la referencia.
- **Riesgo de falsos positivos y negativos**: el umbral global de 0,3919 es una calibración por defecto; en dominios concretos puede requerir ajuste. La model card advierte que afirmaciones no mencionadas en la política (como "Returns require a receipt") se marcan como no soportadas, lo que puede generar falsos positivos si la política no es exhaustiva.
- **No es un generador**: no produce texto, solo clasifica; no debe usarse para tareas de generación, razonamiento o diálogo.
- **Sesgos**: no se documentan sesgos específicos en la información disponible, pero al derivar de un modelo base entrenado con datos web en inglés, hereda los sesgos de dicho corpus.
- **Licencia Apache 2.0**: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base (`tasksource/ModernBERT-base-nli`) si difieren.
- **Madurez del proyecto**: el modelo tiene 50 descargas y 0 likes en el momento de la consulta, lo que indica un despliegue reciente o poco adoptado; conviene validar su comportamiento en el dominio objetivo antes de usarlo en producción.
- **Dependencias específicas**: requiere `torch>=2.6,<3` y `transformers>=5.24.1,<6`, versiones que pueden no estar disponibles en todos los entornos.

## Enlaces

- Hugging Face: https://huggingface.co/SentienIO/decider-modernbert
- Modelo base: https://huggingface.co/tasksource/ModernBERT-base-nli
- Demo: https://www.sentien.io/decider
- Colección Decider en Hugging Face: https://huggingface.co/collections/SentienIO/decider-6b1ccad65b9fb3c9ec415ce5
- GitHub: https://github.com/sentien-io/decider
- Licencia en GitHub: https://github.com/sentien-io/decider/blob/main/LICENSE
- Notebook público: https://huggingface.co/SentienIO/decider-medium/resolve/main/decider.ipynb?download=true
- Colab: https://colab.research.google.com/github/sentien-io/decider/blob/main/examples/decider.ipynb
- Variante Small: https://huggingface.co/SentienIO/decider-small
- Documento de evaluación: https://huggingface.co/SentienIO/decider-medium/blob/main/evaluation.md
