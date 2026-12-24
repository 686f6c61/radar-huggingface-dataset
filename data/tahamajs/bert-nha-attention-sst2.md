# tahamajs/bert-nha-attention-sst2

## Resumen

`tahamajs/bert-nha-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `nha_attention` de la librería NeuralOps, de complejidad subcuadrática ($O(N)$ u $O(N \log N)$). Lo publica Taha Majlesi (Hoosha AI) y está pensado como pieza de un "attention zoo" para comparar mecanismos de atención eficientes sobre tareas estándar de GLUE.

El modelo se ha ajustado y destilado sobre la tarea SST-2 de GLUE siguiendo el protocolo de destilación por representaciones cacheadas de NeuralOps, con `bert-base-uncased` como profesor. En la partición de validación de SST-2 (872 muestras) el checkpoint destilado alcanza un 92,66 % de accuracy, frente al 91,63 % del profesor y el 91,86 % del estudiante antes de destilación.

Su interés práctico es doble: por un lado, demuestra que sustituir la atención cuadrática por una alternativa subcuadrática mantiene la precisión en una tarea de clasificación; por otro, distribuye únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), lo que reduce drásticamente la huella de descarga frente a un BERT completo (~450 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención `nha_attention` subcuadrática en lugar de softmax MHA |
| Parametros totales | 110 M (arquitectura base `bert-base-uncased`); el repositorio almacena solo atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`); carga mediante `transformers` con `trust_remote_code=True` o la API `neuralops.hub` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza softmax de las 12 capas por `nha_attention`, un mecanismo con coste operativo efectivo de $O(N)$ u $O(N \log N)$ en lugar de $O(N^2)$. No se detalla en la información disponible la formulación interna del mecanismo ni si emplea aproximaciones, kernels o estructuras lineales concretas. El repositorio no reempaqueta los pesos completos de BERT: guarda en FP16 únicamente los parámetros de atención entrenados y la cabeza de clasificación (~55 MB), y un shim de código remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados desde `bert-base-uncased` y aplica encima los parámetros destilados.

El entrenamiento siguió el protocolo de destilación con representaciones cacheadas de NeuralOps, con `bert-base-uncased` como profesor y sin asignar VRAM al profesor (alineamiento offline). El proceso fue ejecutado en una NVIDIA GeForce RTX 3090 (24 GB) y consta de dos etapas: alineamiento de subespacio en capas ocultas y, después, KL sobre logits más entropía cruzada de la tarea. La model card reporta 168 pasos de optimización, 48,4 segundos de duración, 28 423,8 tokens/s de rendimiento efectivo y 23 021 MB de VRAM pico.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre entradas de texto.
- Salida mediante `AutoModelForSequenceClassification` (`logits`) integrable en pipelines de `transformers`.
- Carga modular con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye el modelo completo a partir de los pesos de atención.
- Evaluada específicamente en la tarea SST-2 de GLUE; no hay evidencia en la información disponible de otras tareas de clasificación, NER, QA o generación.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Análisis de opiniones en reseñas de productos: clasificación binaria de sentimiento con una cabeza ya ajustada a SST-2, útil como baseline de comparación entre mecanismos de atención.
- Investigación en atención eficiente: el checkpoint sirve para medir la pérdida de precisión frente a `bert-base-uncased` estándar al cambiar la atención a un mecanismo subcuadrático.
- Pipelines de moderación de contenido en inglés: clasificación de polaridad de comentarios como señal auxiliar, desplegada con `transformers` y `trust_remote_code=True`.
- Enrutado de tickets de soporte: separar mensajes positivos de negativos antes de asignarlos a colas de atención o retención.
- Experimentación con destilación de baja VRAM: el protocolo de representaciones cacheadas permite reproducir el ajuste en una GPU consumer de 24 GB.
- Prototipado docente o de laboratorio: la descarga de ~55 MB más los pesos base permite montar el modelo en entornos con poco ancho de banda o almacenamiento.
- Benchmark de serialización modular: comprobar la carga con `neuralops.hub` y evaluar el coste de recomponer el modelo completo en tiempo de ejecución.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `nha_attention` pre-destilacion | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 91,86 % | 92,66 % |
| Delta de accuracy | — | — | +0,80 pp (+1,03 pp frente al profesor) |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2643 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint descargado ocupa ~55 MB en FP16; en ejecución hay que añadir los pesos base de `bert-base-uncased` (110 M de parámetros), por lo que el consumo real depende del backend y de si se cuantiza a 8 o 4 bits.
- En FP16, un BERT-base completo ocupa del orden de 220 MB de pesos, más activaciones; cabe holgadamente en cualquier GPU consumer de 6 GB o más.
- GPU recomendadas: innecesarias para servir; basta CPU para inferencia por lotes pequeños. Para entrenamiento o reproducción de la destilación, la model card usa una RTX 3090 de 24 GB con 23 021 MB de pico.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops.hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta throughput de entrenamiento (28 423,8 tokens/s en RTX 3090); no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nha-attention-sst2` | 110 M (arquitectura) / ~55 MB en repo | No disponible | 92,66 % (validacion, 872 muestras) | MIT | Hugging Face, requiere `trust_remote_code` y NeuralOps |
| `bert-base-uncased` fine-tuned en SST-2 | 110 M | 512 tokens | 91,63 % (profesor en la misma evaluacion) | Apache 2.0 (base) | Hugging Face, `transformers` estándar |
| BERT-lineal o mecanismos de atención eficiente en SST-2 | Variable | Variable | No disponible | Variable | Variable |

No hay en la información disponible resultados de otros modelos de atención eficiente con los que comparar de forma directa.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en SST-2 (inglés); no hay evidencia de generalización a otras tareas de GLUE ni a otros idiomas.
- La precisión de 92,66 % se reporta sobre la partición de validación (872 muestras); no se publica evaluación en el conjunto de test de SST-2.
- No hay datos sobre sesgos demográficos o sociales del ajuste fino; conviene auditar antes de uso en producción sensible.
- Riesgo de alucinación no aplicable a una tarea de clasificación, pero sí riesgo de clasificación errónea en dominios alejados de reseñas de películas.
- La carga requiere `trust_remote_code=True` o la librería `neuralops`, con código remoto de terceros; habría que auditar `modeling_neuralops_bert.py` antes de desplegarlo.
- El repositorio no contiene los pesos base: la inferencia depende de descargar `bert-base-uncased` por separado, por lo que la huella real de almacenamiento no es de 55 MB.
- La longitud de contexto máxima y el comportamiento de `nha_attention` en secuencias largas no se documentan, pese a que el objetivo declarado del mecanismo es la eficiencia subcuadrática.
- El número de descargas es muy bajo (40) y no hay validación externa del benchmark; tratar los resultados como no replicados.
- Restricciones de licencia: MIT sobre este repositorio; el modelo base `bert-base-uncased` mantiene su propia licencia (Apache 2.0) y hay que cumplirla por separado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-nha-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Cita alternativa en la model card: https://huggingface.co/Hooshaai/bert-nha-attention-sst2
