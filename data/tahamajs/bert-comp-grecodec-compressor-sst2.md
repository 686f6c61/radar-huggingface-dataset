# tahamajs/bert-comp-grecodec-compressor-sst2

## Resumen

`bert-comp-grecodec-compressor-sst2` es un checkpoint de BERT-Base comprimido fisicamente y "curado" con LoRA, publicado por el autor tahamajs dentro del ecosistema NeuralOps (libreria `neuralops`). Parte de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 y aplica el compresor `grecodec_compressor` (familia `low_rank`) en un rango seleccionado `k=64`, reduciendo los parametros de 109,48 M a 35,17 M (ratio de compresion fisica de 3,11x, -67,9 %).

El modelo resuelve una tarea muy concreta: clasificacion de sentimiento binaria en ingles (SST-2), con una precision declarada del 75,57 % en el split de validacion. Su interes no esta en el rendimiento absoluto, sino en demostrar un pipeline de compresion de modelos con evaluacion Pareto multi-rango y recuperacion mediante LoRA, empaquetado como artefacto reproducible.

Es relevante para ingenieros que investigan tecnicas de compresion de bajo rango aplicadas a transformers pequenos y para quienes quieren reproducir el flujo de NeuralOps. No es un modelo de proposito general: es un artefacto de investigacion sobre compresion, con una caida de precision de -16,06 puntos frente al profesor original (91,63 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768), comprimido con `grecodec_compressor` (familia low_rank) |
| Parametros totales | 35.165.954 (comprimido); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de BERT-Base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantizacion declarada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado; requiere reconstruccion de topologia NeuralOps) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros. Sobre ese modelo afinado en SST-2 se aplica el compresor `grecodec_compressor_factory` del registro `COMPRESSOR_REGISTRY` de NeuralOps, que reduce la representacion de pesos mediante factores de bajo rango. El checkpoint empaquetado corresponde al rango `k=64`, con 35.165.954 parametros y un ratio de compresion fisica de 3,113x.

El proceso de recuperacion ("healing") aplica LoRA con `r=8`, 50 pasos y `lr=2e-4` (presupuesto de 45 s) cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x. La evaluacion multi-rango se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Los adaptadores LoRA quedan integrados en el state dict serializado. No se detalla la composicion del dataset de entrenamiento mas alla de GLUE SST-2 ni si hubo RLHF/DPO (no aplicable en esta tarea).

## Capacidades

- Clasificacion de sentimiento binaria en ingles (positivo/negativo) sobre texto corto, estilo SST-2.
- Inferencia de texto con tokenizer estandar `bert-base-uncased` (vocabulario WordPiece).
- Ejecucion en CPU y GPU con PyTorch, previa reconstruccion de la topologia comprimida.
- Integracion con el Hub API de NeuralOps (`load_surgeried_model`) para carga en una linea.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles (modelo uncased entrenado principalmente en ingles).

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificar resenas cortas en ingles como positivas o negativas usando el tokenizer estandar de BERT; adecuado por su tamano reducido (35 M de parametros) y bajo coste de inferencia.
- Filtrado de comentarios en pipelines de moderacion: preetiquetar grandes volumenes de texto en ingles con un modelo de 67,2 MB antes de pasar a un clasificador mas costoso.
- Investigacion en compresion de modelos: servir como punto de referencia reproducible para comparar `grecodec_compressor` frente a otras tecnicas de bajo rango, con telemetria en `compression_summary.json`.
- Docencia y experimentacion: ejemplo practico de flujo compresion + LoRA healing sobre un transformer pequeno, ejecutable en una unica GPU consumer.
- Prototipado rapido de clasificadores: base para experimentos de destilacion o afinado adicional en dominios especificos en ingles.
- Despliegue en entornos con restricciones de memoria: el checkpoint de 67,2 MB cabe en dispositivos con poca VRAM o incluso CPU, para tareas de clasificacion de bajo throughput.
- Benchmarking de infraestructura: validar pipelines de carga de modelos comprimidos con `neuralops.hub` en entornos de CI.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validacion (accuracy) | 75,57 % |
| Profesor original (BERT-Base SST-2) | 91,63 % |
| Delta de paridad vs profesor | -16,06 % |
| Zero-shot (sin healing, k=64) | 51,38 % |

Evaluacion multi-rango (RTX 3090, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros (reduccion) | Zero-shot | Con healing | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,40 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 68,12 % (LoRA) | -23,51 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 75,57 % (LoRA) | -16,06 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,89 % | 72,36 % (LoRA) | -19,27 % |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en fp32 (35 M de parametros); el checkpoint ocupa 67,2 MB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el autor evaluo en RTX 3090 (24 GB) pero el modelo no la requiere.
- Cabe holgadamente en cualquier GPU consumer e integrada.
- Opciones de despliegue: PyTorch + `neuralops` (obligatorio para reconstruir la topologia comprimida antes de cargar el state dict); no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-grecodec-compressor-sst2` | 35,17 M (comprimido) | no disponible | 75,57 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada; se incluyen solo como referencia de categoria y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Caida de precision severa: -16,06 puntos frente al profesor (75,57 % vs 91,63 %), lo que lo hace inadecuado para produccion donde se requiera precision alta.
- El resultado de 75,57 % esta declarado como no verificado (`verified: false`) y procede de una unica evaluacion sobre 872 muestras.
- El rango k=256 con healing rinde peor (50,92 %) que el zero-shot (59,40 %), lo que sugiere inestabilidad del proceso de recuperacion LoRA en algunos rangos.
- Requiere la libreria `neuralops` y reconstruir la topologia comprimida antes de cargar los pesos; no es cargable directamente con `AutoModel.from_pretrained`.
- Solo ingles; no apto para clasificacion multilingue.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en dominios distintos de SST-2 (resenas de pelicula).
- Sesgos heredados de BERT-Base uncased y del dataset SST-2 (dominio de resenas cinematograficas, registro formal).
- Licencia MIT permite uso comercial, pero el modelo base BERT-Base uncased esta bajo Apache 2.0; conviene revisar las condiciones combinadas.
- Artefacto de investigacion: el autor no documenta validacion fuera de SST-2 ni pruebas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-grecodec-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/grecodec_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
