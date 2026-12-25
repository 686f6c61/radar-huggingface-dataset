# tahamajs/bert-fusion-attn-sst2

## Resumen
`tahamajs/bert-fusion-attn-sst2` es un checkpoint de clasificación de sentimiento binario obtenido a partir de `google-bert/bert-base-uncased` (110 millones de parámetros) en el que las 12 capas de atención softmax cuadrática se han sustituido por el mecanismo `fusion_attn` de la librería NeuralOps, de complejidad subcuadrática O(N) u O(N log N). Lo publica el autor individual Taha Majlesi (Mohammad Taha Majlesi / Hoosha AI) en noviembre de 2026, y está especializado en la tarea SST-2 del benchmark GLUE.

El modelo no se distribuye con los pesos completos de BERT, sino con un serializado modular `attention_only_fp16` de aproximadamente 55 MB (`attention_weights.safetensors`) más la cabeza de clasificación; el código remoto (`modeling_neuralops_bert.py`) reconstruye la base congelada desde `bert-base-uncased` y aplica encima los parámetros destilados. La destilación se realizó con el protocolo *NeuralOps Cached Representation Distillation*, sin asignación de VRAM al profesor, en una NVIDIA RTX 3090 de 24 GB.

Su interés radica en ser un ejemplo reproducible de sustitución de atención cuadrática por atención subcuadrática con destilación desde un profesor BERT, manteniendo supuestamente la precisión del profesor (91,63 % en SST-2). No obstante, el repositorio es de autoría individual, con 37 descargas y 0 likes, por lo que debe tratarse como material experimental y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `fusion_attn` subcuadrática en lugar de MHA softmax cuadrática; requiere `trust_remote_code=True` |
| Parámetros totales | 110 millones (base `bert-base-uncased`); los pesos publicados en el repo son solo atención + cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada nominalmente de BERT-Base, 512 tokens, pero no se documenta ni se valida en la model card) |
| Tipos de cuantización | Solo FP16 en los pesos de atención publicados; no se documentan GGUF, INT8 ni otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` parcial (`attention_weights.safetensors`, serialización `attention_only_fp16`) + código Python remoto |

## Arquitectura y entrenamiento
Se parte de `bert-base-uncased` y se reemplazan los bloques de atención multi-cabeza en las 12 capas por el mecanismo `fusion_attn`, que según el autor reduce la complejidad operativa de O(N²) a O(N) u O(N log N). El modelo se entrena para clasificación binaria de secuencias (SST-2) y se serializa únicamente la parte entrenada (atención y cabeza de tarea), dejando la base congelada como dependencia externa que se carga dinámicamente.

El entrenamiento emplea el protocolo *NeuralOps Cached Representation Distillation*, con alineación de representaciones en caché sin mantener el profesor en VRAM, articulado en dos etapas: alineamiento de subespacio oculto (Stage 1) y KL de logits más entropía cruzada de tarea (Stage 2). Según la model card: 230 pasos de optimización, 47,3 s de entrenamiento en una RTX 3090 de 24 GB, pico de VRAM de 13 512 MB y throughput efectivo de 39 823,5 tokens/s. El conjunto de datos es GLUE/SST-2; no se especifica el número exacto de tokens de entrenamiento ni el resto de la composición del dataset, ni se menciona RLHF o DPO.

## Capacidades
- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) vía `AutoModelForSequenceClassification` o la API `neuralops.hub`.
- Salida de logits utilizables para umbralización o calibración en tareas de análisis de opiniones.
- Integración con Transformers mediante código remoto (`trust_remote_code=True`) y con la librería `neuralops` (`load_pretrained_bert`, `load_surgeried_model`).
- Eficiencia teórica en secuencias largas por la complejidad subcuadrática de `fusion_attn` (no validada empíricamente en la model card).
- No tiene capacidad de generación de texto, razonamiento multi-paso, tool calling, uso de agentes, visión ni audio.
- Multilingüismo: solo inglés (por herencia de `bert-base-uncased`).

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con una precisión reportada del 91,63 % en SST-2; es el escenario natural dado que la tarea y la cabeza provienen de SST-2.
- Moderación ligera de comentarios: permite etiquetar tono negativo/positivo en hilos de soporte o foros con umbrales ajustables sobre los logits.
- Investigación sobre atención subcuadrática: sirve como referencia reproducible para comparar `fusion_attn` frente a atención cuadrática en un mismo backbone BERT y con el mismo profesor.
- Experimentos de destilación modular: al publicar solo los pesos de atención (~55 MB) y cargar la base congelada en tiempo de ejecución, resulta útil para probar reutilización de parámetros y reducción de espacio en disco.
- Evaluación en pipelines de NLP con recursos limitados: al ser un clasificador pequeño con serialización FP16 reducida, puede desplegarse en entornos con GPU de gama media para pruebas comparativas frente a BERT-Base estándar.
- Docencia y reproducción de benchmarks GLUE: el conjunto de métricas (`accuracy`, entropía cruzada de validación) y los comandos de carga en una línea facilitan su uso como gabinete de pruebas didáctico.

## Benchmarks y rendimiento

Datos reportados en la model card sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante destilado |
|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 91,63 % | 91,63 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,3052 |
| Delta de exactitud | — | — | +0,00 % |

Telemetría de entrenamiento: RTX 3090 de 24 GB, 47,3 s, 230 pasos, 39 823,5 tokens/s, pico de VRAM 13 512 MB. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks distintos de SST-2.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone BERT-Base de 110 millones de parámetros en FP32 cabría en torno a 0,5 GB, y en FP16 todavía menos, pero el dato no está publicado.
- GPU recomendadas: la model card solo documenta el hardware de entrenamiento (NVIDIA GeForce RTX 3090 de 24 GB, con pico de 13 512 MB). Para inferencia no se indican GPU concretas.
- GPU de consumo: no se especifica; por tamaño, un modelo de 110 millones de parámetros debería caber en cualquier GPU consumer moderna, pero el autor no lo confirma.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; tampoco existen pesos GGUF publicados en el repositorio.
- Latencia y throughput: solo se reporta throughput de entrenamiento (39 823,5 tokens/s en RTX 3090). No hay cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-fusion-attn-sst2` | 110 M (solo atención ~55 MB publicados) | no disponible | 91,63 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (base) | 110 M | 512 tokens | no es clasificador de sentimiento de forma nativa | Apache-2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia estándar de la tarea) | 110 M | 512 tokens | comparativa no disponible en la información proporcionada | Apache-2.0 (heredada del base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` (referencia habitual) | 66 M | 512 tokens | comparativa no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparación cuantitativa con los modelos de referencia de SST-2 no se ha proporcionado en la información disponible.

## Limitaciones y advertencias
- El resultado de 91,63 % de exactitud es idéntico al del profesor BERT-Base para SST-2, lo que sugiere que no se ha superado la línea base; la mejora atribuida es de complejidad algorítmica, no de precisión.
- La entropía cruzada del estudiante destilado (0,3052) empeora respecto al profesor (0,2428), por lo que la calibración de probabilidades es peor aunque la exactitud coincida.
- El repositorio no contiene los pesos completos: depende de que `bert-base-uncased` esté accesible y de que el código remoto (`modeling_neuralops_bert.py`) se cargue con `trust_remote_code=True`, lo que implica ejecutar código arbitrario del autor.
- Solo cubre inglés y una única tarea de clasificación binaria de sentimiento; no debe usarse como modelo general de comprensión de lenguaje.
- No se documentan mediciones empíricas de la complejidad subcuadrática, ni el comportamiento con secuencias largas por encima del límite nominal de BERT, ni resultados fuera de SST-2.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir salidas mal calibradas en dominios distintos de reseñas de películas por sobreajuste a SST-2.
- Los sesgos de la base `bert-base-uncased` y del corpus SST-2 (reseñas de películas en inglés) se trasladan sin mitigación documentada.
- Es un proyecto de autoría individual con 37 descargas y 0 likes; no hay evidencia de revisión por pares ni de soporte continuado.
- Licencia MIT en el repositorio del modelo, pero conviene verificar las condiciones de la base `bert-base-uncased` y del código NeuralOps antes de uso comercial en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-fusion-attn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Citación alternativa mencionada en la model card: https://huggingface.co/Hooshaai/bert-fusion-attn-sst2
