# Tonic/halo-kernel-w-sft-v2-merged

## Resumen

`Tonic/halo-kernel-w-sft-v2-merged` es un checkpoint experimental derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic dentro de la competicion Halo (pista ft-hf weight-space) y de la coleccion EuskalQuant. Se trata de una variante materializada en espacio de pesos: un adaptador LoRA entrenado con SFT sobre trayectorias generadas ("brazo W", orientado a escribir kernels CUDA) se fusiono sobre el modelo base Qwen3-4B-Instruct, dando lugar a un checkpoint completo de 4.022.468.096 parametros en formato safetensors.

El modelo no busca ser un asistente generalista mejorado, sino servir como artefacto de comparacion dentro de una linea de investigacion sobre escritura de pesos y generacion de kernels. La model card lo describe explicitamente como "earlier W arm merged into Qwen3-4B", conservado para comparar frente a variantes posteriores. Su relevancia es, por tanto, metodologica: demuestra el pipeline de entrenamiento de adaptadores, fusion y evaluacion head-to-head contra el ancestro correcto.

La evaluacion publicada se limita a una metrica de perplejidad relativa (ratio 1.0039 frente al modelo original, es decir, un +0.4 %), sin datos de benchmarks estandar. La licencia es Apache 2.0 y el repo ocupa 8.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), derivada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3-4B-Instruct-2507 (transformer decoder-only de 4B parametros). Sobre ese base se entrenaron dos adaptadores LoRA con Halo SFT sobre trayectorias generadas: el brazo W (kernel-writer), que recibe un prompt para emitir un kernel CUDA de una primitiva GPU y se entrena con pares (prompt, kernel de referencia + benchmark), evaluado sobre un conjunto de kernels reservado; y el brazo F (weight-bit-writer), que recibe coordenadas de bloque y estadisticas para emitir los bits crudos de un bloque de pesos (modo stats-prompt, con ~100 % de tasa de parseo), cuyos bloques se parsean y materializan en un checkpoint completo. Este repositorio corresponde al brazo W fusionado.

El proceso de materializacion se implementa en el repositorio de codigo del autor (`daytona_multimodel.py`, `daytona_fullgen.py`, `daytona_materialize.py`, `daytona_eval_h2h.py`) y puede reproducirse mediante el Space EuskalQuant. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Generacion de kernels CUDA para primitivas GPU (capacidad objetivo del brazo W).
- Escritura de bits de bloques de pesos a partir de coordenadas y estadisticas (capacidad del brazo F del mismo pipeline, no de este checkpoint concreto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre escritura de pesos en espacio de pesos: el checkpoint sirve como referencia materializada para comparar variantes del brazo W frente al ancestro Qwen3-4B-Instruct-2507 en el mismo harness de evaluacion.
- Generacion asistida de kernels CUDA: el adaptador W fue entrenado para emitir kernels de primitivas GPU a partir de un prompt; puede usarse como punto de partida para experimentos de sintesis de codigo CUDA, siempre validando el resultado con compilacion y benchmarks reales.
- Reproduccion de experimentos de la competicion Halo: los scripts `daytona_*` del repositorio permiten regenerar y evaluar el pipeline completo con este checkpoint como entrada.
- Estudio de degradacion por fusion de LoRA: la metrica de perplejidad relativa (ratio 1.0039) permite analizar el coste de fusionar un adaptador SFT especializado sobre un modelo instruct generalista.
- Linea base para comparativas head-to-head: al estar evaluado contra su ancestro con el mismo seed set y harness, es util como control en experimentos posteriores de la coleccion EuskalQuant.
- Experimentacion con el Space EuskalQuant: el checkpoint se puede usar como material de partida para materializar nuevas variantes mediante el Space publicado por el autor.

## Benchmarks y rendimiento

| Metrica | Materializado (este repo) | Modelo origen (Qwen/Qwen3-4B-Instruct-2507) | Delta |
|---|---|---|---|
| Perplejidad (ratio) | 1.0039 | 1.0 | +0.4 % |
| Tamano del fichero de pesos | 0.000 GB (segun model card) | 0.000 GB | - |

Condiciones de evaluacion: mismo harness, mismo conjunto de semillas, comparacion head-to-head contra el ancestro por familia; los JSON de resultados estan en el dataset Tonic/halo-demo-v1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022 millones de parametros, en fp16/bf16 se situaria en torno a 8-9 GB de pesos mas overhead, y en cuantizaciones de 8 o 4 bits aproximadamente 4-5 GB y 2-3 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090) en bf16, y en GPUs consumer de gama media con cuantizacion.
- Cabe en consumer GPU: si, segun el tamano de 4B parametros, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints. No se documentan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-v2-merged | 4.022.468.096 | no disponible | ppl ratio 1.0039 vs ancestro | apache-2.0 | Hugging Face (1148 descargas, 1 like) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4B | no disponible en esta ficha | referencia (ppl ratio 1.0) | no disponible en esta ficha | Hugging Face |
| Tonic/halo-kernel-w-sft-v2 (adaptador LoRA previo a la fusion) | adaptador sobre base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de la misma categoria mas alla del ancestro y del adaptador previo.

## Limitaciones y advertencias

- Es un checkpoint experimental de competicion, descrito por el autor como "earlier W arm; kept for comparison"; no esta pensado como modelo de produccion.
- La unica evaluacion publicada es una perplejidad relativa (+0.4 % frente al ancestro); no hay benchmarks de tareas que permitan estimar calidad real en codigo, razonamiento o conversacion.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La model card muestra valores de tamano de fichero de pesos de 0.000 GB, lo que indica que la tabla comparativa del README esta incompleta o mal generada; conviene verificar los pesos reales en el repo (8.1 GB).
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3-4B-Instruct-2507; conviene revisar la licencia y condiciones del modelo base antes de uso comercial.
- No se documentan requisitos de hardware ni opciones de cuantizacion; cualquier despliegue en produccion requeriria validacion propia.
- El entrenamiento del brazo W se basa en trayectorias generadas y un conjunto de kernels reservado; no se detalla el tamano de esos datos, por lo que no se puede evaluar la cobertura de la especializacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-v2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Codigo y explainer: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
