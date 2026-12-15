# tahamajs/bert-comp-optimal-subspace-projection-sst2

## Resumen

`bert-comp-optimal-subspace-projection-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido mediante la tecnica `optimal_subspace_projection` de la libreria NeuralOps, basada en SVD aleatorizado con conciencia de activaciones. El autor es `tahamajs` y el modelo se publica como artefacto de diagnostico de la frontera de Pareto entre rango de compresion y precision, no como un clasificador de sentimiento listo para produccion.

El checkpoint empaquetado corresponde al rango `k=256`, que reduce los parametros a 67.016.450 (-38,79 %, ratio de compresion fisica 1,63x) y alcanza un 72,59 % de accuracy en la particion de validacion de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir (-19,04 puntos porcentuales). Tras la compresion se aplico un "healing" con LoRA de rango 8 (50 pasos, lr 2e-4), que recupera la precision desde el 50,92 % en zero-shot hasta el 72,59 %.

Su relevancia actual es metodologica: documenta de forma reproducible la degradacion por rango (k=256, 128, 64 y 32) y sirve como referencia para evaluar tecnicas de compresion de modelos Transformer en tareas de clasificacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768, comprimido con SVD aleatorizado (`optimal_subspace_projection`) |
| Parametros totales | 67.016.450 en el checkpoint empaquetado (k=256); profesor original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT-base-uncased: 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint serializa factores de bajo rango y adaptadores LoRA, no cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), mas `config.json`, `compression_summary.json` y assets del tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones de embedding, afinado para clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese checkpoint se aplica `OptimalSubspaceProjectionCompressor` (familia `svd` de NeuralOps), que aproxima las matrices de pesos mediante proyeccion en subespacios optimos calculada con SVD aleatorizado guiado por activaciones. El resultado fisico es un state dict comprimido con factores de bajo rango, y en el caso del rango k=256 se anaden adaptadores LoRA de rango 8 como mecanismo de recuperacion de precision.

El proceso de evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). La politica de healing aplica LoRA cuando la compresion zero-shot degrada la precision mas de 2,0 % con una reduccion superior a 1,10x, con un presupuesto de 50 pasos, lr=2e-4 y 45 segundos. No se documentan en la informacion disponible el numero de tokens de entrenamiento del afinado original ni la composicion del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (positivo/negativo) sobre frases de SST-2.
- Codificacion contextual bidireccional de texto en ingles mediante BERT-base.
- Inferencia con topologia comprimida reconstruida a partir de `config.json` y `compression_summary.json`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de clasificacion, no generativo).
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: ninguna adicional documentada; el artefacto incluye telemetria de evaluacion multi-rango (k=256, 128, 64, 32).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo clasifica frases cortas en dos clases; su utilidad practica queda limitada por la caida de 19,04 puntos frente al profesor, por lo que solo es adecuado en escenarios donde la compresion prime sobre la precision.
- Investigacion en compresion de modelos: sirve como punto de referencia reproducible para comparar tecnicas de SVD, pruning o destilacion sobre BERT-base en GLUE SST-2, con telemetria completa por rango.
- Validacion de pipelines de "LoRA healing": el checkpoint documenta el efecto de un ajuste LoRA de rango 8 y 50 pasos tras la compresion, util para calibrar presupuestos de recuperacion en otros modelos.
- Prototipado en entornos con recursos limitados: con 67 M de parametros y un checkpoint de 127,9 MB, cabe en GPU consumer y permite iterar rapidamente en experimentos de clasificacion.
- Ensenanza de tecnicas de compresion: el repositorio incluye script de reconstruccion y evaluacion multi-rango, lo que facilita demostraciones practicas de trade-offs rango-precision.
- Filtrado aproximado de contenido en ingles: en pipelines donde se tolera menor exactitud, puede usarse como clasificador rapido de polaridad para prefiltrar grandes volumenes de texto antes de un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Acc tras LoRA | Diferencia vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | no disponible | 91,63 % | 0,00 pp |
| `k=256` (checkpoint publicado) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | 72,59 % | -19,04 pp |
| `k=128` | 2,39x | 45.782.786 (-58,2 %) | 50,23 % | 72,25 % | -19,38 pp |
| `k=64` | 3,11x | 35.165.954 (-67,9 %) | 49,20 % | 71,22 % | -20,41 pp |
| `k=32` | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 67,66 % | -23,97 pp |

Tarea: clasificacion de sentimiento, dataset `nyu-mll/glue` config `sst2`, split `validation` (872 muestras), metrica accuracy. Todos los valores son declarados por el autor y marcados como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint de 67 M de parametros (127,9 MB de pesos); el modelo profesor requiere aproximadamente 440 MB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-optimal-subspace-projection-sst2` (k=256) | 67,0 M | no disponible (base: 512) | 72,59 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,5 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparacion relevante es con el profesor: el checkpoint comprimido iguala aproximadamente el tamano de DistilBERT (67 M) pero con una precision declarada notablemente inferior a la del BERT-base afinado. No se dispone de datos de benchmarks para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de precision severa: -19,04 puntos porcentuales respecto al profesor (72,59 % frente a 91,63 %); el propio autor etiqueta el estado como "Degraded".
- En rangos menores la caida llega a -23,97 pp (k=32 con 67,66 %), lo que ilustra la fragilidad de la compresion agresiva.
- Solo ingles: el vocabulario y el afinado corresponden a `bert-base-uncased` en GLUE SST-2.
- Tarea unica: clasificacion binaria de sentimiento; no es un modelo generativo ni soporta instrucciones, tool calling ni agentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas por la perdida de capacidad del modelo comprimido.
- Requiere la libreria NeuralOps para reconstruir la topologia antes de cargar los pesos; no es un checkpoint estandar de `transformers` cargable directamente.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia MIT: permite uso comercial, pero la calidad del modelo limita su idoneidad para produccion sin validacion adicional.
- El modelo base `bert-base-uncased` tiene un limite de 512 tokens, aunque este dato no se explicita en la ficha del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-optimal-subspace-projection-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/optimal_subspace_projection.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
