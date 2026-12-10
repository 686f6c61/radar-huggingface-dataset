# staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin

## Resumen

Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin es una cuantizacion en 3 bits (formato MLX affine) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parametros totales. La publica el usuario staccs bajo licencia Apache 2.0, como parte de su flota "QwenCoin" y usando su motor TensorFold. El objetivo es claro: hacer que un MoE de 35B parametros quepa y funcione en un Mac de Apple Silicon con 32 GB de memoria unificada, algo imposible con los pesos en BF16.

La innovacion principal es la combinacion de cuantizacion mixta Hessian-GPTQ con optimizacion rate-distortion (RCO) a 3.300 bits por peso, junto con un esquema de embeddings n-grama por capa (PLE) respaldados en SSD que no consumen RAM de GPU. Segun la model card, la version v2 reduce la divergencia KL frente a BF16 en un 34,18 % respecto a la v1 basada en RTN, con una tasa de victoria documental del 100 % en los dominios evaluados.

Es relevante ahora porque demuestra que tecnicas de cuantizacion agresiva combinadas con offloading a disco pueden llevar modelos MoE de gama alta a hardware de consumo Apple, manteniendo una calidad cercana al original. No obstante, conviene senalar que el modelo base Qwen4-35B-A3B y el propio esquema de cuantizacion presentan datos que no se pueden verificar de forma independiente a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens para el calculo de KV) |
| Tipos de cuantizacion | MLX 3-bit affine (3.300 bpw, GPTQ + RCO mixta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 archivos, 17,39 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) denominado qwen4_moe, con 35.037.607.040 parametros totales. La model card no detalla el numero de parametros activos por token, el numero de expertos ni la composicion del dataset de entrenamiento original. Tampoco se documentan fases de RLHF, DPO ni el volumen de tokens de preentrenamiento. Todo lo relativo al entrenamiento del modelo base queda fuera de la informacion proporcionada.

La aportacion tecnica de esta ficha es la cuantizacion. La v2 aplica GPTQ basado en informacion de Hessiana combinado con una asignacion de precision mixta guiada por optimizacion rate-distortion (RCO), a un presupuesto de 3.300 bits por peso. Ademas, incorpora Per-Layer N-Gram Embeddings (PLE) respaldados en SSD: una tabla Int8 de 19,37 GiB que reside en disco y no ocupa RAM de GPU, con cabeceras `ple_ngram/head_00..15.bin`. El resultado son 17,39 GiB de pesos en Metal RAM, dejando unos 14,6 GiB de margen en un Mac de 32 GB para macOS, aplicaciones y cache KV. La evaluacion de calidad se hizo con divergencia KL en FP64 contra el modelo BF16 sin cuantizar, sobre 77 documentos (64.761 posiciones) y un holdout de 53 documentos (42.193 posiciones).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: el desglose por dominios incluye `math_aime`, con divergencia KL evaluada especificamente.
- Generacion de codigo: dominios `code_python` y `code_sql` evaluados en la cuantizacion.
- Tool calling y JSON estructurado: dominios `tools_json` y `structured_json_table` presentes en la evaluacion.
- Contexto largo: dominio `long_context_qsa` evaluado con 27.076 posiciones.
- Soporte opcional de HATS v3 mediante el script `run_qwen4_mac_ssd_ple.py`, con flags `--hats`, `--softshield`, `--multilingual-guard` y `--loop-breaker` a traves de mlx-hats y LLM-Hats.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo cubre dominios de Python y SQL con alta concordancia Top-1 frente a BF16 (96,32 % y 95,82 %), por lo que sirve para autocompletado y generacion de fragmentos en un entorno de desarrollo sin conexion.
- Prototipado de agentes con tool calling: el dominio `tools_json` muestra un 96,66 % de concordancia Top-1, adecuado para construir agentes que invocan funciones y devuelven JSON estructurado en una maquina de 32 GB.
- Procesamiento de documentos largos: con 8.192 tokens de contexto KV calculados y buen comportamiento en `long_context_qsa`, sirve para resumir y consultar documentacion extensa en local.
- Razonamiento matematico asistido: el dominio `math_aime` mantiene un 90,80 % de Top-1, util para tutoria o resolucion de problemas paso a paso en entornos educativos sin GPU dedicada.
- Generacion de prosa e instrucciones: `instruct_prose` y `prose_diverse` muestran concordancias del 87,49 % y 88,00 %, apropiado para redaccion asistida y borradores.
- Despliegue en estaciones de trabajo Apple Silicon: al caber en 24 GB y 36 GB segun la tabla de ajuste del autor, permite servir el modelo en Mac mini o MacBook Pro de gama alta para tareas internas de equipo.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye tablas de evaluacion KL por dominio, util para investigadores que quieran reproducir o comparar esquemas GPTQ + RCO.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Proporciona metricas de fidelidad de cuantizacion frente al modelo BF16:

| Metrica | v1 RTN (3.100 bpw) | v2 GPTQ + RCO (3.300 bpw) | Referencia BF16 |
|---|---|---|---|
| KL media (77 docs) | 0,078190 | 0,051463 | 0 |
| KL mediana / p95 / p99 | 0,0091 / 0,3152 / 0,9938 | 0,0061 / 0,2019 / 0,6493 | 0 |
| Concordancia Top-1 | 90,454 % | 91,859 % | 100 % |
| Perplejidad | 3,0757 | 3,0338 | 2,9936 |
| Victorias documentales | no disponible | 77/77 (100 %) | no aplica |
| KL holdout (53 docs) | 0,112536 | 0,076024 | 0 |
| Top-1 holdout | 87,922 % | 90,340 % | 100 % |
| Perplejidad holdout | 5,3024 | 5,2371 | 5,1735 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 17,39 GiB de pesos en Metal RAM mas 0,16 GiB de cache KV en fp16 a 8.192 tokens; el estado de atencion lineal no se contabiliza. Los PLE Int8 ocupan 19,37 GiB en SSD, no en RAM.
- Encaje: cabe en GPUs o sistemas con 24 GB y 36 GB segun la tabla del autor; el caso objetivo es un Mac Apple Silicon de 32 GB (M1, M2, M3, M4).
- GPU recomendadas: Apple Silicon con Metal; el autor menciona un sistema Strix Halo de 128 GB con pool HIP de 107,87 GiB medido, aunque el soporte TensorFold para ROCm, MLX y MPS esta en PRs abiertos y aun no se ha generado ningun token desde esos checkpoints.
- Cabe en GPU de consumo: si, en Mac de 32 GB; no se documenta soporte para RTX 4090 ni otras GPUs NVIDIA en la informacion disponible.
- Despliegue: mlx-lm sobre Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin | 35,04B (MoE) | no disponible | MLX 3-bit (3.300 bpw) | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen/Qwen4-35B-A3B (base) | 35,04B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| v1 RTN del mismo autor | 35,04B (MoE) | no disponible | MLX 3-bit (3.100 bpw) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: la KL media frente a BF16 es 0,051463 y la perplejidad sube de 2,9936 a 3,0338, con un 8,14 % de desacuerdo Top-1.
- El esquema PLE depende de una tabla Int8 en SSD de 19,37 GiB; el rendimiento puede degradarse si el almacenamiento es lento o si el modelo se mueve entre maquinas.
- El soporte TensorFold para ROCm, MLX y MPS esta en PRs abiertos y, segun la propia model card, no se ha generado ningun token desde esos checkpoints; el uso en produccion fuera de mlx-lm no esta validado.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y el modo circuits figura como "pending bake": posible inconsistencia en el empaquetado.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar.
- El modelo base y la propia existencia de Qwen4 no se pueden verificar de forma independiente con los datos aportados; tratese la ficha como documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- mlx-hats: https://github.com/rkcth/mlx-hats
- LLM-Hats: https://huggingface.co/rkcth/LLM-Hats
