# tahamajs/bert-alibi-sst2

## Resumen

`tahamajs/bert-alibi-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 del benchmark GLUE) construido sobre `google-bert/bert-base-uncased` en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo ALiBi (Attention with Linear Biases), una variante de atención subcuadrática. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, una librería experimental de arquitecturas de atención eficientes. El modelo se distribuye como pesos modulares de solo atención más la cabeza de clasificación, destilados desde el BERT base original.

La relevancia del modelo es metodológica más que de producto: demuestra que es posible reemplazar la atención cuadrática por ALiBi en un transformer preentrenado y recuperar prácticamente todo el rendimiento del profesor mediante destilación de representaciones en caché (protocolo "Cached Representation Distillation"), sin necesidad de mantener el profesor en VRAM durante el entrenamiento. El resultado reportado es un 91,40 % de accuracy en SST-2 frente al 91,63 % del profesor, partiendo de un 83,03 % del alumno sin destilar.

El modelo es pequeño (base BERT de 110 M de parámetros, con solo ~55 MB de pesos de atención en FP16), monolingüe en inglés y está pensado como artefacto de investigación reproducible, no como modelo de producción general. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención ALiBi (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (base BERT congelado) + pesos de atención y cabeza de clasificación destilados (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite 512 tokens; la model card no especifica el contexto efectivo con ALiBi) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, solo atención y cabeza de tarea); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 de dimensión oculta, 12 cabezas de atención, encoder bidireccional) y reemplaza en todas las capas el mecanismo de atención softmax estándar por ALiBi, que introduce sesgos lineales dependientes de la distancia entre posiciones en lugar de una matriz de atención completamente cuadrática. Según la model card, la complejidad operativa efectiva pasa de O(N²) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parámetros de atención y la cabeza de clasificación.

El entrenamiento sigue el protocolo de destilación de representaciones en caché de NeuralOps, en dos etapas: una primera de alineamiento de subespacio oculto y una segunda con KL sobre logits más entropía cruzada de la tarea. El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante el entrenamiento. La ejecución física se realizó en una NVIDIA RTX 3090 de 24 GB: 248 pasos de optimización, 47,2 segundos de duración, throughput efectivo de 43.002,5 tokens/s y pico de VRAM de 8.487 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés, específicamente afinada para SST-2.
- Clasificación de secuencias cortas de texto; no está diseñado para generación.
- Representaciones contextuales de BERT-base subyacentes, potencialmente reutilizables para otras tareas de comprensión del lenguaje previo fine-tuning.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking ni capacidades de visión o audio.
- Multilingüismo: no; solo inglés.
- Carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `neuralops.hub`.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto en inglés: el modelo devuelve directamente una etiqueta binaria sobre textos cortos, adecuado para pipelines de análisis de opinión a bajo coste computacional.
- Moderación de comentarios en foros angloparlantes: filtro de primera pasada para detectar tono negativo antes de revisiones más costosas.
- Enrutamiento de tickets de soporte: clasificar la polaridad de un mensaje entrante para priorizar escalados según urgencia percibida.
- Investigación en atención eficiente: sirve como caso de referencia reproducible para comparar ALiBi frente a atención softmax en tareas de clasificación con presupuesto de VRAM reducido.
- Docencia y experimentación con destilación: el protocolo de destilación en caché y los pesos modulares de 55 MB facilitan reproducir el experimento en una única GPU de consumo.
- Análisis de encuestas abiertas: procesamiento por lotes de respuestas cortas en inglés con throughput alto gracias al tamaño reducido del modelo.
- Baseline en benchmarks GLUE: punto de comparación para arquitecturas de atención subcuadrática en SST-2.

## Benchmarks y rendimiento

Evaluación reportada en la partición de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Alumno ALiBi pre-destilacion | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 83,03 % | 91,40 % | +8,37 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2994 | No disponible |

Telemetría de entrenamiento (RTX 3090, 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 47,2 s |
| Pasos de optimizacion | 248 |
| Throughput efectivo | 43.002,5 tokens/s |
| Pico de VRAM | 8.487 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP16 para el conjunto completo (base BERT de 110 M más pesos de atención); los pesos descargados son solo ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se validó en RTX 3090.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles; el throughput de 43.002,5 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-alibi-sst2` | 110 M (base) + ~55 MB atención | No disponible | 91,40 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con alternativas de atención eficiente (Longformer, BigBird, Performer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe en inglés; no debe usarse con textos en castellano u otros idiomas.
- Entrenado exclusivamente en SST-2; no generaliza a otras tareas de clasificación sin fine-tuning adicional.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero puede producir clasificaciones erróneas en dominios alejados del corpus de reseñas de películas.
- Sesgos heredados de `bert-base-uncased` y de SST-2: posible sesgo de dominio, de registro y demográfico.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- La dependencia de la librería `neuralops` y del shim de carga remota puede romper la compatibilidad con versiones futuras de `transformers`.
- La licencia MIT permite uso comercial, pero el modelo base BERT subyacente conserva su licencia Apache 2.0, que debe respetarse.
- El checkpoint es un artefacto de investigación con 138 descargas y sin validación comunitaria; no se recomienda como componente crítico en producción sin evaluación propia.
- No se documenta el comportamiento con secuencias superiores a las vistas en entrenamiento ni el contexto efectivo con ALiBi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-alibi-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
