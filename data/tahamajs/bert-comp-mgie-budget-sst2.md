# tahamajs/bert-comp-mgie-budget-sst2

## Resumen

`bert-comp-mgie-budget-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) fine-tuneado en GLUE SST-2 y posteriormente comprimido mediante la tecnica `mgie_budget` (`MGIESVDBudgetCompressor`) de la libreria NeuralOps, desarrollada por tahamajs. El modelo resultante conserva 35.170.562 parametros, lo que representa una reduccion del 67,88 % y un ratio de compresion fisica de 3,11x respecto al modelo original.

La relevancia del modelo no reside en su rendimiento absoluto, sino en su valor como artefacto de investigacion sobre compresion de modelos. El autor documenta una evaluacion Pareto multi-rango (k=256, 128, 64, 32) con y sin "LoRA healing" (adaptadores LoRA r=8 aplicados tras la compresion para recuperar precision), lo que permite estudiar el compromiso entre ratio de compresion y calidad downstream en un caso controlado.

El checkpoint publicado corresponde al rango k=64, que tras el proceso de healing alcanza un 74,77 % de accuracy en la validacion de SST-2, frente al 91,63 % del modelo profesor original. Es, por tanto, un modelo de clasificacion de sentimiento binaria en ingles, no un modelo generativo, y su uso previsto es la experimentacion con tecnicas de compresion y no el despliegue en produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), comprimido con MGIE-SVD de asignacion de rango proporcional a la entropia global |
| Parametros totales | 35.170.562 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia via NeuralOps |

## Arquitectura y entrenamiento

La arquitectura base es BERT-base uncased, un transformer encoder de 12 capas con dimension oculta 768, fine-tuneado originalmente en GLUE SST-2 (clasificacion de sentimiento binaria). Sobre ese checkpoint se aplica el compresor `MGIESVDBudgetCompressor`, que realiza una descomposicion SVD de bajo rango con asignacion de rango global proporcional a la entropia de cada capa, seleccionando un rango k uniforme de 64 para el checkpoint publicado.

El proceso de recuperacion ("LoRA healing") aplica adaptadores LoRA de rango r=8 durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos, activados cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. El autor no detalla la composicion exacta del dataset de entrenamiento mas alla de GLUE SST-2, ni si hubo RLHF/DPO (no aplicable a un modelo de clasificacion). La innovacion tecnica destacable es la asignacion de rango guiada por entropia y el pipeline de healing presupuestado, documentado en el repositorio NeuralOps.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles sobre texto de entrada.
- Inferencia de texto corto a moderado propio de resenas (formato SST-2).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Investigacion en compresion de modelos: sirve como caso de referencia reproducible para comparar tecnicas SVD de bajo rango frente a poda o cuantizacion, ya que el autor publica telemetria de todos los rangos evaluados.
- Analisis de sentimiento de resenas en ingles con requisitos de memoria reducidos: el checkpoint de 67,2 MB permite desplegar clasificacion binaria en entornos con restricciones de almacenamiento, asumiendo la perdida de precision frente al modelo profesor.
- Docencia y formacion: util para ilustrar el compromiso entre ratio de compresion (3,11x) y accuracy (-16,86 puntos frente al profesor) en un ejercicio controlado.
- Baseline de ablacion: punto de partida para experimentos que apliquen tecnicas de recuperacion adicionales (destilacion, mas pasos de LoRA) sobre el mismo checkpoint.
- Pruebas de integracion de la libreria NeuralOps: valida el flujo `load_surgeried_model` y la reconstruccion de topologia comprimida en pipelines de CI.
- Filtrado rapido de sentimiento en corpus de investigacion en ingles donde la precision del 74,77 % sea aceptable y el coste computacional priorite.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validacion (872 muestras), evaluados en NVIDIA GeForce RTX 3090 (24 GB):

| Rango (k) | Ratio fisico | Parametros (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 68,58 % | -23,05 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 66,97 % | -24,66 % |
| 64 (publicado) | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 74,77 % | -16,86 % |
| 32 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |

El checkpoint publicado (k=64) obtiene 74,77 % de accuracy en la validacion de SST-2 segun el model-index del autor. El profesor `bert-base-uncased` fine-tuneado alcanza 91,63 %. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint comprimido (35,2 M parametros, ~140 MB); el peso serializado ocupa 67,2 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el autor evaluo en RTX 3090 (24 GB).
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: requiere la libreria NeuralOps para reconstruir la topologia comprimida antes de cargar el state dict; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-mgie-budget-sst2` (k=64) | 35,2 M | no disponible | 74,77 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` fine-tuneado SST-2 (profesor) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-base estandar sin fine-tune SST-2 | 109,5 M | 512 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comprimidos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa: -16,86 puntos de accuracy frente al modelo profesor en SST-2; no apto para produccion que exija alta exactitud.
- El checkpoint requiere reconstruir la topologia comprimida con `compress_model` de NeuralOps antes de cargar los pesos; no es un `transformers` plug-and-play.
- El rango k=32 fallo con `FAIL_CRASH`, lo que indica inestabilidad del pipeline de compresion en rangos muy agresivos.
- Solo soporta ingles; el vocabulario `bert-base-uncased` limita el tratamiento de otros idiomas.
- Riesgo de sesgos heredados de BERT-base y del corpus SST-2 (resenas de peliculas), no evaluados ni mitigados en la model card.
- Riesgo de alucinacion no aplicable (modelo de clasificacion), pero si de clasificaciones erroneas en dominios alejados de SST-2.
- La licencia MIT se aplica al artefacto; el modelo base subyacente es Apache 2.0, sin conflicto conocido para uso comercial, aunque la precision limitada desaconseja ese uso.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-mgie-budget-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mgie_svd_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
