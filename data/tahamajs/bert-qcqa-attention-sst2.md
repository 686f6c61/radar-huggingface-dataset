# tahamajs/bert-qcqa-attention-sst2

## Resumen

`tahamajs/bert-qcqa-attention-sst2` es un checkpoint de BERT-Base (110M parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `qcqa_attention` de la librería NeuralOps, con complejidad operativa subcuadrática (O(N) u O(N log N)) frente a la O(N²) de la multi-head attention estándar. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que publica variantes de atención eficiente preentrenadas y destiladas sobre arquitecturas conocidas.

El modelo está ajustado y evaluado exclusivamente para clasificación binaria de sentimiento en la tarea SST-2 del benchmark GLUE, alcanzando un 91,63 % de accuracy en el split de validación (872 muestras), idéntico al baseline del profesor `bert-base-uncased`. La relevancia radica en que demuestra que un mecanismo de atención subcuadrática puede igualar al profesor tras un proceso de destilación de representaciones en dos etapas, ejecutado en una única RTX 3090 en menos de 50 segundos.

El repositorio no contiene los pesos completos de BERT, sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), que se aplican sobre los pesos congelados de `bert-base-uncased` mediante código remoto (`trust_remote_code=True`). Está pensado como pieza de investigación y benchmark, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `qcqa_attention` subcuadrática en las 12 capas |
| Parametros totales | 110M (base BERT-Base); se distribuyen ~55 MB de pesos de atención y cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | Pesos publicados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), solo atención y cabeza; requiere código remoto para reconstruir el modelo |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax estándar por `qcqa_attention`, un mecanismo con escalado subcuadrático (O(N) u O(N log N)) según la model card. El resto de la arquitectura BERT (embeddings, feed-forward, normalización) se mantiene congelado y se inicializa desde el checkpoint original de Hugging Face en tiempo de carga, de modo que el repositorio solo serializa los parámetros de atención entrenados y la cabeza de clasificación.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, una destilación en dos etapas: primero una alineación de representaciones ocultas en subespacio (Stage 1) y después una combinación de KL sobre logits y entropía cruzada de la tarea (Stage 2). El protocolo cachea offline las representaciones del profesor, de forma que no ocupa VRAM durante el entrenamiento del estudiante. Se ejecutó en una NVIDIA RTX 3090 de 24 GB, con 255 pasos de optimización, 49,6 segundos de duración total, un throughput efectivo de 42.120,5 tokens/s y un pico de VRAM de 8.083 MB. No se especifica el volumen de tokens de entrenamiento ni la composición del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, entrenada específicamente en SST-2.
- Inferencia con atención subcuadrática, lo que en teoría reduce el coste computacional en secuencias largas frente a BERT estándar.
- Carga modular: los pesos de atención se pueden reconstruir sobre BERT-Base mediante la API `load_pretrained_bert` de NeuralOps o vía `AutoModelForSequenceClassification` con código remoto.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling: es un modelo de clasificación, no un modelo generativo.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés, heredada de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica directamente polaridad positiva/negativa con un 91,63 % de accuracy en SST-2, adecuado para pipelines de moderación o analítica de opinión.
- Investigación en atención eficiente: sirve como checkpoint de referencia para comparar `qcqa_attention` frente a atención softmax en tareas de clasificación, ya que el repositorio incluye métricas de destilación reproducibles.
- Destilación de modelos: el protocolo de destilación en dos etapas y la serialización solo de atención pueden reutilizarse como plantilla para adaptar otros transformers a mecanismos subcuadráticos.
- Clasificación de tickets de soporte en inglés: la cabeza de clasificación binaria se puede reutilizar o reajustar para etiquetar urgencia o satisfacción en conversaciones cortas.
- Benchmark de infraestructura: con ~55 MB de pesos y 8 GB de VRAM en entrenamiento, es útil para validar pipelines de despliegue ligero en GPUs de consumo.
- Filtrado de contenido en tiempo casi real: al ser un modelo de 110M con atención subcuadrática, puede desplegarse en CPU o GPU modesta para preclasificar grandes volúmenes de texto antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`qcqa_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 52,98 % | 91,63 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2688 |
| Delta de accuracy | — | — | +38,65 % |

Telemetría de entrenamiento: RTX 3090 24 GB, 255 pasos, 49,6 s, 42.120,5 tokens/s, pico de VRAM 8.083 MB. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos (110M parámetros), más activaciones; cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: RTX 3090 (usada en el entrenamiento), RTX 4090, A100 o H100 para lotes grandes; cualquier GPU con soporte CUDA es suficiente para inferencia individual.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_surgeried_model` o `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere código remoto para reconstruir la arquitectura.
- Latencia y throughput: no se publican cifras de inferencia; el dato de 42.120,5 tokens/s corresponde al entrenamiento, no a producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-qcqa-attention-sst2` | 110M | No disponible | 91,63 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face, estándar |

La comparativa con DistilBERT se basa en cifras de referencia ampliamente citadas, no en una evaluación directa incluida en la información disponible. El modelo de NeuralOps iguala al profesor en accuracy pero no ofrece mejoras medibles en esta tarea; su interés es arquitectónico (atención subcuadrática), no de rendimiento absoluto.

## Limitaciones y advertencias

- Entrenado exclusivamente en SST-2 (inglés, clasificación binaria de sentimiento); no generaliza a otras tareas sin reajuste.
- El estudiante pre-destilación cae al 52,98 % de accuracy, lo que indica que el mecanismo `qcqa_attention` por sí solo no aprende bien sin la destilación; la calidad depende críticamente del protocolo de entrenamiento.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad en entornos de producción.
- Dependencia de los pesos congelados de `bert-base-uncased`: si el checkpoint base cambia o no está disponible, el modelo no se puede reconstruir.
- Sesgos heredados de BERT-Base y de los datos de GLUE/SST-2, no evaluados ni mitigados en la model card.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Licencia MIT permite uso comercial, pero la model card no documenta evaluación fuera de SST-2 ni garantías de robustez.
- El repositorio tiene 110 descargas y 0 likes, con fecha de creación en 2026; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-qcqa-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
