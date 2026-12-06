# tahamajs/bert-comp-aatc-xkv-compressor-sst2

## Resumen

`bert-comp-aatc-xkv-compressor-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased`, publicado por el usuario tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero: es un BERT-Base original (109.483.778 parámetros, 12 capas, dimensión oculta 768) que ha sido comprimido físicamente mediante el operador `AATC_XKVCompressor` (Attention-Aware Cross-Layer KV Cache Compression) y posteriormente ajustado en GLUE SST-2. El resultado es un checkpoint de 102.129.227 parámetros, un 6,72 % menos que el modelo base, con un ratio de compresión físico de 1,072x.

El modelo resuelve una tarea muy acotada: clasificación binaria de sentimiento en inglés (positivo/negativo) sobre el split de validación de GLUE SST-2. Su interés no está en la capacidad bruta, sino en servir como demostración reproducible de una técnica de compresión de caché KV aplicada a un transformer encoder, con telemetría completa de los ranks evaluados (k=256, 128, 64 y 32) y artefactos empaquetados para reconstruir la topología comprimida.

La relevancia actual es limitada pero concreta: el autor publica el checkpoint como parte de un "compressor zoo" que documenta el coste en precisión de comprimir attention y caché KV en modelos BERT. El modelo pierde 7,23 puntos de accuracy frente al profesor sin comprimir (91,63 % → 84,40 %), un dato que el propio autor expone con transparencia y que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), con compresión AATC_XKV sobre atención y caché KV |
| Parámetros totales | 102.129.227 (comprimido); modelo base original: 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-Base admite 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de compresión; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer BERT estándar |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención. Sobre esa arquitectura se aplica el compresor `AATC_XKVCompressor`, registrado en NeuralOps bajo la clave `aatc_xkv_compressor` y la familia `kv_cache`. La técnica, según la model card, es una compresión de caché KV consciente de la atención y a través de capas (Attention-Aware Cross-Layer KV Cache Compression), que reduce el número de parámetros efectivos en un 6,72 % mediante factores de bajo rango y buffers de compresión integrados en el state dict.

El proceso de ajuste se realizó sobre GLUE SST-2. La model card describe una política de "LoRA healing": cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos porcentuales y el ratio de reducción supera 1,10x, NeuralOps aplica LoRA con r=8 durante 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En este checkpoint el healing figura como no aplicado (`LoRA Recovery Applied: False`), y los cuatro ranks evaluados (256, 128, 64, 32) producen exactamente el mismo recuento de parámetros y la misma accuracy, lo que sugiere que el compresor colapsa al mismo subespacio efectivo independientemente del rank solicitado en este rango. La evaluación se hizo físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras del split de validación de SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre texto de una sola frase o párrafo corto.
- Inferencia estándar de `BertForSequenceClassification` una vez reconstruida la topología comprimida con `compress_model` y cargado el state dict.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni planificación.
- Capacidad multilingüe: no, únicamente inglés (vocabulario `bert-base-uncased`).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo devuelve una etiqueta binaria de sentimiento sobre texto corto, adecuado para pipelines de moderación o análisis de opinión donde la latencia importa más que la precisión absoluta.
- Filtrado previo en sistemas de atención al cliente: usar el clasificador como primera etapa para enrutar tickets positivos y negativos antes de un modelo mayor, aprovechando su tamaño reducido y su coste de inferencia bajo.
- Análisis de sentimiento en redes sociales en inglés: con 102 millones de parámetros y pesos de ~195 MB, cabe en cualquier GPU consumer y permite procesar lotes grandes en CPU con `torch` estándar.
- Benchmarking de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar `AATC_XKVCompressor` frente a otras técnicas de NeuralOps sobre la misma tarea y el mismo split de validación.
- Docencia e investigación sobre compresión de transformers: el repositorio incluye `compression_summary.json` con telemetría de los cuatro ranks evaluados, útil para estudiar el impacto de la compresión en attention y caché KV.
- Prototipado rápido de clasificadores SST-2: al cargarse con `load_surgeried_model` en una línea, es útil para validar pipelines de evaluación antes de invertir en modelos mayores.
- Validación de pipelines de reconstrucción: el flujo de `compress_model` + `load_state_dict(strict=False)` documentado en la model card permite probar la integración de NeuralOps en un entorno controlado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| GLUE SST-2, validation, accuracy (checkpoint publicado, k=32) | 84,40 % |
| GLUE SST-2, validation, accuracy (profesor sin comprimir) | 91,63 % |
| Delta de paridad frente al profesor | -7,23 puntos porcentuales |
| Ratio de compresión físico | 1,072x |
| Reducción de parámetros | -6,72 % |
| Muestras evaluadas | 872 (split de validación SST-2) |
| Hardware de evaluación | NVIDIA GeForce RTX 3090 (24 GB) |

Evaluación multi-rank declarada por el autor:

| Rank (k) | Ratio físico | Parámetros comprimidos | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 1,07x | 102.129.227 (-6,7 %) | 84,40 % | 84,40 % | -7,23 % |
| 128 | 1,07x | 102.129.227 (-6,7 %) | 84,40 % | 84,40 % | -7,23 % |
| 64 | 1,07x | 102.129.227 (-6,7 %) | 84,40 % | 84,40 % | -7,23 % |
| 32 (publicado) | 1,07x | 102.129.227 (-6,7 %) | 84,40 % | 84,40 % | -7,23 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈ 195 MB de pesos más activaciones y overhead de PyTorch); en la práctica, menos de 2 GB en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El autor evaluó en una RTX 3090, pero el modelo es sobradamente pequeño para una GTX 1650, RTX 3050, RTX 4060 o incluso una T4.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer de los últimos ocho años, y también en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El flujo previsto es `transformers` + `neuralops`, reconstruyendo la topología con `compress_model` antes de cargar el state dict. La API `load_surgeried_model` de NeuralOps automatiza la carga.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-aatc-xkv-compressor-sst2` | 102.129.227 | No disponible (base BERT: 512) | 84,40 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 | 91,63 % (según el autor) | Apache 2.0 | Hugging Face, transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ≈ 66.955.010 | 512 | ≈ 91 % (referencia pública habitual) | Apache 2.0 | Hugging Face, transformers estándar |

La comparación con DistilBERT es orientativa: el modelo de este análisis no aporta ventaja en tamaño frente a DistilBERT (102 M frente a 67 M) y rinde peor en SST-2, por lo que su interés es demostrativo de la técnica de compresión, no competitivo como clasificador.

## Limitaciones y advertencias

- Pérdida de accuracy significativa: 84,40 % frente al 91,63 % del profesor, un delta de 7,23 puntos. Para producción real conviene usar el modelo sin comprimir o DistilBERT.
- El checkpoint requiere reconstruir la topología con `compress_model` de NeuralOps antes de cargar el state dict; no es un `AutoModel` estándar y fallará si se carga directamente con `from_pretrained` sin ese paso.
- La carga usa `strict=False`, lo que puede enmascarar discrepancias entre el state dict y la arquitectura reconstruida.
- Los cuatro ranks evaluados producen idénticos parámetros y accuracy, lo que sugiere que el compresor no discrimina en este rango; el "Pareto" declarado no muestra variación real.
- El healing LoRA figura como no aplicado, pese a que la política descrita lo activaría al superar el umbral de 2 puntos de degradación.
- Solo inglés; no apto para otros idiomas sin reentrenamiento.
- Tarea única: clasificación binaria de sentimiento. No sirve para generación, razonamiento ni otras tareas.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí puede producir clasificaciones erróneas en dominios alejados de SST-2.
- Sesgos heredados de `bert-base-uncased` y de SST-2, que procede de reseñas de películas y no representa el lenguaje general.
- Licencia MIT, permite uso comercial, pero el modelo base BERT tiene licencia Apache 2.0 y conviene revisar la compatibilidad en despliegues derivados.
- Repositorio con 83 descargas y 0 likes: sin validación comunitaria ni resultados replicados de forma independiente.
- La fecha de creación indicada (2026-11-10) es futura respecto a la información disponible; conviene verificar la procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-aatc-xkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/aatc_xkv_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
