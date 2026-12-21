# tahamajs/bert-alibi-sst2

## Resumen

`tahamajs/bert-alibi-sst2` es un checkpoint de clasificación de secuencias derivado de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo ALiBi (Attention with Linear Biases) implementado en la librería NeuralOps. El autor es Mohammad Taha Majlesi (Hoosha AI) y el modelo está ajustado y destilado sobre la tarea SST-2 del benchmark GLUE para análisis de sentimiento binario en inglés.

El interés del checkpoint es metodológico: demuestra que se puede reemplazar la atención estándar $O(N^2)$ por una variante subcuadrática ($O(N)$ o $O(N \log N)$) y recuperar prácticamente el rendimiento del profesor original (`bert-base-uncased`, 91,63 % de accuracy en la validación de SST-2) mediante destilación de representaciones en caché, alcanzando un 91,40 % de accuracy con una huella de pesos de solo ~55 MB en FP16.

El repositorio sigue una serialización modular de "solo atención": no incluye los pesos completos del BERT base, sino únicamente los parámetros de atención ajustados y la cabeza de clasificación, que se combinan en tiempo de carga con los pesos congelados de `bert-base-uncased` mediante código remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder de 12 capas) con atención ALiBi subcuadrática en lugar de softmax cuadrática |
| Parametros totales | 110 M (arquitectura base BERT-Base); el repositorio solo almacena los parámetros de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serialización modular de solo atención) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y sustituye en todas las capas el mecanismo de multi-head attention estándar por ALiBi, que introduce sesgos lineales dependientes de la distancia en las puntuaciones de atención. Según la model card, esto reduce la complejidad operativa efectiva de $O(N^2)$ a $O(N)$ o $O(N \log N)$.

El ajuste se realizó con el protocolo "NeuralOps Cached Representation Distillation": destilación en dos etapas (alineamiento de estados ocultos en subespacio y, después, KL sobre logits más entropía cruzada de la tarea) usando representaciones del profesor cacheadas offline, de modo que el profesor (`bert-base-uncased`) no ocupa VRAM durante el entrenamiento del estudiante. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB: 248 pasos de optimización, 47,2 s de duración, 43 002,5 tokens/s de throughput efectivo y un pico de VRAM de 8 487 MB.

## Capacidades

- Clasificación de secuencias binaria (análisis de sentimiento positivo/negativo) sobre texto en inglés.
- Clasificación de frases cortas y medianas propias de SST-2.
- Ejecución con atención subcuadrática ALiBi, pensada para escenarios donde el coste cuadrático de la atención estándar es un cuello de botella.
- Carga modular mediante código remoto (`trust_remote_code=True`) o mediante la API `neuralops.hub`.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está ajustado específicamente sobre SST-2 y ofrece un 91,40 % de accuracy en validación, suficiente para clasificación binaria de opiniones en pipelines de monitorización.
- Filtrado de retroalimentación en soporte técnico: clasificar tickets o mensajes entrantes como positivos o negativos para priorizar colas de atención, aprovechando el bajo coste de inferencia de un modelo de 110 M de parámetros.
- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar ALiBi frente a softmax cuadrática en tareas GLUE, con métricas de destilación y telemetría de entrenamiento publicadas.
- Destilación de modelos BERT en entornos con VRAM limitada: el protocolo de representaciones cacheadas permite reproducir el ajuste en una GPU consumer de 24 GB sin cargar el profesor en memoria.
- Evaluación de serialización modular de pesos: útil para validar flujos de carga que reconstruyen el modelo base congelado y aplican únicamente adaptadores de atención, reduciendo el tamaño de descarga a ~55 MB.
- Integración como componente de clasificación en pipelines de NLP más amplios: por ejemplo, como etapa de puntuación de sentimiento antes de un sistema de enrutamiento o de resumen, dado su bajo coste computacional.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`alibi`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 83,03 % | 91,40 % | +8,37 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2994 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110 M de parámetros en FP16 el modelo completo ronda los 220 MB de pesos, más activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento documentado se realizó en una RTX 3090 de 24 GB con un pico de 8 487 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, la API `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; sí se documenta un throughput de entrenamiento de 43 002,5 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-alibi-sst2` | 110 M (base) | No disponible | 91,40 % (validación) | MIT | Hugging Face, código remoto |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (validación) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Está ajustado exclusivamente para clasificación binaria de sentimiento (SST-2); no es un modelo de propósito general ni genera texto.
- El uso requiere `trust_remote_code=True` o la librería NeuralOps, lo que implica ejecutar código del autor y añade una dependencia no estándar frente a Transformers.
- Los pesos del repositorio son modulares (~55 MB): sin la carga automática de `bert-base-uncased` como base congelada, el checkpoint no es funcional por sí solo.
- La entropía cruzada de validación del estudiante (0,2994) es peor que la del profesor (0,2428), lo que sugiere logits menos calibrados aunque la accuracy sea cercana.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas).
- No se han publicado evaluaciones fuera de SST-2, por lo que la generalización a otras tareas GLUE o a datos de producción no está verificada.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de la librería NeuralOps y del modelo base `bert-base-uncased` (Apache 2.0).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-alibi-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
