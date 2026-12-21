# tahamajs/bert-griffin-ssd-sst2

## Resumen

`tahamajs/bert-griffin-ssd-sst2` es un checkpoint de clasificación de secuencias en inglés derivado de `bert-base-uncased` (110 millones de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `griffin_ssd` de la librería NeuralOps. El modelo está ajustado y destilado para la tarea SST-2 del benchmark GLUE (análisis de sentimiento binario) y se publica como pesos modulares de solo atención en FP16 (~55 MB), que se cargan sobre los pesos congelados de BERT-Base mediante código remoto.

La propuesta es relevante porque demuestra que una atención subcuadrática de complejidad efectiva O(N) u O(N log N) puede igualar prácticamente al profesor cuadrático en una tarea estándar: 91,40 % de precisión frente al 91,63 % del `bert-base-uncased` original, con una ganancia de +2,41 puntos sobre el estudiante antes de la destilación. Todo el proceso se ejecutó en una única RTX 3090 de 24 GB en 49,6 segundos y 170 pasos de optimización, lo que lo convierte en una referencia útil para experimentar con atención eficiente sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención subcuadrática `griffin_ssd` en las 12 capas |
| Parametros totales | ~110 M (BERT-Base); los pesos publicados en el repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atención publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), carga con `trust_remote_code=True` y código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza cuadrática por `griffin_ssd`, un mecanismo de la familia Griffin/SSD (state space duality) que reduce la complejidad operativa de O(N²) a O(N) u O(N log N). La serialización es modular: el repositorio no reempaqueta los ~450 MB de BERT-Base congelado, sino únicamente los parámetros de atención destilados y la cabeza de clasificación, que se aplican en tiempo de carga sobre los pesos base inicializados desde `bert-base-uncased`.

El entrenamiento siguió el protocolo NeuralOps Cached Representation Distillation, con alineación offline de representaciones del profesor (sin asignar VRAM al profesor durante el ajuste). Se ejecutó en dos fases: alineación de subespacio oculto y, después, KL sobre logits más entropía cruzada de la tarea. En total, 170 pasos de optimización en una NVIDIA GeForce RTX 3090 de 24 GB, con 49,6 segundos de duración, 28.051,6 tokens/s de rendimiento efectivo y un pico de VRAM de 10.859 MB.

## Capacidades

- Clasificación de secuencias binaria (análisis de sentimiento positivo/negativo) sobre textos en inglés.
- Comprensión de lenguaje natural a nivel de frase, heredada de BERT-Base.
- Atención subcuadrática que reduce el coste computacional en secuencias largas frente a la atención softmax estándar.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión ni audio.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas en inglés en positivas o negativas con una precisión cercana a la de BERT-Base (91,40 % en SST-2), suficiente para monitorización de opiniones a escala.
- Moderación de comentarios y detección de toxicidad binaria: puede adaptarse con un ajuste ligero de la cabeza de clasificación para filtrar comentarios negativos o abusivos en plataformas en inglés.
- Clasificación de tickets de soporte: como punto de partida para etiquetar quejas frente a consultas neutras en un pipeline de atención al cliente, aprovechando la ventana de contexto de BERT-Base.
- Investigación en atención eficiente: sirve como referencia reproducible para comparar `griffin_ssd` frente a atención softmax en tareas GLUE, con pesos de solo 55 MB que facilitan la iteración.
- Prototipado en hardware de consumo: al caber en una RTX 3090 con un pico de 10,8 GB durante el entrenamiento, permite experimentar con destilación y atención subcuadrática sin clúster.
- Evaluación de pipelines de destilación: el protocolo de representaciones cacheadas y los resultados pre/post-KD (88,99 % → 91,40 %) lo convierten en un caso de estudio para validar técnicas de knowledge distillation.
- Clasificación por lotes en entornos con poca memoria: al cargar solo los pesos de atención en FP16, el footprint de descarga es reducido y adecuado para servicios con límites estrictos de almacenamiento.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`griffin_ssd`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 88,99 % | 91,40 % | +2,41 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2570 | Convergido |

Telemetría de entrenamiento: 170 pasos, 49,6 s, 28.051,6 tokens/s, pico de 10.859 MB de VRAM en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero al cargarse sobre BERT-Base congelado el consumo real ronda los 400-500 MB en FP16 (estimación a partir de los 110 M de parámetros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento documentado usó una RTX 3090 de 24 GB con un pico de 10,8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` / `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (28.051,6 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-griffin-ssd-sst2` | ~110 M (BERT-Base) | No disponible (heredado, 512) | 91,40 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `roberta-base` (fine-tuned SST-2) | 125 M | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face |

La comparación directa con el profesor muestra una pérdida de solo 0,23 puntos de precisión a cambio de una atención de complejidad subcuadrática y un checkpoint de 55 MB. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se ha evaluado en otros idiomas.
- Especializado en clasificación binaria de sentimiento (SST-2); no es un modelo generativo ni sirve para tareas fuera de la clasificación de secuencias.
- La carga requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de usarlo en producción.
- Depende de la librería NeuralOps y de los pesos congelados de `bert-base-uncased`; no es un checkpoint autocontenido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede haber errores de clasificación en dominios alejados de SST-2 (reseñas de películas).
- Los sesgos heredados de `bert-base-uncased` (corpus web en inglés) se trasladan al clasificador.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de la librería NeuralOps y del modelo base.
- El modelo tiene muy poca tracción (42 descargas, 0 likes) y fue creado en 2026; no hay validación independiente de los resultados reportados.
- No se documenta la longitud de contexto efectiva tras el cambio de atención; `griffin_ssd` podría permitir secuencias más largas que los 512 tokens de BERT-Base, pero no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-griffin-ssd-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
