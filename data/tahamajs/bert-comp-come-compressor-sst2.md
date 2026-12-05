# tahamajs/bert-comp-come-compressor-sst2

## Resumen

`bert-comp-come-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido físicamente mediante el motor `CoMeCompressor` de la librería NeuralOps y especializado en clasificación de sentimiento sobre GLUE SST-2. Lo publica el usuario tahamajs bajo licencia MIT. No es un modelo de propósito general, sino un artefacto de investigación sobre compresión de modelos: demuestra que se puede reducir un 10,9 % del número de parámetros (de 109,48 M a 97,55 M) y recuperar casi toda la precisión perdida mediante un ajuste LoRA de bajo rango.

La técnica combina *layer shedding* (eliminación de capas del transformer) con adaptadores de interpolación de bajo rango entrenables que conectan capas retenidas no consecutivas, más un "healing" LoRA de r=8 aplicado cuando la compresión en frío degrada la precisión más de 2 puntos. El checkpoint serializado corresponde al rango k=32, que alcanza 90,14 % de accuracy en validación SST-2 frente al 91,63 % del profesor original.

Es relevante ahora porque ejemplifica una línea de trabajo práctica para desplegar clasificadores BERT más ligeros en producción sin reentrenar desde cero, con telemetría reproducible y una API de reconstrucción explícita. Su ámbito es limitado: clasificación binaria de sentimiento en inglés sobre textos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta 768), comprimido con CoMeCompressor (layer shedding + adaptadores low-rank) y ajuste LoRA r=8 |
| Parametros totales | 97.545.988 (comprimido, k=32); profesor original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERT-Base, típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32 por defecto de PyTorch) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer BERT |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base uncased, un transformer encoder de 12 capas y 768 dimensiones ocultas. Sobre él se aplica `CoMeCompressor`, que reduce el número de capas (layer shedding) e inserta *bridges*: adaptadores de interpolación de bajo rango entrenables entre capas retenidas no consecutivas, de modo que la información fluye entre ellas mediante una proyección SVD-style de rango k. El checkpoint publicado corresponde a k=32, con una ratio de compresión física de 1,122x y una reducción del 10,90 % de parámetros.

El ajuste se realizó sobre GLUE SST-2 (dataset `nyu-mll/glue`, config `sst2`). Cuando la compresión en frío (zero-shot) degradaba la accuracy más de 2 puntos con una reducción superior a 1,10x, NeuralOps aplicaba un *healing* LoRA con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En el rango k=32, el modelo en frío alcanzaba 84,63 % y tras el healing subía a 90,14 %. La evaluación se hizo físicamente en una RTX 3090 (24 GB) sobre las 872 muestras del split de validación. No se detalla el volumen de tokens de entrenamiento ni la composición completa del dataset más allá de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en inglés sobre textos cortos, típicos de reseñas.
- Inferencia de una sola pasada con `BertForSequenceClassification` y dos etiquetas de salida.
- Reconstrucción programática del grafo comprimido mediante `compress_model` de NeuralOps antes de cargar el state dict.
- Compatibilidad con el ecosistema Hugging Face a través de `transformers` (tokenizer y configuración estándar de BERT).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés; el vocabulario es el de `bert-base-uncased`.

## Casos de uso

- Moderación de reseñas de producto: clasificar en tiempo real comentarios de e-commerce como positivos o negativos, aprovechando que el modelo ocupa menos memoria que BERT-Base y puede desplegarse en CPU con holgura.
- Análisis de sentimiento en pipelines de monitorización de marca: procesar lotes de menciones en redes sociales en inglés con un clasificador de 97,5 M de parámetros, adecuado para throughput alto en hardware modesto.
- Filtrado previo en sistemas de encuestas: etiquetar respuestas abiertas cortas antes de un análisis más profundo, usando el modelo como primera etapa barata.
- Investigación sobre compresión de modelos: servir como referencia reproducible para comparar técnicas de layer shedding y healing LoRA frente al profesor BERT-Base en SST-2.
- Docencia y experimentación: ejemplo mínimo de cómo reconstruir un modelo comprimido con NeuralOps y cargar pesos serializados, útil en cursos de eficiencia de modelos.
- Despliegue en entornos con restricciones de memoria: al reducir un 10,9 % los parámetros, encaja en instancias pequeñas o contenedores con límites estrictos donde BERT-Base completo resulta ajustado.
- Baseline en evaluación de clasificadores ligeros: punto de comparación para destilaciones o cuantizaciones posteriores sobre la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en NVIDIA GeForce RTX 3090:

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,04x | 104.928.003 (-4,2 %) | 91,40 % | 91,40 % | -0,23 % |
| 128 | 1,12x | 97.619.716 (-10,8 %) | 84,52 % | 89,56 % (LoRA) | -2,07 % |
| 64 | 1,12x | 97.570.564 (-10,9 %) | 84,52 % | 89,33 % (LoRA) | -2,30 % |
| 32 (publicado) | 1,12x | 97.545.988 (-10,9 %) | 84,63 % | 90,14 % (LoRA) | -1,49 % |

El model-index declara 90,14 % de accuracy en GLUE SST-2 validación para el checkpoint publicado, con `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4 GB en float32 (97,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizer; cómodo en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequeños. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente; el autor evaluó en RTX 3090 por comodidad, no por necesidad.
- Cabe en GPU consumer: sí, en todas las tarjetas modernas con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` con PyTorch es la vía documentada; requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo menciona un presupuesto de 45 segundos para el healing LoRA, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-come-compressor-sst2` (k=32) | 97,5 M | No disponible | 90,14 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | 109,5 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y con el checkpoint de TextAttack se ofrece como referencia de categoría; no se han contrastado sus métricas en la información disponible y no deben interpretarse como equivalentes verificadas.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no genera texto ni responde preguntas.
- El resultado de 90,14 % está declarado por el autor con `verified: false`; conviene reproducirlo antes de usarlo como referencia.
- La compresión en frío degrada 7 puntos la accuracy (84,63 % frente a 91,63 %); el rendimiento depende críticamente del healing LoRA incluido en el checkpoint.
- Requiere la librería NeuralOps y una reconstrucción explícita del grafo comprimido antes de cargar los pesos; no es un `from_pretrained` directo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio muy distinto a SST-2.
- Sesgos heredados de BERT-Base y del corpus SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- Licencia MIT permite uso comercial, pero el modelo base BERT-Base es Apache 2.0; conviene revisar ambas compatibilidades en producción.
- El repositorio tiene muy poca tracción (111 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de mantenimiento continuo.
- No se documentan tipos de cuantización ni formato GGUF, lo que limita su uso en stacks de inferencia ligera tipo llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-come-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CoMeCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/come_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
