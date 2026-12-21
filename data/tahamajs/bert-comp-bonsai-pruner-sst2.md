# tahamajs/bert-comp-bonsai-pruner-sst2

## Resumen

`bert-comp-bonsai-pruner-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre la tarea GLUE SST-2. Lo publica el usuario tahamajs como parte del "Compressor Zoo" de la librería NeuralOps, un conjunto de modelos destinados a demostrar técnicas de compresión y recuperación de precisión mediante LoRA.

El modelo aplica el compresor `bonsai_pruner` (familia `bonsai_factory`, categoría de pruning) con rango Pareto seleccionado `k=32`. En la práctica, el checkpoint empaquetado conserva el 100 % de los parámetros del BERT base (ratio de compresión 1,00x, reducción del 0,0 %), por lo que su interés no es la eficiencia en inferencia sino servir como referencia reproducible del pipeline de compresión de NeuralOps.

Su relevancia es acotada: se trata de un artefacto de investigación y demostración con 61 descargas y 0 likes, licencia MIT y un tamaño de repositorio de 0,4 GB. Resulta útil para quienes quieran inspeccionar el formato de telemetría de compresión (`compression_summary.json`), reproducir la evaluación multi-rango `k=256, 128, 64, 32` o integrar el flujo de carga de NeuralOps en sus propios experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (google-bert/bert-base-uncased), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT admite hasta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-base estándar (encoder transformer bidireccional de 12 capas y 768 dimensiones ocultas) adaptado a clasificación de secuencias con dos etiquetas (negativo/positivo). Sobre ese modelo se aplica el compresor `bonsai_pruner` de NeuralOps, un motor de pruning con esparsidad progresiva implementado en `neuralops/compression/pruning/bonsai_pruner.py`. El checkpoint serializado corresponde al rango `k=32`, aunque en este rango el recuento de parámetros comprimidos coincide exactamente con el del modelo base (109.483.778, reducción del 0,00 %), de modo que la compresión física es nula.

El ajuste se realizó sobre GLUE SST-2 (configuración `sst2`, split de validación con 872 muestras). La model card documenta una evaluación Pareto en cuatro rangos (`k=256, 128, 64, 32`) ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB. El pipeline de NeuralOps aplica "LoRA healing" con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x; en este checkpoint el campo `LoRA Recovery Applied` figura como `False` y la precisión zero-shot coincide con la final (86,81 %). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos de tipo reseña.
- Generación de logits y etiquetas mediante `BertForSequenceClassification` con `num_labels=2`.
- Integración con el ecosistema Hugging Face (`AutoTokenizer`, carga de `pytorch_model.bin`).
- Carga en una línea mediante la API universal de NeuralOps (`neuralops.hub.load_surgeried_model`).
- Reconstrucción del grafo comprimido con `neuralops.core.compression_pipeline.compress_model` y el método `bonsai_pruner` en rango 32.
- Telemetría de compresión legible por máquina en `compression_summary.json` para los rangos 256, 128, 64 y 32.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos breves en inglés en positivo o negativo con una precisión del 86,81 % en SST-2, suficiente para tableros de opinión agregada donde no se requiere precisión de nivel humano.
- Moderación de comentarios en foros anglosajones: se puede desplegar como filtro de primera pasada para marcar mensajes con polaridad negativa extrema antes de la revisión humana.
- Monitorización de reputación de marca en redes sociales: procesar lotes de menciones en inglés y agregar la proporción de sentimiento positivo por ventana temporal.
- Enrutado de tickets de soporte: usar la etiqueta de sentimiento como señal auxiliar para priorizar colas de atención cuando el cliente expresa frustración.
- Línea base de experimentos de compresión: al ser un checkpoint del Compressor Zoo con telemetría multi-rango, sirve para comparar el efecto de `bonsai_pruner` en rangos 256, 128, 64 y 32 frente al profesor (91,63 % de precisión).
- Validación de pipelines de NeuralOps en CI: el script de carga con `compress_model` y `load_state_dict(strict=False)` permite verificar que la reconstrucción del grafo comprimido y la carga de pesos funcionan en cada versión de la librería.
- Docencia e investigación sobre pruning: reproduce de forma aislada el flujo de esparsidad progresiva y LoRA healing sobre un BERT-base pequeño, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-bonsai-pruner-sst2 (k=32) | GLUE SST-2 (validation) | Accuracy | 86,81 % |
| Profesor (BERT-base SST-2, referencia del autor) | GLUE SST-2 (validation) | Accuracy | 91,63 % |
| Diferencia frente al profesor | GLUE SST-2 (validation) | Parity delta | -4,82 puntos |

Evaluación multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras de validación):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing | Parity vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 86,81 % | 86,81 % | -4,82 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 86,81 % | 86,81 % | -4,82 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 86,81 % | 86,81 % | -4,82 % |
| 32 (checkpoint empaquetado) | 1,00x | 109.483.778 (-0,0 %) | 86,81 % | 86,81 % | -4,82 % |

Los resultados están declarados por el autor y figuran como no verificados (`verified: false`) en el model-index. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,9-1,1 GB en fp32 para los 109,5 M de parámetros del checkpoint serializado (370,9 MB de pesos), más overhead de activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers`; el flujo documentado requiere la librería `neuralops` para reconstruir el grafo comprimido antes de cargar `pytorch_model.bin` con `strict=False`. No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica un presupuesto de 45 segundos para el paso de LoRA healing durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-bonsai-pruner-sst2 | 109,5 M | No disponible | 86,81 % (autor) | MIT | Hugging Face, libreria neuralops |
| google-bert/bert-base-uncased (profesor SST-2 referenciado) | 109,5 M | 512 tokens (modelo base) | 91,63 % (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| BERT-base fine-tuned en SST-2 (referencias habituales de la comunidad) | 109,5 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación más directa es con el propio profesor que cita el autor: mismo recuento de parámetros y misma arquitectura, pero 4,82 puntos de precisión por encima en SST-2. Al no existir reducción física de parámetros en el checkpoint empaquetado, el modelo no ofrece ventaja de eficiencia frente al BERT-base original. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no aplica compresión física real: el ratio declarado es 1,00x y la reducción de parámetros es del 0,0 %, por lo que no aporta ahorro de memoria ni de cómputo frente a BERT-base.
- La precisión en SST-2 (86,81 %) queda 4,82 puntos por debajo del profesor (91,63 %), una degradación notable para una tarea de clasificación binaria.
- Solo admite inglés; no hay soporte declarado para otros idiomas.
- El modelo está especializado en clasificación de sentimiento de reseñas; no es un modelo generativo ni admite instrucciones, tool calling o razonamiento multi-paso.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos sarcásticos, dominios alejados de SST-2 o reseñas muy largas.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- La carga requiere reconstruir primero el grafo comprimido con `neuralops` y usar `load_state_dict(strict=False)`; cargarlo directamente con `BertForSequenceClassification.from_pretrained` puede no reproducir el comportamiento esperado.
- La licencia MIT permite uso comercial, pero la librería `neuralops` y el código asociado deben revisarse por separado en el repositorio de GitHub.
- El repositorio tiene 61 descargas y 0 likes, sin evidencia de validación independiente por parte de la comunidad.
- No se documentan sesgos específicos más allá de los inherentes al corpus de entrenamiento de BERT-base-uncased y a GLUE SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-bonsai-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/bonsai_pruner.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
