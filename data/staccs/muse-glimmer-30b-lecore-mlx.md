# staccs/Muse-Glimmer-30B-lecore-mlx

## Resumen

Muse-Glimmer-30B-lecore-mlx es una cuantizacion mixta en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por el usuario staccs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos con precision mixta pensada para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base conserva su licencia Apache 2.0 y la cuantizacion no implica reentrenamiento alguno.

La innovacion principal de esta build es el metodo de asignacion de bits por tensor, denominado leCore Unicron `requantize`. En lugar de aplicar una cuantizacion uniforme, cada tensor lineal del decoder se mide de forma individual a 2, 3 y 4 bits y se le asigna la precision que minimiza el dano (KL entre la distribucion fp16 y la cuantizada) por byte ahorrado. El resultado es una mezcla con histograma de 416 tensores lineales a 4 bits, embeddings a 4 bits y lm_head a 6 bits, con grupo de 64.

El modelo cuenta con 27.854.780.928 parametros reales segun los safetensors, un tamano de repositorio de 19,1 GB y un peso efectivo de aproximadamente 16,01 GB. Es relevante para desarrolladores que quieran ejecutar un modelo de casi 28B parametros en equipos Apple Silicon de gama alta con perdida de calidad medida y documentada frente a alternativas de cuantizacion uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base Muse-Glimmer-30B); export MLX con cuantizacion mixta por tensor |
| Parametros totales | 27.854.780.928 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso emplea `--max-kv-size 8192` |
| Tipos de cuantizacion | MLX affine de precision mixta: 4 bits en tensores lineales (416 tensores), embeddings a 4 bits, lm_head a 6 bits, grupo de 64; bpw efectivo 4,597 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards: 5,31 GB + 5,37 GB + 5,33 GB), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de aproximadamente 27,85B parametros. Esta build no reentrena ni modifica los pesos base: se trata exclusivamente de una cuantizacion post-entrenamiento. El proceso de seleccion de bits se realizo midiendo cada tensor lineal del decoder de forma aislada con cuantizacion affine MLX (grupo 64) a 2, 3 y 4 bits, y evaluando el dano como divergencia KL entre la distribucion fp16 y la cuantizada en la prediccion del siguiente token. El conjunto de calibracion combino 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de codigo Python y una sonda estructurada de prosa, codigo, SQL y markdown.

La asignacion de bits fue codiciosa: se parte de 4 bits en todos los tensores y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta ajustar el presupuesto de tamano. La conversion final se realizo con `mlx_lm.convert` y un `quant_predicate` por capa. La model card menciona ademas circuitos Qwencoin con SHA-256 y QWork/1, y circuitos Leanify/1 en Lean 4 embebidos como shards adicionales (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`), que son artefactos de verificacion y no forman parte de los pesos del modelo en si. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y resolucion de problemas matematicos: la model card reporta 96,0% en GSM8K strict sobre un subconjunto de 100 problemas.
- Conocimiento general y respuesta a preguntas de opcion multiple: 81,8% en MMLU 5-shot sobre 10 preguntas por asignatura.
- Generacion de codigo: se midio perplejidad sobre un slice de codigo Python (3,4615 frente a 3,2983 del bf16 de referencia).
- Esta exportacion MLX es solo texto: no incluye torre de vision, ya que el port de Muse-Glimmer en mlx-lm no la incorpora. El repo GGUF companero incluye un proyector `mmproj` f16 para entrada de imagen en llama.cpp, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles.

## Casos de uso

- Ejecucion local en Apple Silicon: el peso de 16,01 GB permite cargar el modelo en Macs con 36 GB de memoria unificada, elevando el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`), lo que habilita prototipado sin GPU dedicada.
- Razonamiento matematico en local: con 96,0% en GSM8K sobre el subconjunto evaluado, es adecuado para resolver problemas aritmeticos de varios pasos en entornos sin conexion.
- Asistencia de codigo en el editor: la perplejidad medida sobre codigo Python (3,4615) indica que mantiene competencia en generacion de codigo, integrable en flujos de autocompletado locales.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta el metodo leCore Unicron con mediciones de perplejidad y benchmarks, por lo que sirve como referencia reproducible para comparar estrategias de precision mixta.
- Despliegue con API compatible con OpenAI: la model card indica que puede servirse con `vllm serve` sobre los safetensors, lo que permite montar un endpoint `/v1` en infraestructura propia.
- Verificacion de integridad de pesos: los circuitos Qwencoin y Leanify permiten comprobar con `uvx qwencoin doctor` que los pesos no han sido alterados, util en pipelines de distribucion de modelos.
- Chat conversacional en ingles de proposito general: con MMLU de 81,8% en el subconjunto evaluado, cubre tareas de asistencia y respuesta a preguntas en ingles.

## Benchmarks y rendimiento

Resultados medidos sobre los pesos enviados, dequantizados a bf16 en GPU (perplejidad con secuencia 512):

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 8,2001 | 3,2983 |
| Este repo (leCore Unicron mix) | 16,01 | 4,597 | 8,4699 | 3,4615 |
| MLX 3-bit estandar, grupo 64 | 12,19 | 3,500 | 9,8255 | 4,1635 |

Benchmarks con lm-eval-harness 0.4.9 (subconjuntos: MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 81,8% | 96,0% | 96,0% |
| 3-bit affine estandar, grupo 64 (simulado) | 78,6% | 90,0% | 90,0% |

La model card advierte que son subconjuntos y que cabe esperar un ruido de muestreo de aproximadamente ±2-4 puntos. No se ejecutaron otros benchmarks de tareas downstream.

## Requisitos de hardware

- VRAM/RAM estimada: 16,01 GB de pesos; la model card indica un minimo de 21 GB de RAM/VRAM para el formato safetensors (footprint base de 14,91 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada; en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (36 GB o mas de memoria unificada). No se documenta soporte CUDA nativo para esta build MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `vllm serve` sobre los safetensors, `uvx qwencoin run` con API compatible con OpenAI, y el repo GGUF companero para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-lecore-mlx (este repo) | 27,85B | no disponible | MMLU 81,8%; GSM8K 96,0%; WikiText-2 ppl 8,4699 | Apache 2.0 | MLX, safetensors |
| Muse-Glimmer-30B-lecore-GGUF | mismo base | no disponible | no disponible | Apache 2.0 | GGUF, 36,63 GB |
| MLX 3-bit estandar del mismo base | 27,85B | no disponible | MMLU 78,6%; GSM8K 90,0%; WikiText-2 ppl 9,8255 | Apache 2.0 | MLX, 12,19 GB |
| Muse-Glimmer-30B bf16 (base) | 27,85B | no disponible | WikiText-2 ppl 8,2001; Python ppl 3,2983 | Apache 2.0 | safetensors |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma `en`; el rendimiento en castellano no esta medido ni garantizado.
- Exportacion sin vision: esta build MLX es solo texto porque el port de Muse-Glimmer en mlx-lm carece de torre de vision.
- Perdida de calidad por cuantizacion: la perplejidad en WikiText-2 sube de 8,2001 (bf16) a 8,4699, y la de codigo Python de 3,2983 a 3,4615. La model card advierte que la perplejidad de contexto corto no captura toda la calidad.
- Benchmarks sobre subconjuntos: MMLU y GSM8K se evaluaron sobre muestras reducidas, con ruido estimado de ±2-4 puntos; no deben tratarse como cifras comparables a evaluaciones completas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y no hay evaluaciones de veracidad.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- Licencia: Apache 2.0 en el modelo base, lo que permite uso comercial, pero solo se realizo cuantizacion, sin reentrenamiento; conviene revisar los terminos del modelo base.
- Artefactos adicionales: los circuitos Qwencoin y Leanify son shards de verificacion; su presencia no implica capacidades adicionales del modelo y conviene tratarlos con cautela.
- Contexto: la longitud de contexto del modelo base no se especifica en la informacion proporcionada; el ejemplo de uso fija `--max-kv-size 8192`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repo GGUF companero: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-GGUF
- Chat web (aichat.fyi): https://aichat.fyi/?model=staccs/Muse-Glimmer-30B-lecore-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Muse-Glimmer-30B-lecore-mlx
- Script de ejecucion: https://aichat.fyi/run.sh
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify/1: https://huggingface.co/staccs/leanif (enlace truncado en la informacion disponible)
