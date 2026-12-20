# tahamajs/bert-comp-drone-compressor-sst2

## Resumen

`bert-comp-drone-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` ajustado para clasificacion de sentimiento en GLUE SST-2 y publicado por el autor tahamajs dentro del proyecto NeuralOps. El modelo aplica el motor de compresion `drone_compressor` (familia `low_rank`), un metodo de SVD con ponderacion de identidad y rango seleccionado en `k=256`, que reduce el numero de parametros de 109.483.778 a 100.058.882 (un 8,61 % menos) manteniendo una precision de validacion de 90,94 % frente al 91,63 % del modelo docente original.

Su interes practico no es tanto el rendimiento absoluto como la demostracion reproducible de una tecnica de compresion de bajo rango con evaluacion tipo Pareto en cuatro rangos (k=256, 128, 64 y 32) y un mecanismo de "saneamiento" mediante LoRA (r=8, 50 pasos, lr=2e-4) que se activa cuando la caida de precision supera el 2 % con una reduccion mayor que 1,10x. El checkpoint publicado corresponde al rango k=256, en el que no fue necesario aplicar LoRA.

El modelo esta pensado para tareas de clasificacion binaria de sentimiento en ingles, con arquitectura BERT-base (12 capas, dimension oculta 768) y licencia MIT. Es relevante ahora porque permite evaluar el compromiso entre tamano de pesos y precision en un caso real y medible, y porque los artefactos de telemetria (`compression_summary.json`) permiten auditar el proceso de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768) |
| Parametros totales | 100.058.882 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens segun el modelo base) |
| Tipos de cuantizacion | no disponible (compresion por bajo rango, no cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension oculta 768, ajustado previamente en GLUE SST-2 con dos etiquetas (negativo/positivo). Sobre ese checkpoint se aplica `DRONECompressor`, descrito en la model card como un SVD consciente de los datos con ponderacion de identidad (una linea base de SVD independiente de los datos) que usa la misma adaptacion de rango, restricciones de parametros y mecanismo de error de respaldo que AASVD. El rango seleccionado para el checkpoint publicado es `k=256`, con una ratio de compresion fisica de 1,094x y una reduccion de parametros del 8,61 %.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Cuando la compresion zero-shot reduce la precision mas de 2,0 puntos porcentuales junto con una reduccion mayor que 1,10x, NeuralOps aplica un saneamiento LoRA dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En el rango k=256 no se aplico LoRA (`LoRA Recovery Applied: False`); en los rangos k=128, k=64 y k=32 si se aplico y se reportan las precisiones saneadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento binaria (negativo/positivo) en ingles, tarea objetivo del checkpoint.
- Generacion de representaciones contextuales de texto mediante el encoder BERT, reutilizables para tareas derivadas.
- Inferencia de clasificacion con dos etiquetas (`num_labels=2`) mediante `BertForSequenceClassification`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo discriminativo, no generativo).
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio. Su rasgo diferencial es ser un checkpoint comprimido con telemetria de compresion multi-rango.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas en ingles en positivo o negativo con una precision de validacion del 90,94 %, suficiente para monitorizacion de opinion a escala en lotes.
- Moderacion de comentarios en foros y redes: permite etiquetar rapidamente tono positivo o negativo en textos cortos en ingles, integrandose en pipelines de preprocesado antes de revision humana.
- Enrutado de tickets de soporte: clasificar el tono de un mensaje entrante para priorizar casos negativos o escalarlos, aprovechando la ventana de contexto heredada de BERT-base.
- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para comparar metodos de bajo rango (SVD con ponderacion de identidad frente a AASVD) bajo la misma configuracion de rango y restricciones.
- Evaluacion de trade-offs en produccion: los datos de Pareto en k=256, 128, 64 y 32 permiten decidir que rango usar segun el presupuesto de memoria y la precision minima aceptable (por ejemplo, k=128 con LoRA ofrece 86,47 % con un 17,2 % menos de parametros).
- Docencia y experimentacion en NeuralOps: el flujo de reconstruccion con `compress_model` y `load_state_dict(strict=False)` permite reproducir la topologia comprimida y estudiar el efecto del rango en la precision.
- Clasificacion de polaridad en encuestas y formularios: procesamiento por lotes de respuestas abiertas cortas en ingles para obtener una senal agregada de satisfaccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (k=256, checkpoint publicado) | 90,94 % |
| Teacher Baseline (bert-base-uncased ajustado en SST-2) | 91,63 % |
| Parity Delta vs Teacher | -0,69 % |

Evaluacion multi-rango reportada por el autor (RTX 3090, split de validacion de 872 muestras):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision saneada | Paridad vs docente (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,94 % | 90,94 % | -0,69 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 80,50 % | 86,47 % (LoRA) | -5,16 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 66,17 % | 80,28 % (LoRA) | -11,35 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 56,88 % | 79,13 % (LoRA) | -12,50 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 191,0 MB en disco; en inferencia en FP32 el modelo comprimido de ~100 M de parametros requiere del orden de 400 MB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) junto con `neuralops.core.compression_pipeline.compress_model` y `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-drone-compressor-sst2` (k=256) | 100.058.882 | no disponible (heredada de BERT-base) | 90,94 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (docente ajustado en SST-2) | 109.483.778 | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` |
| `tahamajs/bert-comp-drone-compressor-sst2` (k=128, no publicado como checkpoint) | 90.615.554 | no disponible | 86,47 % (con LoRA) | MIT | solo telemetria en `compression_summary.json` |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de clasificacion de sentimiento (RoBERTa, DistilBERT, DeBERTa) ni de sus cifras en SST-2, por lo que no se incluyen.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- Es un modelo discriminativo de clasificacion binaria; no genera texto ni soporta razonamiento multi-paso, tool calling ni agentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio; la precision reportada (90,94 %) es sobre el split de validacion de SST-2 y no garantiza el mismo rendimiento en otros dominios.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar de `bert-base-uncased` y de SST-2, es previsible que arrastre sesgos del corpus de entrenamiento original, aunque no se cuantifican.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el enlace de licencia apunta al repositorio GitHub de NeuralOps.
- Caveat importante para produccion: la carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar `load_state_dict(strict=False)`; no es un checkpoint estandar de `transformers` cargable directamente con `from_pretrained`. El uso de `strict=False` implica que pueden quedar claves sin cargar si la reconstruccion no coincide exactamente.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El checkpoint publicado corresponde a k=256; los rangos k=128, k=64 y k=32 solo se reportan como telemetria, no como pesos descargables.
- El modelo fue evaluado en una unica GPU (RTX 3090) y sobre un unico split de validacion (872 muestras); no hay datos de latencia, throughput ni robustez fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-drone-compressor-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion de `DRONECompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/drone_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
