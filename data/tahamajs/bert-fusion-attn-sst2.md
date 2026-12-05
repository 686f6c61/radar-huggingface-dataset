# tahamajs/bert-fusion-attn-sst2

## Resumen

`tahamajs/bert-fusion-attn-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased`, publicado por Taha Majlesi (usuario `tahamajs`) dentro del proyecto NeuralOps Attention Zoo. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer BERT-Base por el mecanismo `fusion_attn`, que el autor describe como de complejidad subcuadrática (O(N) u O(N log N) efectiva frente a O(N²) de la MHA estándar). El resultado se ha destilado sobre la tarea SST-2 del benchmark GLUE.

La relevancia del modelo es fundamentalmente metodológica: demuestra que es posible reemplazar la atención de un transformer preentrenado por un mecanismo alternativo y recuperar el rendimiento del profesor mediante destilación de representaciones en caché (protocolo "Cached Representation Distillation" de NeuralOps), con un coste de entrenamiento muy bajo (230 pasos, 47,3 segundos en una RTX 3090). El repositorio distribuye únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), no el modelo completo.

Se trata de un modelo de nicho, orientado a investigación sobre mecanismos de atención eficientes y a la reproducibilidad de experimentos de destilación, no a producción generalista. Solo soporta inglés y solo realiza clasificación binaria de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `fusion_attn` subcuadrática en las 12 capas |
| Parametros totales | ~110 M (base BERT-Base); el repo solo almacena pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), serialización `attention_only_fp16`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M parámetros, encoder bidireccional) y reemplaza la atención multi-cabeza softmax cuadrática por `fusion_attn`, un mecanismo del paquete NeuralOps que el autor caracteriza como de escala subcuadrática. Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parámetros de atención especializados y la cabeza de clasificación de la tarea.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation", que evita asignar VRAM al profesor mediante caché offline de representaciones. Se ejecutó en una NVIDIA RTX 3090 (24 GB) en dos etapas: alineamiento de subespacio oculto y luego KL sobre logits más entropía cruzada de la tarea, con un total de 230 pasos, 47,3 s de duración y un throughput efectivo de 39 823,5 tokens/s, con un pico de VRAM de 13 512 MB. El dataset de evaluación y ajuste es la partición de validación de SST-2 (872 muestras binarias) del benchmark GLUE.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos cortos, estilo SST-2.
- Inferencia con la API estándar de Hugging Face `AutoModelForSequenceClassification` (con `trust_remote_code=True`).
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye el modelo aplicando los pesos de atención sobre BERT-Base congelado.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en pipelines de etiquetado masivo por lotes.
- Moderación de contenido ligera: clasificación rápida de tono positivo/negativo en textos cortos como paso previo a modelos más costosos.
- Investigación en mecanismos de atención eficientes: sirve como punto de partida reproducible para comparar `fusion_attn` frente a atención softmax en tareas GLUE.
- Reproducción de experimentos de destilación: el protocolo de destilación con caché offline permite replicar el entrenamiento en una única GPU de consumo (RTX 3090).
- Evaluación de la serialización modular de NeuralOps: útil para validar flujos de carga de pesos "attention-only" sobre modelos base congelados.
- Filtrado de datos para curación de datasets: clasificación de sentimiento a gran escala en corpus ingleses antes de un entrenamiento posterior.
- Docencia y prototipado: ejemplo compacto (~55 MB) de sustitución de atención en un transformer preentrenado con métricas de referencia claras.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`fusion_attn`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 91,63 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3052 | convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M parámetros); con el base BERT en FP32, en torno a 440 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una RTX 3090 (24 GB) con un pico de 13 512 MB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el único dato es el throughput de entrenamiento (39 823,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-fusion-attn-sst2` | ~110 M (solo atención + cabeza, ~55 MB) | no disponible | 91,63 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, estándar |

La comparación con alternativas se limita a datos de la model card; no se dispone de resultados verificados de los modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación binaria de sentimiento en inglés; no es un modelo de propósito general.
- La exactitud reportada (91,63 %) coincide exactamente con la del profesor, lo que sugiere una evaluación sobre el mismo split usado en destilación; conviene validar en un conjunto independiente antes de asumir generalización.
- La entropía cruzada del estudiante (0,3052) es superior a la del profesor (0,2428), lo que indica peor calibración de las probabilidades pese a la exactitud equivalente.
- Requiere `trust_remote_code=True` y código personalizado (`modeling_neuralops_bert.py`), lo que implica ejecutar código del autor; auditar antes de usar en producción.
- Dependencia de la librería NeuralOps y de la reconstrucción dinámica de pesos base desde `bert-base-uncased`; cualquier cambio en el hub base puede romper la carga.
- Sesgos heredados de BERT-Base y del corpus SST-2 (reseñas de películas), no medidos ni documentados por el autor.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas en dominios alejados de SST-2.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse.
- Proyecto con 120 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-fusion-attn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
