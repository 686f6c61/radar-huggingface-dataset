# sunvimama/bert-finetuned-ner

## Resumen

`sunvimama/bert-finetuned-ner` es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante ajuste fino de `google-bert/bert-base-cased` para la tarea de clasificación de tokens (`token-classification`). Lo publica el usuario `sunvimama` en Hugging Face y sigue el flujo estándar de `Trainer` de la librería Transformers, con la model card generada automáticamente. El checkpoint resultante pesa unos 107,7 millones de parámetros y se distribuye en formato `safetensors` bajo licencia Apache 2.0.

El modelo resuelve la extracción de entidades en texto (personas, organizaciones, localizaciones u otras categorías definidas por el esquema de etiquetas del dataset de ajuste) etiquetando cada token de la secuencia. Según la evaluación declarada por el autor, alcanza un F1 de 0,9438, una precisión de 0,9373, una exhaustividad de 0,9504 y una exactitud de 0,9865 sobre el conjunto de validación, con una pérdida de 0,0609 tras tres épocas de entrenamiento.

Su relevancia es limitada pero práctica: sirve como ejemplo reproducible de ajuste fino de BERT para NER y como punto de partida para tareas de extracción de información en pipelines de NLP. No obstante, la documentación es mínima (el dataset de entrenamiento figura como desconocido y no hay resultados en el `model-index`), por lo que cualquier uso en producción exigiría validar el esquema de etiquetas y el dominio de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (`bert-base-cased`), 12 capas, clasificación de tokens |
| Parametros totales | 107.726.601 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base `bert-base-cased` admite 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible en los metadatos del Hub (el modelo base es de vocabulario en inglés con distinción de mayúsculas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 2,2 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder BERT base con vocabulario cased (distingue mayúsculas y minúsculas), sobre el que se añade una cabeza de clasificación de tokens para etiquetado BIO o similar. El ajuste fino se realizó con hiperparámetros estándar: tasa de aprendizaje de 2e-5, tamaño de lote de 8 en entrenamiento y evaluación, 3 épocas, optimizador AdamW (`ADAMW_TORCH_FUSED`, betas 0,9 y 0,999, epsilon 1e-8), planificador lineal y semilla 42. El entrenamiento se ejecutó en CPU (PyTorch 2.14.1+cpu) con Transformers 5.24.1, Datasets 5.0.1 y Tokenizers 0.23.3.

No se documenta el conjunto de datos de ajuste (la model card indica "unknown dataset"), ni el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO, algo esperable en un modelo encoder de clasificación. Tampoco se describe ninguna innovación técnica adicional: es un ajuste fino supervisado convencional sobre BERT. La evolución por épocas muestra mejora monótona del F1 (0,9112 en la época 1, 0,9395 en la 2 y 0,9438 en la 3) y descenso de la pérdida de validación hasta 0,0609, sin señales claras de sobreajuste en el rango entrenado.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas sobre texto en inglés (esquema de etiquetas no documentado).
- Generación de etiquetas por token con probabilidades asociadas, útil para extracción estructurada de entidades.
- No dispone de generación de texto libre, razonamiento multi-paso ni capacidades de chat.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no disponibles: el vocabulario cased del modelo base está orientado al inglés.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de entidades en documentos empresariales: el modelo etiqueta tokens para identificar personas, organizaciones y localizaciones en contratos o informes, siempre que el esquema de etiquetas coincida con el del ajuste.
- Anonimización previa a publicación de datos: al detectar entidades nombradas, se pueden enmascarar nombres y organizaciones antes de compartir textos internos, reduciendo el riesgo de fuga de información personal.
- Enriquecimiento de bases de datos y CRM: procesar descripciones de clientes o correos entrantes para poblar campos estructurados (empresa, contacto, ubicación) en un pipeline por lotes.
- Indexación y búsqueda semántica sobre corpus: generar metadatos de entidades que alimenten un motor de búsqueda o un sistema de recuperación documental.
- Análisis de noticias y monitorización de medios: detectar actores y lugares mencionados en titulares y cuerpos de noticia para construir series temporales de menciones.
- Punto de partida para ajuste adicional: al estar bajo Apache 2.0 y con pesos en `safetensors`, sirve como checkpoint inicial para reentrenar con un dataset propio y un esquema de etiquetas específico de dominio.
- Evaluación comparativa de pipelines NER: referencia reproducible para medir el impacto de cambios en tokenización, truncado o postprocesado de etiquetas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card. El `model-index` no contiene entradas de resultados.

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Perdida de entrenamiento | 0,0767 | 0,0363 | 0,0206 |
| Perdida de validacion | 0,0717 | 0,0638 | 0,0609 |
| Precision | 0,8928 | 0,9324 | 0,9373 |
| Recall | 0,9303 | 0,9467 | 0,9504 |
| F1 | 0,9112 | 0,9395 | 0,9438 |
| Exactitud | 0,9801 | 0,9856 | 0,9865 |

No se han publicado resultados de benchmarks (MMLU, GLUE, CoNLL u otros) en la información disponible, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 0,43 GB para los pesos (107,7 M de parámetros) más la memoria de activaciones, que depende de la longitud de secuencia y del tamaño de lote.
- VRAM estimada en FP16/BF16: alrededor de 0,22 GB de pesos, viable en cualquier GPU con 2 GB o más de memoria.
- GPU recomendadas: no requiere GPUs de gama alta; cabe holgadamente en RTX 3060, RTX 4090, A10, L4, A100 y H100, así como en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 2 GB de VRAM; incluso puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con el formato de Hugging Face, y exportación a ONNX o TorchScript para optimización. No se distribuyen pesos GGUF, por lo que `llama.cpp` u Ollama no son aplicables sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; con 107,7 M de parámetros sobre GPU moderna se espera latencia de milisegundos por secuencia de 512 tokens, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sunvimama/bert-finetuned-ner` | 107,7 M | No disponible | F1 0,9438 en su conjunto de validación | Apache 2.0 | Hugging Face |
| `dslim/bert-base-NER` | ~110 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |
| `dbmdz/bert-large-cased-finetuned-conll03-english` | ~335 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |
| `google-bert/bert-base-cased` (modelo base) | ~108 M | 512 tokens | No aplica (sin ajuste NER) | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento no es posible: los modelos alternativos no tienen métricas declaradas en la información proporcionada y el presente modelo mide su F1 sobre un conjunto de validación no documentado, por lo que los números no son equiparables entre sí.

## Limitaciones y advertencias

- Dataset de ajuste desconocido: la model card indica "unknown dataset", por lo que no se puede saber qué categorías de entidad reconoce ni en qué dominio fue entrenado.
- Esquema de etiquetas no documentado: el uso con textos fuera de ese esquema puede producir salidas incoherentes o vacías.
- Sin resultados en `model-index`: las métricas declaradas no están verificadas ni trazables a un benchmark público.
- Riesgo de alucinación en el sentido de falsos positivos de entidad: como clasificador de tokens, puede etiquetar fragmentos ambiguos sin que exista ninguna entidad real, especialmente con nombres propios poco frecuentes.
- Sesgos heredados de `bert-base-cased`: la información disponible no incluye análisis de sesgo demográfico o cultural.
- Idiomas: no hay idiomas declarados en los metadatos; el vocabulario cased del modelo base está orientado al inglés, por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada explícitamente; se asume el límite del modelo base (512 tokens), lo que obliga a segmentar documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el origen del dataset de entrenamiento y el cumplimiento de su licencia, dato ausente en la ficha.
- Modelo sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validación por la comunidad técnica.
- Para producción, convendría volver a validar en un conjunto de test propio con esquema idéntico antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sunvimama/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Librería Transformers: https://huggingface.co/docs/transformers
- Tarea de referencia `token-classification`: https://huggingface.co/docs/transformers/tasks/token_classification
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales asociados a este modelo.
