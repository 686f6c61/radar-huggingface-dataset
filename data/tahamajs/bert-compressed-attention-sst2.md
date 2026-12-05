# tahamajs/bert-compressed-attention-sst2

## Resumen

`bert-compressed-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `bert-base-uncased` en el que el autor (Taha Majlesi, bajo el paraguas del proyecto NeuralOps) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo propietario denominado `compressed_attention`, con complejidad efectiva O(N) u O(N log N) en lugar de O(N²). El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE y se distribuye como pesos de atención en FP16 de aproximadamente 55 MB, que se aplican sobre los pesos congelados del BERT base original.

La relevancia del artefacto es fundamentalmente metodológica: demuestra que es posible recuperar casi todo el rendimiento de un BERT base (89,91 % de accuracy frente al 91,63 % del profesor) tras sustituir la atención cuadrática por una variante subcuadrática, usando un protocolo de destilación con caché offline de representaciones que evita mantener al profesor en VRAM. El entrenamiento completo se ejecutó en 49,9 segundos sobre una única RTX 3090, con un pico de 8.487 MB de VRAM.

Se trata, por tanto, de un modelo de nicho orientado a investigación sobre eficiencia atencional, no de un modelo de propósito general: solo realiza clasificación binaria de sentimiento en inglés y depende de código remoto (`trust_remote_code=True`) para reconstruir la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `compressed_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (base BERT) + cabeza de clasificación; los pesos distribuidos son solo atención + cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 de dimensión oculta, 110 M de parámetros) y reemplaza la atención multi-cabeza estándar por `compressed_attention`, un mecanismo de la librería NeuralOps que reduce la complejidad operativa de O(N²) a O(N) u O(N log N). Los pesos del encoder base permanecen congelados; solo se entrenan y serializan los parámetros de atención y la cabeza de clasificación, lo que explica el tamaño reducido del repositorio (0,4 GB incluyendo código y artefactos auxiliares, con solo ~55 MB de pesos efectivos).

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": primero una alineación de subespacio oculto (etapa 1) y después una destilación por KL sobre logits combinada con entropía cruzada de la tarea (etapa 2). El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante la destilación. Se realizaron 160 pasos de optimización en 49,9 segundos sobre una RTX 3090, con un throughput de 26.275 tokens/s y un pico de 8.487 MB de VRAM. El conjunto de evaluación es la partición de validación de SST-2 (872 ejemplos binarios).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos de una sola secuencia.
- Inferencia eficiente en memoria: al sustituir la atención cuadrática, el coste computacional crece de forma subcuadrática con la longitud de entrada, lo que resulta ventajoso en secuencias largas dentro del límite de contexto de BERT.
- Carga modular: los pesos de atención se pueden reconstruir sobre el BERT base mediante la API `load_pretrained_bert` de NeuralOps o vía `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.
- No es un modelo generativo: no produce texto, solo logits de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica críticas cortas en inglés con una accuracy cercana al BERT base (89,91 % en SST-2), lo que lo hace adecuado para pipelines de moderación o agregación de opiniones donde el coste por inferencia importa.
- Clasificación de comentarios en redes sociales a gran escala: al tener atención subcuadrática, el coste de procesar lotes con secuencias moderadamente largas es menor que con BERT estándar, lo que reduce el tiempo de proceso en batch.
- Investigación sobre eficiencia atencional: sirve como referencia reproducible para comparar mecanismos subcuadráticos frente a atención cuadrática en una tarea estándar de GLUE, con el protocolo de destilación documentado.
- Prototipado rápido en entornos con poca VRAM: los ~55 MB de pesos de atención más el BERT base congelado caben en GPUs de consumo, lo que permite experimentar con la arquitectura en una RTX 3060 o similar.
- Filtrado previo en sistemas de atención al cliente: como clasificador binario de sentimiento, puede etiquetar tickets entrantes en inglés y enrutar los negativos a revisión humana, siempre que se valide su calibración.
- Docencia y divulgación: el repositorio incluye ejemplos de carga con `transformers` y con la API de NeuralOps, lo que facilita demostrar destilación y atención subcuadrática en cursos o talleres.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 ejemplos):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 67,32 % | 89,91 % | +22,59 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2658 | Convergido |

Telemetría de entrenamiento (RTX 3090, clúster HPC de Sharif):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 49,9 s |
| Pasos de optimizacion | 160 |
| Throughput | 26.275 tokens/s |
| Pico de VRAM | 8.487 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el BERT base congelado en FP16 ocupa aproximadamente 220 MB, más los ~55 MB de pesos de atención y la cabeza; en la práctica, menos de 1 GB para lotes pequeños en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una RTX 3090 (24 GB), pero la inferencia cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación con código remoto, estos runners no lo soportan de forma nativa.
- Latencia y throughput: el autor reporta 26.275 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-compressed-attention-sst2` | 110 M (atención ~55 MB) | No disponible | 89,91 % | MIT | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | ~94-95 % (referencia habitual) | MIT | Hugging Face |

Nota: las cifras de los modelos alternativos son valores de referencia de la literatura y no se han verificado en esta ficha; solo los datos del modelo NeuralOps provienen de su model card. La ventaja diferencial del modelo descrito no es la accuracy, sino la complejidad subcuadrática de la atención y el tamaño reducido de los pesos distribuidos.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- La accuracy es 1,72 puntos inferior al profesor BERT base en SST-2, por lo que en producción de alta exigencia puede no ser suficiente.
- Depende de código remoto (`trust_remote_code=True`) y de la librería NeuralOps; esto implica riesgos de seguridad y de mantenimiento si el repositorio cambia o desaparece.
- La arquitectura `compressed_attention` no está estandarizada: la integración con herramientas de inferencia convencionales (vLLM, TGI, ONNX) no está garantizada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o mal calibradas en dominios distintos de SST-2.
- Sesgos: el modelo hereda los sesgos de `bert-base-uncased` y del corpus SST-2 (reseñas de películas), por lo que puede degradarse en otros géneros textuales.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia de los pesos base de BERT (Apache 2.0) al redistribuir.
- El repositorio tiene muy pocas descargas (131) y ningún "like", lo que sugiere escasa validación comunitaria; no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-compressed-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
