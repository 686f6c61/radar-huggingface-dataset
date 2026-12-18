# staccs/Muse-Glimmer-30B-lecore-mlx

## Resumen

`staccs/Muse-Glimmer-30B-lecore-mlx` es una cuantizacion de 3 bits en formato MLX del modelo base `meta-models/Muse-Glimmer-30B`, publicada por el usuario `staccs` bajo licencia Apache 2.0. No es un modelo nuevo: es un checkpoint derivado (un "open bake" segun la propia model card) que redistribuye los pesos del modelo original con una mezcla de precisiones por capa elegida de forma automatica para minimizar la perdida de calidad por byte ahorrado. El repositorio ocupa 19,1 GB y los pesos cuantizados suman 14,91 GiB repartidos en tres ficheros safetensors.

El modelo esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm`. La model card reporta mediciones de perplejidad y benchmarks propios (MMLU, GSM8K) sobre los pesos publicados, asi como una comparativa frente a una cuantizacion estandar de 3 bits con grupo 64. El autor advierte explicitamente de que las afirmaciones de la tarjeta anterior sobre circuitos embebidos, SHA-256, QWork/1 o Leanify/1 se retiran para este commit y que la puerta de validacion (`Gate`) tiene la mayoria de filas en estado pendiente o fallido.

La relevancia practica es limitada pero concreta: permite ejecutar un modelo de 30.000 millones de parametros en equipos con 24 GB o 36 GB de memoria unificada, a costa de una degradacion medible pero acotada en perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `MuseGlimmerForConditionalGeneration` segun la model card); detalles internos no disponibles |
| Parametros totales | 30B nominales segun el nombre del modelo base; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `--max-kv-size 8192`) |
| Tipos de cuantizacion | MLX affine 3-bit y 4-bit, grupo 64; histograma de tensores lineales: 416 tensores a 4 bits, 0 a 2, 3, 8 o 16 bits; embeddings 4-bit; `lm_head` 6-bit |
| Idiomas soportados | ingles (`en` en los tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tres ficheros de ~5,3 GB cada uno |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: cuantiza el checkpoint `meta-models/Muse-Glimmer-30B`. La arquitectura corresponde a un transformer decoder-only identificado en la model card como `MuseGlimmerForConditionalGeneration`, pero no se publican capas, dimensiones, numero de cabezas ni datos de preentrenamiento del modelo base. Tampoco se documenta si el modelo original paso por RLHF, DPO u otro tipo de ajuste.

La innovacion tecnica del repositorio es el procedimiento de asignacion de bits. Cada tensor lineal del decoder se cuantizo por separado (MLX affine, grupo 64 durante la medicion) a 2, 3 y 4 bits, y el dano se midio como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de codigo Python y una sonda estructurada con prosa, codigo, SQL y Markdown. Despues se asignaron bits de forma voraz: partir de 4 bits en todo y aplicar repetidamente la degradacion con menor dano por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion final se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El resultado es una mezcla heterogenea con embeddings a 4 bits y `lm_head` a 6 bits, con un coste medio de 4,597 bits por peso.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y conocimiento general evaluados con MMLU 5-shot en subconjunto.
- Razonamiento matematico evaluado con GSM8K 5-shot en subconjunto.
- Generacion de codigo Python, con perplejidad medida sobre un slice distinto de codigo fuente.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento, vision, audio ni otras modalidades.
- Capacidad multilingue no documentada: los tags solo declaran ingles.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 15,01 GiB en disco y el autor indica que funciona en equipos de 24 GB, 36 GB y 128 GB Strix Halo; es adecuado para prototipado y uso personal en Apple Silicon con `mlx-lm`.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica perplejidad de WikiText-2 y de codigo Python frente a una cuantizacion estandar de 3 bits, lo que permite usarlo como referencia para medir el coste real de mezclas de bits por capa.
- Experimentos de investigacion sobre asignacion de precision por capa: el metodo de seleccion voraz con KL por byte ahorrado es reproducible y sirve como linea base para probar otras heuristicas.
- Generacion de codigo asistida en local: la perplejidad de codigo Python (3,4615 frente a 3,2983 en bf16) sugiere una degradacion moderada, adecuada para autocompletado o generacion de scripts en entornos sin GPU dedicada.
- Razonamiento matematico de uso general: el 96,0% en GSM8K 5-shot sobre 100 problemas permite usarlo para problemas aritmeticos de nivel escolar en un portatil Apple.
- Pruebas de integracion de `mlx-lm`: el ejemplo de la model card (`mlx_lm.generate --model ... --max-tokens 256 --max-kv-size 8192`) sirve como caso de prueba de pipelines de inferencia en MLX.
- Ajuste de limites de memoria en macOS: el repositorio documenta que en un Mac de 36 GB puede ser necesario subir `iogpu.wired_limit_mb` a 30000, lo que lo convierte en un caso practico de configuracion de memoria unificada.

## Benchmarks y rendimiento

Perplejidad sobre pesos publicados (secuencia 512, tensores MLX desquantizados y ejecutados en bf16 sobre GPU):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---:|---:|---:|---:|
| Referencia bf16 | no disponible | 16 | 8,2001 | 3,2983 |
| Este repo (mezcla leCore) | 16,01 | 4,597 | 8,4699 | 3,4615 |
| MLX 3-bit estandar, grupo 64 | 12,19 | 3,500 | 9,8255 | 4,1635 |

Benchmarks con `lm-eval-harness` 0.4.9 sobre los pesos publicados desquantizados a bf16:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---:|---:|---:|
| Mezcla leCore (este repo) | 81,8% | 96,0% | 96,0% |
| 3-bit affine estandar, grupo 64 (simulado) | 78,6% | 90,0% | 90,0% |

Advertencias del autor: MMLU se calculo sobre las primeras 10 preguntas de cada una de las 57 asignaturas y GSM8K sobre los primeros 100 problemas de test, por lo que el ruido de muestreo es de aproximadamente ±2 a ±4 puntos. No se ejecutaron benchmarks de tareas downstream.

## Requisitos de hardware

- VRAM equivalente: 15,01 GiB totales para los pesos en 3-bit (14,91 GiB de pesos mas metadatos); el autor confirma que cabe en 24 GB, 36 GB y 128 GB Strix Halo.
- GPU recomendadas: Apple Silicon con memoria unificada; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada. En un Mac de 36 GB puede requerirse `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: `mlx-lm` en Apple Silicon. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos (#4, #5, #6) y, segun la model card, todavia no se ha generado ningun token desde esos checkpoints. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU 5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer-30B leCore MLX 3-bit) | 30B nominales | no disponible | 81,8% | Apache 2.0 | Hugging Face, formato MLX |
| MLX 3-bit estandar grupo 64 (simulado) | 30B nominales | no disponible | 78,6% | Apache 2.0 | derivado del mismo base |
| `meta-models/Muse-Glimmer-30B` (bf16) | 30B nominales | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La model card retira explicitamente las afirmaciones de la tarjeta anterior sobre circuitos embebidos, SHA-256, QWork/1 y Leanify/1; no deben darse por validas.
- La puerta de validacion (`Gate`) tiene las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` en estado pendiente, y `forward-reads-circuit` en estado fallido, con el motivo de que el checkpoint preparado no tiene mapa de pesos.
- Existe un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; su proposito no esta documentado.
- La cuantizacion introduce degradacion medible: la perplejidad en WikiText-2 sube de 8,2001 (bf16) a 8,4699, y en codigo Python de 3,2983 a 3,4615.
- Los benchmarks publicados usan subconjuntos pequenos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), con ruido estimado de ±2 a ±4 puntos.
- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta documentado.
- El modelo base no publica datos de entrenamiento, sesgos conocidos ni riesgos de alucinacion; no hay informacion al respecto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de los pesos cuantizados.
- No se ha ejecutado ningun benchmark de tareas downstream; la perplejidad de contexto corto no predice el comportamiento en casos de uso reales.
- El soporte en ROCm y MPS depende de PRs abiertos y no verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor: https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
