# tahamajs/bert-comp-roast-hashed-linear-sst2

## Resumen

`tahamajs/bert-comp-roast-hashed-linear-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido con el motor `roast_hashed_linear` (`ROASTCompressor`) de la libreria NeuralOps. La compresion sustituye capas lineales y Conv1D elegibles por `ROASTLinear`, un esquema de comparticion de pesos con hashing consciente del hardware, y reduce el modelo a 24.622.850 parametros (ratio fisico de 4,446x, -77,51 % de parametros).

El checkpoint publicado corresponde al rango `k=64` de una evaluacion Pareto multi-rango (k=256, 128, 64, 32) y aplica un "LoRA healing" de r=8 (50 pasos, lr=2e-4, presupuesto de 45 s) para recuperar parte de la precision perdida por la compresion. El resultado es muy pobre: 50,92 % de accuracy en la validacion de SST-2 frente al 91,63 % del profesor original, es decir, un comportamiento cercano al azar en una tarea binaria.

Su relevancia es metodologica y de investigacion: sirve como artefacto reproducible para estudiar tecnicas de compresion extrema con hashing y estrategias de recuperacion de bajo rango, no como modelo listo para produccion. La model card lo etiqueta explicitamente como `experimental`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768; capas lineales/Conv1D sustituidas por `ROASTLinear` (weight sharing con hashing) |
| Parametros totales | 24.622.850 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT: 512 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en `pytorch_model.bin`; la model card menciona buffers de cuantizacion sin detallar) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y tokenizer de `bert-base-uncased` |
| Libreria | neuralops |
| Pipeline | text-classification |
| Tamano del repo | 0.0 GB (pesos: 47,2 MB segun la model card) |
| Rango de compresion (`k`) | 64 (checkpoint publicado); evaluados 256, 128, 64, 32 |
| Ratio de compresion | 4,446x (-77,51 % de parametros) |
| LoRA healing | Si (r=8, 50 pasos, lr=2e-4) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones de oculto, afinado previamente en GLUE SST-2 (clasificacion binaria de sentimiento, 2 etiquetas). Sobre esa base, NeuralOps aplica `ROASTCompressor` (`roast_hashed_linear`), que reemplaza las capas lineales y Conv1D elegibles por `ROASTLinear`: una implementacion de comparticion de pesos mediante hashing, disenada para ser consciente del hardware y reducir el numero de parametros fisicos almacenados.

Tras la compresion se evalua la caida de precision; si el zero-shot baja mas de 2,0 % con una reduccion superior a 1,10x, se aplica un `LoRA healing` de rango 8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras). El checkpoint publicado corresponde al rango k=64, seleccionado como "showcase rank" en la tabla Pareto.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, tarea SST-2.
- Generacion de texto: no (es un modelo encoder de clasificacion).
- Razonamiento, codigo y matematicas: no disponibles como capacidades declaradas.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento).
- Inferencia con reconstruccion manual de la topologia comprimida via `neuralops.core.compression_pipeline.compress_model` o con la API `neuralops.hub.load_surgeried_model`.

## Casos de uso

- Investigacion en compresion de modelos: usar el checkpoint como linea base reproducible para comparar `roast_hashed_linear` frente a otras tecnicas (pruning, cuantizacion, destilacion) sobre un mismo profesor y dataset.
- Estudio de LoRA healing: analizar cuanto recupera un adaptador LoRA de rango 8 tras una compresion agresiva de 4,45x, dado que la precision final (50,92 %) sigue muy lejos del profesor (91,63 %).
- Analisis de escalabilidad de rango: la tabla Pareto (k=256, 128, 64, 32) permite estudiar el efecto del rango en el ratio fisico y la precision antes y despues del healing.
- Prototipado de pipelines de compresion en NeuralOps: validar el flujo `compress_model` + `load_state_dict(strict=False)` + inferencia antes de aplicarlo a modelos mayores.
- Docencia y divulgacion: ejemplo practico de que una compresion de 4,45x con hashing sin un ajuste posterior adecuado degrada la precision hasta niveles cercanos al azar en una tarea binaria.
- Benchmark interno de infraestructura: medir tiempos de carga, inferencia y reconstruccion de topologias comprimidas en GPU consumer (RTX 3090) frente a modelos sin comprimir.

No se recomienda su uso en atencion al cliente, analisis de sentimiento en produccion ni ningun escenario donde se requiera precision fiable, dado que la accuracy de 50,92 % en una tarea binaria es practicamente equivalente a una prediccion aleatoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=64) | 50,92 % |
| GLUE SST-2 Validation Accuracy (zero-shot, sin healing) | 49,20 % |
| Teacher Baseline SST-2 Accuracy (`bert-base-uncased` afinado) | 91,63 % |
| Parity delta vs teacher | -40,71 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion SST-2):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Parity vs teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 4,45x | 24.622.850 (-77,5 %) | 49,20 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 4,45x | 24.622.850 (-77,5 %) | 49,20 % | 50,80 % (LoRA) | -40,83 % |
| 64 (publicado) | 4,45x | 24.622.850 (-77,5 %) | 49,20 % | 50,92 % (LoRA) | -40,71 % |
| 32 | 4,45x | 24.622.850 (-77,5 %) | 49,20 % | 50,46 % (LoRA) | -41,17 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa 47,2 MB y el modelo comprimido tiene 24,6 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre (GTX 1050, RTX 3060, RTX 4090, A100, H100); la evaluacion del autor se hizo en una RTX 3090 (24 GB).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: la model card solo documenta carga mediante la libreria `neuralops` (`compress_model` + `load_state_dict` o `load_surgeried_model`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint PyTorch con topologia modificada, requiere reconstruir primero la arquitectura comprimida.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-roast-hashed-linear-sst2` | 24,6 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face (42 descargas) |
| `google-bert/bert-base-uncased` | 109,5 M | 512 tokens | no disponible (modelo preentrenado sin cabeza SST-2) | Apache 2.0 | Hugging Face |
| Teacher afinado en SST-2 (referencia de la model card) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 (base) | No se publica como checkpoint separado en la informacion disponible |
| `textattack/bert-base-uncased-SST-2` (alternativa habitual) | 109,5 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa muestra que la compresion de 4,45x sacrifica 40,71 puntos de accuracy frente al profesor, por lo que el modelo comprimido no es competitivo en calidad con el BERT-base afinado original ni con alternativas estandar de SST-2.

## Limitaciones y advertencias

- Precision muy baja: 50,92 % en una tarea binaria equivale practicamente a adivinar; no usar en produccion.
- Modelo etiquetado como `experimental` por el autor; sin garantias de estabilidad ni soporte.
- Solo ingles; no apto para otros idiomas.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de `bert-base-uncased` y del dataset GLUE SST-2 (dominio de resenas de cine), sin filtrado adicional documentado.
- Riesgo de alucinacion: no aplica directamente (modelo de clasificacion), pero las predicciones son poco fiables por la degradacion de precision.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `bert-base-uncased` es Apache 2.0, por lo que conviene revisar ambas condiciones en uso comercial.
- Requiere reconstruir la topologia comprimida con la libreria `neuralops` antes de cargar los pesos (`strict=False`), lo que anade complejidad de despliegue y riesgo de desalineacion de pesos.
- El tamano del repo figura como 0.0 GB en la metadata de Hugging Face, mientras que la model card indica 47,2 MB de pesos; verificar los artefactos reales antes de descargar.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-roast-hashed-linear-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/roast_hashed_linear.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
