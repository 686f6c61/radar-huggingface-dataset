# tahamajs/bert-comp-auto-svd-sst2

## Resumen

`bert-comp-auto-svd-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante la técnica `auto_svd` (`AutoSVDCompressor`) de la librería NeuralOps, desarrollada por tahamajs. El modelo aplica una descomposición SVD de bajo rango guiada por perfiles de sensibilidad Fisher y Gram, con asignación de rango multiobjetivo tipo Pareto, y un posterior "healing" mediante LoRA para recuperar parte de la precisión perdida por la compresión.

El resultado es un checkpoint físicamente comprimido a rango `k=32` con 69.414.338 parámetros (frente a los 109.483.778 del BERT-base original), lo que supone una reducción del 36,6 % y una ratio de compresión física de 1,577x. La precisión final en la validación de SST-2 es del 73,28 %, frente al 91,63 % del modelo profesor, una caída de 18,35 puntos porcentuales. Es relevante como ejemplo reproducible de compresión agresiva de transformers con recuperación parcial mediante adaptadores de bajo rango, empaquetado en un repositorio de 0,1 GB con pesos en `pytorch_model.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con SVD de bajo rango (`auto_svd`, rango k=32) y LoRA healing (r=8) |
| Parametros totales | 69.414.338 (modelo comprimido); 109.483.778 en el BERT-base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el BERT-base original soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch con factores de bajo rango y adaptadores LoRA integrados), más `config.json`, `compression_summary.json` y activos del tokenizador `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión 768 con 109.483.778 parámetros, afinado previamente en GLUE SST-2. Sobre ese checkpoint se aplica el compresor `auto_svd` de NeuralOps, que combina un perfilador de sensibilidad basado en Fisher y matrices de Gram con una asignación de rango multiobjetivo tipo Pareto. El rango seleccionado para el checkpoint publicado es `k=32`, lo que reduce el recuento de parámetros a 69.414.338 (−36,60 %) con una ratio de compresión física de 1,577x.

Tras la compresión en frío (zero-shot), la precisión en SST-2 cae al 61,70 %. NeuralOps aplica entonces un "healing" con LoRA de rango `r=8`, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, que eleva la precisión al 73,28 %. La evaluación multi-rango (k=256, 128, 64 y 32) se realizó físicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre el split de validación de GLUE SST-2 (872 muestras), y en los cuatro rangos evaluados se reporta el mismo resultado tras el healing.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de una sola frase o párrafo corto, típico de SST-2.
- Codificación contextual de hasta 512 tokens (límite estándar de BERT-base; no se especifica si la compresión altera este límite).
- Inferencia en CPU o GPU con `transformers` (`BertForSequenceClassification`) tras reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model`.
- Carga directa desde el Hub mediante la API `neuralops.hub.load_surgeried_model`.
- No se reportan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio; el modelo es exclusivamente un clasificador discriminativo.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con un coste de inferencia reducido gracias a la compresión del 36,6 % de parámetros, adecuado para lotes grandes en CPU.
- Filtrado previo en pipelines de moderación de contenido: como clasificador rápido de polaridad, permite descartar o priorizar mensajes antes de pasarlos a un modelo generativo más costoso.
- Clasificación de encuestas de satisfacción (NPS, CSAT) en texto libre: se integra en un servicio REST con `transformers` y devuelve la etiqueta binaria por respuesta.
- Monitorización de menciones de marca en redes sociales: al tener un checkpoint de 0,1 GB, puede desplegarse en instancias pequeñas con throughput alto para volúmenes moderados de tuits o comentarios.
- Benchmarking de técnicas de compresión: sirve como referencia reproducible para comparar `auto_svd` frente a otras estrategias (poda estructurada, cuantización, destilación) sobre la misma tarea y el mismo profesor.
- Prototipado de investigación en eficiencia de modelos: el repositorio incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, útil para estudiar curvas de Pareto precisión-compresión.
- Docencia y experimentación con LoRA healing: el flujo de compresión + adaptadores de bajo rango es un caso práctico para enseñar recuperación de precisión tras poda.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 73,28 % |

Comparación interna reportada en la model card (evaluación física en RTX 3090 sobre 872 muestras de validación):

| Modelo / configuracion | Ratio fisico | Parametros | Zero-shot Acc | Healed Acc | Delta vs profesor |
|---|---|---|---|---|---|
| BERT-base SST-2 (profesor) | 1,00x | 109.483.778 | — | 91,63 % | 0,00 |
| `auto_svd` k=256 | 1,58x | 69.414.338 | 61,70 % | 73,28 % | −18,35 |
| `auto_svd` k=128 | 1,58x | 69.414.338 | 61,70 % | 73,28 % | −18,35 |
| `auto_svd` k=64 | 1,58x | 69.414.338 | 61,70 % | 73,28 % | −18,35 |
| `auto_svd` k=32 (publicado) | 1,58x | 69.414.338 | 61,70 % | 73,28 % | −18,35 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 132,6 MB según la model card (repositorio de 0,1 GB); en float32 ocupa aproximadamente 0,28 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es lo bastante pequeño para ejecutarse en RTX 3060, RTX 4060, GTX 1660 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU con latencias de milisegundos por muestra en lotes pequeños.
- Opciones de despliegue: `transformers` (`BertForSequenceClassification`) tras reconstruir la topología con `neuralops.core.compression_pipeline.compress_model`; carga directa con `neuralops.hub.load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es `pytorch_model.bin` con topología comprimida específica de NeuralOps).
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de healing LoRA fue de 45 segundos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-auto-svd-sst2` (k=32) | 69,4 M | No disponible (BERT-base: 512) | 73,28 % | MIT | Hugging Face, requiere NeuralOps para reconstruir |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparación con DistilBERT se ofrece como referencia de tamaño similar (66,9 M frente a 69,4 M), pero no se dispone de su precisión en SST-2 en la información proporcionada para comparar rendimiento de forma directa. El checkpoint comprimido de NeuralOps exige una dependencia adicional (`neuralops`) para reconstruir la arquitectura antes de cargar los pesos, a diferencia de los modelos estándar de `transformers`.

## Limitaciones y advertencias

- Caída de precisión severa: 73,28 % frente al 91,63 % del profesor, una pérdida de 18,35 puntos porcentuales que lo hace inadecuado para producción en tareas sensibles al rendimiento.
- El resultado de 73,28 % está marcado como `verified: false` en el `model-index`; no ha sido validado de forma independiente.
- Solo soporta inglés y solo clasificación binaria de sentimiento en el dominio SST-2 (reseñas de películas); su generalización a otros dominios no está documentada.
- La carga requiere reconstruir la topología comprimida con NeuralOps antes de aplicar el `state_dict`; no es un checkpoint estándar de `transformers` y puede romper con versiones futuras de la librería o de PyTorch.
- Los cuatro rangos evaluados (k=256, 128, 64, 32) reportan idénticos parámetros y precisión, lo que sugiere que la asignación Pareto convergió al mismo punto o que la telemetría no distingue configuraciones; conviene tratarlo con cautela.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o con sarcasmo, agravado por la compresión.
- Licencia MIT, permisiva para uso comercial, pero el código de NeuralOps y sus dependencias deben revisarse por separado.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo con soporte de comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-auto-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `auto_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/auto_svd.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
