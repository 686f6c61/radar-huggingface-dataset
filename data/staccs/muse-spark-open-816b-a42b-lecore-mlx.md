# staccs/Muse-Spark-Open-816B-A42B-lecore-mlx

## Resumen

Muse-Spark-Open-816B-A42B-lecore-mlx es una cuantizacion mixta de precision del modelo base Muse-Spark-Open-816B-A42B, un transformer MoE de 816 mil millones de parametros totales con 42 mil millones activos, publicado por meta-models. Esta version la distribuye el usuario staccs bajo el paraguas de su flota QwenCoin y la herramienta TensorFold, aplicando un esquema de cuantizacion por tensor denominado leCore sobre la torre de texto del modelo original. El resultado ocupa 260,3 GB, un 5,9x menos que el BF16 original (1531 GB), con una media de 2,54 bits por peso almacenado.

El interes tecnico esta en el metodo de asignacion de bits: un pase de sensibilidad KL exacto sobre el modelo en precision completa, probando cada tensor a 2, 3 y 4 bits y midiendo su efecto en los logits finales, seguido de una asignacion tipo mochila (knapsack) a un presupuesto de tamano de 260 GB. El histograma resultante es de 204 tensores a 2 bits, 162 a 3 bits y 192 a 4 bits, con embeddings a 4 bits, LM head a 6 bits y routers y normalizaciones en BF16. No incluye las torres de vision ni audio.

La relevancia practica es limitada pero concreta: permite ejecutar un modelo de 816B en una sola maquina Apple Silicon de clase 512 GB o en un despliegue MLX multi-GPU, algo imposible con el BF16 original. El coste es una degradacion medible de calidad: la perplejidad en WikiText-2 sube de 2,956 a 5,149 (+74,2%) y la precision MMLU 5-shot cae de 94,7% a 88,2% en un subconjunto de 228 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion lineal, implementacion MLX (`muse_spark.py`) |
| Parametros totales | 819.990.552.064 (816B) |
| Parametros activos | 42B (A42B) |
| Longitud de contexto | no disponible (la model card usa ventanas de evaluacion de 512 tokens y cita KV a 8.192 tokens, pero no declara la ventana maxima) |
| Tipos de cuantizacion | MLX 4-bit affine mixta: 2/3/4 bits por tensor, group size 64; media 2,02 bits en pesos lineales/expertos y 2,54 bits por peso almacenado global |
| Idiomas soportados | en |
| Licencia | Muse Model License (otra, con Usage Policy como Exhibit A) |
| Formato de pesos | safetensors (33 shards, 260,26 GB), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 816B totales y 42B activos, con atencion lineal en parte de sus capas, segun se deduce del propio repositorio (que menciona "linear-attention state" en el calculo de memoria). Esta version es exclusivamente la torre de texto: las torres de vision y audio del modelo original no estan incluidas. La implementacion en MLX vive en un fichero `muse_spark.py` de 11,7 KB que debe copiarse manualmente en `mlx_lm/models/`, porque mlx-lm no incluye aun la arquitectura `muse_spark`.

El proceso de cuantizacion, denominado leCore, consiste en un pase de sensibilidad KL exacto sobre el modelo en precision completa: cada tensor se prueba a 2, 3 y 4 bits y se mide el efecto sobre los logits finales, tras lo cual una asignacion tipo knapsack distribuye el presupuesto de bits hasta un objetivo de 260 GB. La model card indica que ese tamano esta cerca del suelo para este group size, ya que un modelo todo a 2 bits ocuparia unos 257 GB. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ni innovaciones de decodificacion o atencion mas alla de la mencion a atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general, evidenciado por la evaluacion MMLU 5-shot sobre las 57 materias.
- Generacion de codigo, con perplejidad medida sobre codigo de la libreria estandar de Python.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas no esta soportado oficialmente.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento agente multi-paso: no confirmado; la model card lista los benchmarks agenticos como no medidos.
- Vision y audio: no incluidas en esta cuantizacion (solo torre de texto).
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en MLX sobre Apple Silicon mediante `mlx-lm` 0.32.1 y `mlx` 0.32.4, previa copia manual del fichero de implementacion.

## Casos de uso

- Investigacion de cuantizacion extrema: sirve como referencia reproducible para estudiar el compromiso tamano-calidad de esquemas mixtos por tensor frente a cuantizacion uniforme, con deltas de perplejidad y MMLU publicados y medidos sobre los mismos tokens.
- Despliegue en estaciones Apple Silicon de gran memoria: un Mac Studio de clase 512 GB puede alojar los 260 GB de pesos mas la cache KV, permitiendo servir un MoE de 816B en local sin cluster de GPUs.
- Evaluacion comparativa de tecnicas de compresion: el par BF16 vs leCore sobre WikiText-2 y codigo Python permite contrastar metodos alternativos (NVFP4, cuantizacion uniforme) bajo la misma tuberia de evaluacion.
- Generacion de codigo en ingles en entornos aislados: con perplejidad de 2,726 sobre codigo de la stdlib y licencia restrictiva, encaja en prototipado interno o analisis offline, no en servicios publicos sin revision legal.
- Experimentacion con arquitecturas MoE y atencion lineal en MLX: el fichero `muse_spark.py` y los PRs abiertos de TensorFold permiten probar loaders alternativos (ROCm, MPS) sobre pesos reales.
- Docencia y formacion tecnica: permite mostrar en una sola maquina el funcionamiento interno de un MoE de gran escala, incluidos routers y normalizaciones en BF16 frente a expertos cuantizados.
- Benchmarking de infraestructura de memoria unificada: util para medir throughput y latencia de MLX con pesos de 260 GB y cuantizacion mixta, aunque la model card no publica cifras de rendimiento.

## Benchmarks y rendimiento

| Metrica | BF16 original | leCore 260 GB | Variacion |
|---|---|---|---|
| Perplejidad WikiText-2 test (32.704 tokens, ventanas de 512) | 2,956 | 5,149 | +74,2% |
| Perplejidad codigo stdlib Python (8.176 tokens) | 1,635 | 2,726 | +66,7% |
| MMLU accuracy (5-shot, 228 preguntas, 4 por materia, 57 materias) | 94,7% | 88,2% | -6,5 puntos |

La model card advierte que el subconjunto MMLU es pequeno (228 preguntas, ruido de muestreo de ±2-3 puntos) y debe tratarse como comprobacion de sanidad, no como benchmark completo. No se midieron MMLU completo, GSM8K, contexto largo, multimodal, agentico ni una linea base de cuantizacion uniforme. Las perplejidades usan ventanas cortas de 512 tokens, por lo que no son comparables con cifras publicadas de otros modelos; la parte significativa es el delta BF16 frente a leCore.

## Requisitos de hardware

- Memoria: los pesos solos ocupan 260 GB; la model card estima unos 273+ GB de memoria unificada o de GPU, mas cache KV. Con KV fp16 a 8.192 tokens se anaden 0,50 GiB (sin contar el estado de atencion lineal).
- No cabe en una maquina de 128 GB ni de 192 GB. Se necesita una estacion de clase Mac Studio de 512 GB o un despliegue MLX multi-GPU.
- La tabla de ajuste del repositorio marca "no" para 24 GB, 36 GB y 128 GB Strix Halo (con su pool HIP medido de 107,87 GiB).
- GPU: no hay soporte CUDA confirmado; el motor es MLX sobre Apple Silicon. TensorFold con ROCm, MLX y MPS esta en PRs abiertos y, segun la model card, todavia no se ha generado ningun token desde ningun checkpoint con esos loaders.
- Despliegue: `mlx-lm` 0.32.1 con `mlx` 0.32.4, copiando `muse_spark.py` a `mlx_lm/models/`. No hay GGUF porque llama.cpp no implementa la arquitectura `muse_spark`; tampoco se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Spark-Open-816B-A42B (BF16) | 816B totales / 42B activos | no disponible | safetensors, 1531 GB | Muse Model License | Hugging Face (meta-models) |
| Muse-Spark-Open-816B-A42B NVFP4 | 816B totales / 42B activos | no disponible | NVFP4, 496 GB | Muse Model License | publicada segun la model card |
| Muse-Spark-Open-816B-A42B-lecore-mlx (esta ficha) | 816B totales / 42B activos | no disponible | safetensors MLX mixto 2/3/4 bits, 260,3 GB | Muse Model License | Hugging Face (staccs) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos es interna a la familia: frente al BF16, esta version es 5,9x mas pequena y pierde 6,5 puntos de MMLU en el subconjunto evaluado; frente al NVFP4 (496 GB) es 1,9x mas pequena, pero no se han publicado metricas del NVFP4 en la informacion disponible para comparar calidad.

## Limitaciones y advertencias

- Degradacion de calidad medible: perplejidad +74,2% en WikiText-2 y +66,7% en codigo Python; MMLU cae 6,5 puntos. No es un sustituto directo del BF16 en tareas sensibles a precision.
- Evaluacion incompleta: sin MMLU completo, GSM8K, contexto largo, multimodal ni agentico; el subconjunto MMLU de 228 preguntas tiene ruido de ±2-3 puntos.
- Solo ingles declarado; no hay soporte oficial de otros idiomas.
- Solo torre de texto: sin vision ni audio.
- Requiere copiar manualmente `muse_spark.py` en `mlx_lm/models/`; no funciona con mlx-lm estandar sin ese paso.
- Sin GGUF ni soporte llama.cpp; los loaders TensorFold para ROCm/MPS estan en PRs abiertos y no han generado tokens, segun la propia model card.
- Licencia Muse Model License con Usage Policy como Exhibit A: obliga a cumplir la politica de uso y a mostrar de forma prominente "Built with Muse Spark Open" en todas las copias y derivados. Revisar el texto completo antes de cualquier uso comercial.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra y el modo circuits figura como "pending bake"; tratar ese artefacto con cautela.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible; la cuantizacion agresiva puede amplificarlos.
- La model card no publica latencia ni throughput, por lo que no se puede garantizar un rendimiento de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia (LICENSE.md en el repositorio) y Usage Policy (USE_POLICY.md en el repositorio)
