# tahamajs/bert-comp-a3-compressor-sst2

## Resumen

bert-comp-a3-compressor-sst2 es un checkpoint de BERT-base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido con el motor `a3_compressor` de la librería NeuralOps, desarrollada por tahamajs. El modelo resuelve una tarea concreta: clasificación binaria de sentimiento en inglés, manteniendo una exactitud del 91,17 % en el split de validación de SST-2 frente al 91,63 % del modelo docente sin comprimir.

La relevancia de este checkpoint no está en la tarea en sí, sino en que publica de forma reproducible una metodología de compresión física de pesos mediante SVD factorizado con conciencia de activaciones (ponderación E[x²]), búsqueda de rango STRS y recalibración de LayerNorm. El rango seleccionado, k=256, reduce el número de parámetros de 109.483.778 a 102.405.890 (-6,46 %, ratio 1,069x) con una pérdida de exactitud de 0,46 puntos porcentuales.

El repositorio ocupa 0,2 GB e incluye el state dict comprimido, la configuración con metadatos de compresión y un resumen de telemetría con la evaluación Pareto en cuatro rangos (256, 128, 64 y 32). Está pensado como caso de estudio dentro de un "compressor zoo" para comparar estrategias de compresión de modelos transformer con el mismo docente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión oculta D=768 |
| Parametros totales | 102.405.890 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no especificado en la model card) |
| Tipos de cuantizacion | no disponible; la compresión es por factorización SVD de bajo rango (k=256), no cuantización |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict PyTorch); no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `google-bert/bert-base-uncased`: un transformer encoder bidireccional de 12 capas, dimensión oculta 768 y 12 cabezas de atención, preentrenado en inglés con enmascaramiento de tokens y predicción de siguiente frase, y afinado posteriormente sobre GLUE SST-2 con `BertForSequenceClassification` y `num_labels=2`. La model card indica que el docente alcanza 91,63 % de exactitud en validación; no se detallan el número de tokens de preentrenamiento ni la composición del dataset más allá de la referencia a `nyu-mll/glue`.

Sobre ese docente se aplica `A3Compressor`, un compresor de bajo rango basado en SVD factorizado con conciencia de activaciones: pondera la matriz por E[x²] (segundo momento de las activaciones), aplica opcionalmente blanqueado de Cholesky completo, usa búsqueda de rango STRS y recalibra las LayerNorm tras la factorización. En el rango publicado (k=256) no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`); la metodología contempla una cura LoRA de r=8, 50 pasos, lr=2e-4 y 45 s de presupuesto cuando la compresión sin ajuste cae más de 2,0 puntos porcentuales con una reducción superior a 1,10x. Los pesos resultantes se serializan con los factores de bajo rango ya incorporados.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de una o dos frases, típica de SST-2.
- Inferencia directa con `AutoTokenizer` y `BertForSequenceClassification` tras reconstruir la topología de compresión y cargar el state dict con `strict=False`.
- Carga simplificada mediante la API de Hub de NeuralOps (`neuralops.hub.load_surgeried_model`).
- Metadatos de compresión consultables en `config.json` (`compression_method`, `compression_rank`) y `compression_summary.json`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un clasificador de secuencias con dos etiquetas.
- Multilingüe: no; el vocabulario y el entrenamiento son solo en inglés.

## Casos de uso

- Moderación de reseñas y opiniones en inglés: el modelo clasifica polaridad binaria con una ventana de 512 tokens, suficiente para reseñas de producto o comentarios de una o dos frases.
- Análisis de satisfacción en encuestas NPS: se puede procesar cada respuesta abierta en inglés y agregar la proporción de positivos por segmento.
- Priorización de tickets de soporte: etiquetar automáticamente mensajes de clientes en inglés como positivos o negativos para enrutar los negativos a un equipo humano antes.
- Investigación sobre compresión de modelos: sirve como referencia reproducible dentro del compressor zoo de NeuralOps para comparar rangos k=256, 128, 64 y 32 sobre el mismo docente y dataset.
- Docencia y experimentación en eficiencia: permite reproducir el flujo completo (docente, compresión, evaluación en validación, telemetría) en una GPU de consumo de 24 GB como la RTX 3090 empleada por el autor.
- Base para afinado ligero posterior: al conservar la arquitectura BERT-base, se puede partir de este checkpoint comprimido para afinar tareas de clasificación en inglés con menos parámetros que el docente original.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados independientemente) sobre GLUE SST-2, split de validación, en NVIDIA GeForce RTX 3090 (24 GB):

| Modelo / rango | Ratio fisico | Parametros (reduccion) | Exactitud SST-2 | Delta vs docente (91,63 %) |
|---|---:|---:|---:|---:|
| Docente `bert-base-uncased` fine-tuned SST-2 | 1,00x | 109.483.778 (0 %) | 91,63 % | 0,00 |
| `a3_compressor` k=256 (checkpoint publicado) | 1,07x | 102.405.890 (-6,5 %) | 91,17 % | -0,46 |
| `a3_compressor` k=128 | 1,08x | 101.177.090 (-7,6 %) | 90,14 % | -1,49 |
| `a3_compressor` k=64 | 1,06x | 103.289.090 (-5,7 %) | 90,71 % | -0,92 |
| `a3_compressor` k=32 | 1,05x | 104.439.554 (-4,6 %) | 91,17 % | -0,46 |

La model card indica que el rango k=256 se obtuvo en modo zero-shot (sin cura LoRA). No se han publicado resultados de benchmarks adicionales fuera de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido son unos 0,2 GB en disco; en FP32 ocupa aproximadamente 0,4 GB de VRAM, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe en tarjetas de gama de entrada.
- GPU de consumo: sí, cabe ampliamente en RTX 3060, RTX 4060, GTX 1660 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: la model card solo documenta el flujo nativo con `transformers` más `neuralops` para reconstruir la topología comprimida antes de cargar `pytorch_model.bin`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF ni safetensors, estas herramientas no están verificadas.
- Latencia y throughput: no disponibles; no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-a3-compressor-sst2` (k=256) | 102.405.890 | 512 tokens (no especificado en la card) | 91,17 % | MIT | Hugging Face, formato PyTorch con NeuralOps |
| `google-bert/bert-base-uncased` fine-tuned SST-2 (docente referido) | 109.483.778 | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `a3_compressor` k=128 (mismo zoo) | 101.177.090 | 512 tokens | 90,14 % | MIT | Solo telemetría en `compression_summary.json`, no serializado en este repo |
| `a3_compressor` k=32 (mismo zoo) | 104.439.554 | 512 tokens | 91,17 % | MIT | Solo telemetría en `compression_summary.json`, no serializado en este repo |

No hay en la información disponible comparativas con otras familias de clasificadores (RoBERTa, DeBERTa, DistilBERT) para esta tarea concreta.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no sirve para otras tareas sin adaptación ni para otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos sarcásticos, negaciones complejas o fuera de dominio, típico de un modelo afinado únicamente en SST-2.
- La exactitud de 91,17 % procede de validación de SST-2 con 872 muestras y está marcada como no verificada (`verified: false`) en el model-index.
- La carga no es directa con `from_pretrained` estándar: requiere reconstruir la topología con `compress_model(model, {"compressors": [{"method": "a3_compressor", "rank": 256}]})` y cargar el state dict con `strict=False`, lo que obliga a instalar la librería NeuralOps y fijar la versión.
- No se distribuyen pesos en safetensors ni GGUF, por lo que las rutas de despliegue habituales (llama.cpp, Ollama, vLLM) no están soportadas de fábrica.
- Licencia MIT, permisiva para uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0, por lo que conviene revisar ambas condiciones si se redistribuye.
- El checkpoint es un experimento de compresión con una reducción modesta (6,5 % de parámetros); su valor principal es metodológico, no la mejora en eficiencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-a3-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de A3Compressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/a3_compressor.py
- Dataset GLUE (nyu-mll/glue): no disponible como enlace directo en la información proporcionada
