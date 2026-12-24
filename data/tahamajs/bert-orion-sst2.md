# tahamajs/bert-orion-sst2

## Resumen

`tahamajs/bert-orion-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros), publicado por el autor `tahamajs` bajo la librería `neuralops`. Su rasgo diferencial es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `orion`, una atención subcuadrática de complejidad efectiva O(N) u O(N log N) procedente de la librería NeuralOps.

El modelo está especializado en la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento) y se ha obtenido mediante destilación de representaciones con el protocolo *Cached Representation Distillation* de NeuralOps, que evita asignar VRAM del modelo profesor cacheando representaciones offline. El resultado reportado es un 77,52 % de exactitud en la partición de validación de SST-2, frente al 91,63 % del profesor `bert-base-uncased` y el 51,15 % del estudiante antes de la destilación.

Es relevante ahora por su enfoque de serialización modular: el repositorio no redistribuye los pesos completos de BERT, sino únicamente los pesos de atención destilados y la cabeza de clasificación en FP16 (~55 MB en `attention_weights.safetensors`), reconstruyendo el resto desde `bert-base-uncased` mediante código remoto. Es un caso de estudio útil sobre atención subcuadrática aplicada a modelos pequeños con presupuesto de cómputo reducido (101 pasos de optimización, 56,3 s en una RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `orion` en las 12 capas (sustituye la atención softmax cuadrática) |
| Parametros totales | 110 M (arquitectura base `bert-base-uncased`); el repo solo almacena ~55 MB de pesos de atención y cabeza de clasificación en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, no especificada en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atención serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, serialización `attention_only_fp16`) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza estándar (O(N²)) por el mecanismo `orion` de NeuralOps, de complejidad efectiva O(N) u O(N log N). La serialización es modular: solo se publican los parámetros de atención entrenados y la cabeza de clasificación de secuencia; el resto de pesos congelados se inicializan al cargar desde `bert-base-uncased`, por lo que la inferencia requiere `trust_remote_code=True` o la API de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`).

El entrenamiento consistió en destilación de conocimiento en dos etapas (alineamiento de subespacio oculto y después KL de logits más entropía cruzada de la tarea) sobre GLUE SST-2, con un protocolo de caché offline de representaciones del profesor que elimina su consumo de VRAM. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif) durante 56,3 s, con 101 pasos de optimización, 10 282 MB de VRAM pico y un throughput efectivo de 14 685,8 tokens/s. No se especifica el número de tokens de entrenamiento del dataset ni si hubo RLHF o DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en inglés sobre la tarea SST-2 de GLUE.
- Clasificación de secuencias de texto mediante `AutoModelForSequenceClassification` o la API de NeuralOps Hub.
- Atención subcuadrática con escalado asintótico O(N) u O(N log N) para secuencias largas (el beneficio práctico depende de la longitud de entrada, no cuantificada en la card).
- Carga modular: reconstrucción de los pesos base congelados de `bert-base-uncased` y aplicación en tiempo de carga de los pesos destilados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni modo de razonamiento extendido: el modelo es exclusivamente un clasificador de secuencia.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o de opiniones en redes sociales en inglés: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de moderación o monitorización de marca con volumen alto y baja latencia.
- Enrutado de tickets de soporte por polaridad emocional: clasificar mensajes de clientes como positivos o negativos antes de asignarlos a colas de atención prioritaria o de recuperación.
- Filtrado de comentarios en plataformas UGC: usar la salida binaria como señal preliminar para priorizar revisiones humanas de contenido negativo.
- Investigación sobre atención subcuadrática: punto de partida reproducible (101 pasos, 56 s en RTX 3090) para comparar mecanismos `orion` frente a atención cuadrática en tareas GLUE.
- Evaluación de destilación con caché offline de representaciones: referencia de la ganancia reportada (+26,38 puntos de exactitud en SST-2 al pasar de estudiante pre-KD a post-KD) para validar el protocolo NeuralOps.
- Prototipado ligero en entornos con poca VRAM: al descargar solo ~55 MB de pesos de atención y cabeza, permite iterar sobre la cabeza de clasificación sin redistribuir el modelo completo de 110 M de parámetros.
- Componente base para ajuste fino (fine-tuning) posterior en subconjuntos de datos de sentimiento en inglés con requisitos de cómputo moderados.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor `bert-base-uncased` | Estudiante `orion` pre-KD | `orion` destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 51,15 % | 77,52 % | +26,38 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5747 | Convergencia reportada |

Telemetría de entrenamiento: 101 pasos, 56,3 s en RTX 3090 24 GB, 10 282 MB de VRAM pico, 14 685,8 tokens/s efectivos.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas GLUE distintas de SST-2 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no cuantificada en la card; con la arquitectura base de 110 M de parámetros y pesos de atención en FP16 (~55 MB) más los pesos base de `bert-base-uncased`, cabe holgadamente en GPUs de menos de 4 GB.
- El único hardware documentado por el autor es la NVIDIA GeForce RTX 3090 de 24 GB empleada en la destilación (10 282 MB de pico).
- Cabe en GPUs de consumo: por tamaño (110 M de parámetros) es viable en RTX 3060, RTX 4090 o incluso CPU, aunque no hay mediciones publicadas de latencia en inferencia.
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` (ejemplo oficial de `AutoModelForSequenceClassification`) y la API NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert`, `neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles; solo se reporta el throughput de entrenamiento (14 685,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-orion-sst2` | 110 M (base) | No disponible | 77,52 % (validación) | MIT | Hugging Face, código remoto necesario |
| `google-bert/bert-base-uncased` (profesor) | 110 M | No disponible | 91,63 % (reportado en la card) | Apache-2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparación se limita a tamaño y licencia: la card no incluye resultados de modelos externos, por lo que los valores de SST-2 de las alternativas están marcados como no disponibles.

## Limitaciones y advertencias

- Exactitud de 77,52 % en SST-2 frente al 91,63 % del profesor: el modelo distilado pierde 14,11 puntos absolutos respecto a `bert-base-uncased` en la misma tarea.
- Solo idioma inglés y solo tarea SST-2: no es un modelo de propósito general y no se ha evaluado en otras tareas GLUE ni en dominios distintos de reseñas en inglés.
- Riesgo de sesgo y alucinación: no hay análisis de sesgos publicado; al ser un clasificador binario, el riesgo se traduce en falsos positivos y negativos de sentimiento, no en texto generado.
- Dependencia de código remoto: cargar el modelo exige `trust_remote_code=True` o la librería `neuralops`, lo que introduce riesgo de ejecución de código de terceros y de ruptura si cambia el shim `modeling_neuralops_bert.py`.
- Licensing: MIT permite uso comercial, pero conviene verificar la licencia de la base `bert-base-uncased` (Apache-2.0) y cualquier reclamación de la organización Hoosha AI en la card.
- Repositorio sin validación comunitaria: 26 descargas, 0 likes y actualizado en diciembre de 2026; los resultados son autoreportados y no han sido replicados de forma independiente.
- La métrica se reporta sobre la partición de validación de SST-2 (872 muestras), no sobre el test oficial, por lo que no es directamente comparable con números publicados del leaderboard de GLUE.
- El repositorio no redistribuye los pesos completos: en producción requiere acceso a `bert-base-uncased` y conectividad al Hub o almacenamiento local del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-orion-sst2
- GitHub NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
