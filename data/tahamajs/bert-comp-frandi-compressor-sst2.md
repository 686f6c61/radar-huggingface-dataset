# tahamajs/bert-comp-frandi-compressor-sst2

## Resumen

`bert-comp-frandi-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el operador `frandi_compressor` de la librería NeuralOps, desarrollada por tahamajs. El modelo aplica una reducción física de parámetros del 58,18 % (de 109.483.778 a 45.782.786 parámetros, ratio de compresión 2,391x) en el rango de compromiso k=128, seguida de un proceso de recuperación con LoRA de rango 8 durante 50 pasos.

El resultado es un clasificador binario de sentimiento en inglés que ocupa 87,4 MB en disco (0,1 GB de repositorio) y alcanza un 75,11 % de accuracy en la partición de validación de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir. La relevancia de esta ficha es metodológica: documenta un caso reproducible de compresión agresiva con recuperación mediante adaptadores de bajo rango, útil para evaluar el compromiso entre tamaño, latencia y precisión en despliegues con recursos limitados.

El modelo está pensado para experimentación en compresión de modelos y para tareas de clasificación de sentimiento de baja exigencia, no para producción de alta precisión. Su licencia MIT y su naturaleza de checkpoint derivado lo hacen apropiado para investigación y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta D=768), con topología comprimida por `frandi_compressor` y adaptadores LoRA de rango 8 integrados |
| Parametros totales | 45.782.786 (modelo comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de cuantización integrados según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y D=768 con 109.483.778 parámetros, afinado previamente sobre GLUE SST-2. Sobre esa base se aplica el operador de compresión `frandi_compressor` de NeuralOps en el rango k=128, que reduce físicamente el número de parámetros a 45.782.786 (-58,18 %), logrando un ratio de compresión de 2,391x.

El proceso de compresión se evaluó en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). Cuando la compresión en modo zero-shot degrada la accuracy más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango k=128, la accuracy zero-shot cae al 52,41 % y la recuperación LoRA la eleva al 75,11 %, una mejora de 22,7 puntos porcentuales. El checkpoint serializado incluye los factores de bajo rango y los adaptadores LoRA ya integrados en el `state_dict`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0=negativo, 1=positivo) sobre textos de la tarea GLUE SST-2.
- Inferencia de texto con el tokenizador estándar `bert-base-uncased` (vocabulario WordPiece en minúsculas).
- Carga mediante dos vías documentadas: reconstrucción manual de la topología comprimida con `compress_model` de NeuralOps y carga de pesos con `load_state_dict(strict=False)`, o la API de alto nivel `load_surgeried_model` del hub de NeuralOps.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: es un clasificador de secuencia.
- Soporte multilingüe limitado al inglés, coherente con el modelo base `bert-base-uncased`.

## Casos de uso

- Clasificación de reseñas de producto en inglés en entornos de prototipado: el modelo devuelve una etiqueta binaria de sentimiento con 75,11 % de accuracy en SST-2, suficiente para validar pipelines de análisis de opinión antes de invertir en modelos mayores.
- Evaluación comparativa de técnicas de compresión: sirve como referencia reproducible del compromiso entre ratio de compresión (2,391x), tamaño en disco (87,4 MB) y precisión (75,11 %) frente a los rangos k=256, 64 y 32 documentados en `compression_summary.json`.
- Despliegue en entornos con memoria restringida: al ocupar 87,4 MB de pesos, el modelo puede cargarse en CPU o en GPU de gama baja para tareas de clasificación por lotes donde no se requiere la precisión del profesor.
- Filtrado previo de contenido en pipelines de datos: clasificar comentarios o titulares en inglés como positivos o negativos para enrutar o priorizar revisiones humanas.
- Monitorización de opinión en redes sociales o foros en inglés: procesar grandes volúmenes de texto corto con un coste de cómputo reducido, aceptando el margen de error del 16,52 % respecto al profesor.
- Docencia e investigación sobre adaptadores LoRA y compresión: el repositorio incluye la telemetría completa de los cuatro rangos evaluados, lo que permite reproducir el experimento de recuperación con LoRA de rango 8 en 50 pasos.
- Integración como componente de clasificación en aplicaciones de análisis de sentimiento de baja latencia: al ser un encoder de 12 capas comprimido, la inferencia es más ligera que la del BERT-base original.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validation) | Accuracy | 75,11 |

Evaluación multi-rango publicada en la model card (validación SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 66,51 % | -25,12 % |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 75,11 % | -16,52 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 72,59 % | -19,04 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 70,76 % | -20,87 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 45,78 millones de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 183 MB, y el checkpoint serializado pesa 87,4 MB.
- GPU recomendadas: el autor evaluó el proceso de compresión y recuperación en una NVIDIA GeForce RTX 3090 (24 GB). Para inferencia, cualquier GPU con al menos 1 GB de VRAM libre es suficiente, así como CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la model card documenta la carga mediante la librería NeuralOps (`compress_model` y `load_surgeried_model`) junto con `transformers` (`AutoTokenizer`, `BertForSequenceClassification`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA de 50 pasos, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-frandi-compressor-sst2` (k=128) | 45.782.786 | No disponible (base: 512) | 75,11 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor afinado en SST-2) | 109.483.778 | 512 | 91,63 % (según la model card) | Apache 2.0 | Hugging Face |
| Variante k=256 del mismo zoo | 67.016.450 | No disponible (base: 512) | 66,51 % | MIT | Hugging Face |
| Variante k=32 del mismo zoo | 29.857.538 | No disponible (base: 512) | 70,76 % | MIT | Hugging Face |

La comparativa con otros modelos de clasificación de sentimiento de la misma categoría (por ejemplo, RoBERTa-base afinado en SST-2) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La accuracy de 75,11 % supone una pérdida de 16,52 puntos porcentuales respecto al profesor (91,63 %), por lo que no es adecuado para aplicaciones donde la precisión sea crítica.
- Los resultados del `model-index` están marcados como no verificados (`verified: false`); proceden del autor y no han sido reproducidos de forma independiente.
- El modelo solo soporta inglés; cualquier texto en otro idioma producirá predicciones sin garantía.
- La carga requiere reconstruir la topología comprimida con NeuralOps antes de aplicar `load_state_dict(strict=False)`; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto al de SST-2 (reseñas de películas).
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene revisar las condiciones de ambos al redistribuir.
- El repositorio tiene 62 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos específicos del checkpoint comprimido; los sesgos heredados de `bert-base-uncased` y de SST-2 no se han analizado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-frandi-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
