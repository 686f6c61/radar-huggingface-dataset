# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx

## Resumen

`staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx` es una cuantizacion de 3 bits en formato MLX del modelo `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, publicada por el usuario staccs. El modelo base es un transformer de 49B parametros de la familia Nemotron de NVIDIA, disenado para generacion de texto conversacional en ingles. Esta version concreta aplica una receta de cuantizacion mixta denominada "leCore Unicron mix" que asigna bits por capa segun el dano medido en perplejidad, con el objetivo de reducir el peso a 19,49 GB manteniendo la calidad lo mas cerca posible de la referencia bf16.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un modelo de 49B en hardware Apple Silicon con 24-36 GB de memoria unificada, algo inviable en bf16. Por otro, la model card documenta de forma inusualmente transparente el proceso de cuantizacion (medicion de KL por tensor, asignacion greedy de bits) y los resultados de perplejidad comparados con recetas estandar de MLX. No obstante, la propia card reconoce que el repositorio esta en estado "open bake" con varios controles de calidad en estado `fail` o `pending`, y que no se han ejecutado benchmarks de tareas downstream mas alla de un subconjunto de MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron NAS (transformer con arquitectura neural architecture search), codigo custom (`modeling_decilm.py`, `DeciLMForCausalLM`) |
| Parametros totales | 49B (segun nombre del modelo base; no verificado en este repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 3-bit affine, grupo 64, receta mixta leCore (histograma de tensores lineales: 2-bit: 149, 3-bit: 226, 4-bit: 59, 8-bit: 2); embeddings 4-bit, lm_head 6-bit |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (heredada del modelo base; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors MLX (4 shards, 19,49 GB totales; 18,16 GiB segun la tabla de la card) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Nemotron NAS (neural architecture search) de NVIDIA, implementada en codigo custom (`modeling_decilm.py`, clase `DeciLMForCausalLM`). La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponderian a la card de `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, no incluida en la informacion proporcionada.

La innovacion tecnica de este repositorio es el proceso de cuantizacion. Cada tensor lineal del decoder se cuantizo de forma aislada con MLX affine (grupo 64) a 2, 3 y 4 bits, midiendo el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion (3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y una sonda estructurada de prosa, codigo, SQL y markdown). Los bits se asignaron de forma greedy: partiendo de 4 bits en todas las capas, se aplicaba repetidamente la degradacion con menor dano por byte ahorrado hasta ajustar el presupuesto de tamano. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general: MMLU 5-shot de 72,1% sobre un subconjunto de 10 preguntas por asignatura (57 asignaturas).
- Generacion de codigo: la perplejidad en codigo Python medida (7,82 frente a 5,07 en bf16) sugiere capacidad funcional, aunque no se han publicado benchmarks de codigo como HumanEval.
- Matematicas: no se han publicado resultados de GSM8K para esta cuantizacion (las columnas strict y flexible aparecen vacias en la card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple Silicon: desarrolladores con Mac de 24-36 GB de memoria unificada pueden ejecutar un modelo de 49B cuantizado a ~19,5 GB usando `mlx-lm`, algo imposible en bf16. Es adecuado para experimentar con modelos de gran escala sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta el metodo leCore con mediciones de KL y perplejidad, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan recetas de cuantizacion mixta frente a recetas estandar (`mixed_2_6`, 3-bit uniforme).
- Generacion de texto en ingles de proposito general: con MMLU de 72,1% en subconjunto, el modelo es util para tareas de comprension y generacion en ingles donde no se requiera precision de nivel frontera.
- Asistencia de codigo en local: la perplejidad en Python de 7,82 (frente a 30,73 de la receta 3-bit uniforme) indica que la receta preserva mejor el comportamiento en codigo que una cuantizacion 3-bit ingenua, lo que lo hace apto para autocompletado o generacion de scripts en entornos sin conexion.
- Investigacion sobre cuantizacion por capa: el histograma de bits y el metodo de asignacion greedy sirven como referencia para disenar recetas propias con `mlx_lm.convert` y `quant_predicate`.
- Experimentacion con arquitecturas NAS: al ser un modelo Nemotron NAS con codigo custom, puede interesar a quienes estudian arquitecturas generadas por busqueda neuronal y su comportamiento tras cuantizacion agresiva.

## Benchmarks y rendimiento

Perplejidad medida sobre los pesos exactos del repositorio (tensores MLX dequantizados con `mx.dequantize`, ejecutados en bf16 en GPU; secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| bf16 referencia | – | 16 | 13,0182 | 5,0725 |
| Este repo (leCore Unicron mix) | 19,49 | 3,127 | 37,3530 | 7,8224 |
| MLX 3-bit estandar, grupo 64 | 21,82 | 3,500 | 40,7840 | 30,7323 |
| Receta MLX `mixed_2_6` estandar | 19,72 | 3,164 | 95,8463 | 14,1513 |

Benchmarks con lm-eval-harness 0.4.9 (pesos dequantizados a bf16 en GPU):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1% | – | – |

Notas de la card: MMLU se evaluo sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Al ser subconjuntos, la card advierte de un ruido de muestreo de aproximadamente ±2-4 puntos. No se ejecutaron benchmarks de tareas downstream adicionales.

## Requisitos de hardware

- VRAM/memoria estimada: 19,49 GB de pesos (18,16 GiB segun la tabla de la card). La card indica que cabe en 24 GB, 36 GB y 128 GB Strix Halo.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (la card menciona explicitamente Mac de 36 GB, con la advertencia de elevar `sudo sysctl iogpu.wired_limit_mb=30000`). No se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple Silicon de 24 GB o mas; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `mlx-lm` en Apple Silicon (unico loader confirmado como funcional). La card menciona TensorFold (ROCm, MLX, MPS) como "coming" con PRs abiertos y sin tokens generados aun. El loader estandar de `transformers` falla porque `DeciLMForCausalLM` no existe en transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Comando de uso documentado: `mlx_lm.generate --model staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx --prompt "Hello" --max-tokens 256 --max-kv-size 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (leCore mix, 3-bit MLX) | 49B (base) | no disponible | MMLU 72,1% (subconjunto); ppl WikiText-2 37,35 | other | Hugging Face, MLX |
| MLX 3-bit estandar del mismo base | 49B (base) | no disponible | ppl WikiText-2 40,78; ppl Python 30,73 | other | Hugging Face, MLX |
| MLX `mixed_2_6` del mismo base | 49B (base) | no disponible | ppl WikiText-2 95,85; ppl Python 14,15 | other | Hugging Face, MLX |
| `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` (bf16) | 49B | no disponible | ppl WikiText-2 13,02; ppl Python 5,07 | other | Hugging Face |

No se dispone de datos de benchmarks de tareas downstream para los modelos comparados, por lo que la comparativa se limita a perplejidad y MMLU parcial.

## Limitaciones y advertencias

- Estado "open bake": la propia model card declara que el repositorio no esta validado. El control `stock-loader` falla (`DeciLMForCausalLM` no existe en transformers), `forward-reads-circuit` falla, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan en `pending`. La card retira explicitamente afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1.
- Calidad degradada frente a bf16: la perplejidad en WikiText-2 pasa de 13,02 a 37,35 (casi 3x) y la de Python de 5,07 a 7,82. La cuantizacion a 3,127 bpw tiene un coste medible.
- Ruido en benchmarks: el MMLU de 72,1% se midio sobre subconjuntos (10 preguntas por asignatura), con ±2-4 puntos de ruido de muestreo segun la card. No hay GSM8K ni benchmarks de codigo.
- Solo ingles: el campo de idioma es `en`; no hay soporte multilingue documentado.
- Licencia "other": las condiciones exactas no estan detalladas en la informacion proporcionada; hay que consultar la licencia del modelo base antes de uso comercial.
- Compatibilidad limitada: solo `mlx-lm` en Apple Silicon esta confirmado como funcional; los loaders de TensorFold estan en PRs abiertos sin generacion de tokens verificada.
- Archivo huerfano: el repo incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, segun la card.
- Riesgo de alucinacion: no hay datos especificos en la informacion proporcionada; aplican los riesgos habituales de un modelo de 49B cuantizado a baja precision.
- La card advierte que la perplejidad de contexto corto no captura toda la calidad; recomienda verificar las salidas en el caso de uso propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la card (no relacionado con el modelo): https://fullstacc.fun
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas de mesa, sin relacion con este modelo.
