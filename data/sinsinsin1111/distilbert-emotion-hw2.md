# sinsinsin1111/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificación de emociones en inglés obtenido por ajuste fino (*fine-tuning*) de `distilbert/distilbert-base-uncased`, publicado por el usuario `sinsinsin1111` en Hugging Face. Resuelve la tarea de asignar una de seis etiquetas emocionales (sadness, joy, love, anger, fear, surprise) a textos cortos de Twitter en inglés, devolviendo directamente el nombre de la emoción gracias a que la configuración incluye `id2label` y `label2id`.

El modelo tiene 66.958.086 parámetros, arquitectura DistilBERT de 6 capas y 768 dimensiones ocultas, y un tamaño de repositorio de 0,3 GB con pesos en `safetensors` (268 MB para el fichero principal). Se entrenó sobre el dataset `emotion` (16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test) con una búsqueda de hiperparámetros de 17 ejecuciones y una única factorización.

Es relevante como ejemplo reproducible y ligero de clasificación de emociones: un modelo de ~66 M de parámetros que alcanza un 0,9265 de exactitud y 0,8804 de macro-F1 en test, ejecutable en CPU o en cualquier GPU de consumo, y compatible con `transformers`, `text-embeddings-inference` y endpoints compatibles. No obstante, se trata de un trabajo de asignatura (HW2) con un dominio muy acotado (texto ruidoso de Twitter en minúsculas), por lo que su uso en producción debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), 6 capas, 768 de dimensión oculta |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado de entrada en el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32; el entrenamiento usó fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (268 MB), más `config.json`, tokenizer WordPiece y `training_args.bin` |

## Arquitectura y entrenamiento

El modelo es un `DistilBertForSequenceClassification` con cabeza de clasificación de 6 etiquetas sobre `distilbert-base-uncased`. DistilBERT es un transformer encoder destilado de BERT base: reduce las 12 capas de BERT a 6 y el tamaño de 109 M a ~66 M de parámetros, conservando 768 dimensiones ocultas y la tokenización WordPiece. El tokenizador es `AutoTokenizer.from_pretrained("distilbert-base-uncased")`, con padding dinámico por lote y truncado a 512 tokens.

El ajuste fino se realizó con la API `Trainer` de Transformers 4.44.2 sobre una NVIDIA A10 y precisión mixta fp16, con semilla 42. Los mejores hiperparámetros proceden de un barrido de 17 ejecuciones de factor único: `learning_rate=2e-5`, `num_train_epochs=2`, `per_device_train_batch_size=8`, `weight_decay=0.01`, `warmup_ratio=0` y `seed=42`. El optimizador y el scheduler son los valores por defecto de `Trainer` (AdamW, decaimiento lineal, norma máxima de gradiente 1.0), y la selección del mejor modelo se hizo por weighted-F1 de validación (`load_best_model_at_end=True`). No se menciona uso de RLHF, DPO ni otras técnicas de alineación; el entrenamiento es supervisado estándar sobre el dataset `emotion`.

Las etiquetas del modelo son: id 0 = sadness, id 1 = joy, id 2 = love, id 3 = anger, id 4 = fear, id 5 = surprise. El corpus está fuertemente desbalanceado (joy + sadness representan aproximadamente el 62,7 % del entrenamiento, mientras que surprise es aproximadamente el 3,6 %), lo que motivó reportar macro-F1 junto a la exactitud.

## Capacidades

- Clasificación de texto en inglés en 6 emociones discretas: sadness, joy, love, anger, fear y surprise.
- Devuelve la etiqueta y su probabilidad; con `top_k=None` (Transformers >= 4.46) o `return_all_scores=True` (4.44) puede devolver las puntuaciones de las 6 clases.
- Uso directo con el pipeline `text-classification` de `transformers`, sin necesidad de definir manualmente el mapeo de etiquetas.
- Inferencia compatible con `text-embeddings-inference` y endpoints compatibles (según las etiquetas del repositorio).
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión: es un modelo discriminativo de clasificación.
- No dispone de tool calling ni de soporte para agentes.
- Capacidad multilingüe limitada al inglés; no se han documentado capacidades en otros idiomas.
- No dispone de modo de razonamiento ni de etiquetas *think*.

## Casos de uso

- Moderación y monitorización de redes sociales: clasificar tuits o comentarios cortos en inglés para detectar emociones negativas (sadness, anger, fear) y priorizar revisiones. Es adecuado porque el modelo se entrenó precisamente sobre texto de Twitter en inglés y procesa secuencias de hasta 512 tokens.
- Análisis de sentimiento y bienestar en encuestas abiertas: agrupar respuestas breves de usuarios en inglés en categorías emocionales para informes agregados; su macro-F1 de 0,8804 en test indica que las clases mayoritarias son fiables.
- Enrutado de tickets de soporte: usar la etiqueta emocional como señal adicional para escalar tickets con anger o fear a un agente humano, integrándolo en un pipeline previo a la asignación.
- Investigación académica y docencia: servir como línea base reproducible para comparar con modelos de clasificación de emociones más grandes o multilingües, dado que el entrenamiento y los hiperparámetros están documentados.
- Detección de señales de riesgo (con supervisión humana): marcar textos con alta probabilidad de sadness como candidatos a revisión; el recall de sadness es 0,97 en test, lo que lo hace relativamente fiable en esa clase.
- Clasificación por lotes en entornos sin GPU: con 66 M de parámetros y fp32 (268 MB), puede ejecutarse en CPU sobre conjuntos de miles de textos cortos para tareas de etiquetado offline.
- Filtrado previo de datos de entrenamiento: etiquetar corpus de Twitter en inglés por emoción antes de entrenar modelos generativos o análisis de series temporales de opinión.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Split | Loss | Accuracy | Weighted-F1 | Macro-F1 |
|---|---|---|---|---|
| Validación (2.000) | 0,1790 | 0,9395 | 0,9393 | 0,9104 |
| Test (2.000) | 0,2030 | 0,9265 | 0,9263 | 0,8804 |

Recall por clase en test (de la matriz de confusión normalizada):

| Clase | Recall en test |
|---|---|
| sadness | 0,97 |
| joy | 0,94 |
| anger | 0,91 |
| fear | 0,91 |
| love | 0,89 |
| surprise | 0,65 |

El 26 % de los ejemplos de surprise se predicen como fear, lo que explica parte de la brecha entre accuracy y macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia: ~270 MB en fp32 (268 MB de pesos safetensors) más activaciones; en fp16 o bfloat16 bajaría a ~135 MB de pesos. Para lotes grandes de secuencias de hasta 512 tokens, reservar entre 1 y 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A10, A100 o H100 lo ejecutan sin problemas. El entrenamiento se realizó en una NVIDIA A10.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1650 en adelante) y también en CPU, dado su tamaño de ~67 M de parámetros.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` y endpoints compatibles (según las etiquetas del repositorio). No se publican pesos GGUF, por lo que `llama.cpp` u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sinsinsin1111/distilbert-emotion-hw2` | 66,96 M | 512 tokens | Clasificación de 6 emociones en inglés | apache-2.0 | Hugging Face |
| `distilbert-base-uncased` (base) | ~66 M | 512 tokens | Encoder de propósito general (sin cabeza de clasificación) | apache-2.0 | Hugging Face |
| `bert-base-uncased` | ~110 M | 512 tokens | Encoder de propósito general (sin cabeza de clasificación) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de clasificación de emociones en la información proporcionada, por lo que no es posible realizar una comparativa de rendimiento cuantitativa frente a alternativas de la misma tarea.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre texto ruidoso, en minúsculas y de Twitter en inglés; se espera un desplazamiento de dominio significativo al aplicarlo a otros tipos de texto (noticias, reseñas, documentación).
- Modos de fallo conocidos: negación, sarcasmo, emociones mixtas y textos cortos con palabras clave acumuladas. Según la model card, cinco ejemplos adversarios creados a mano engañaron al modelo en el informe asociado.
- Clases raras con bajo recall: `love` (0,89) y, especialmente, `surprise` (0,65, con un 26 % confundido con `fear`). Conviene aplicar ponderación de clases o limpieza de etiquetas en producción.
- Desbalance del corpus: `joy` y `sadness` suponen aproximadamente el 62,7 % del entrenamiento y `surprise` aproximadamente el 3,6 %, lo que sesga las predicciones hacia las clases mayoritarias.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en entradas fuera de dominio o ambiguas.
- Idioma: solo inglés; no se ha validado en castellano ni en otros idiomas.
- Licencia: apache-2.0, permisiva para uso comercial, pero el autor indica explícitamente que el modelo se construyó para una asignatura (HW2) y debe usarse con cautela fuera de investigación y educación.
- Los resultados de benchmark están declarados por el autor y marcados como no verificados (`verified: false`).
- Contexto máximo de 512 tokens: los textos más largos se truncan, lo que puede eliminar información emocional relevante.

## Enlaces

- Hugging Face: https://huggingface.co/sinsinsin1111/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `emotion`: no se proporciona enlace en la información disponible.
- Paper de DistilBERT: no se proporciona enlace en la información disponible.
- Otros enlaces (repositorios, blogs, demos): no disponible en la información proporcionada.
