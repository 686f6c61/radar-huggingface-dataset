# staccs/Qwen3-32B-lecore-19g-mlx

## Resumen

Qwen3-32B-lecore-19g-mlx es una cuantizacion del modelo Qwen/Qwen3-32B realizada por el usuario staccs y publicada bajo el formato MLX (safetensors) para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de 32.762.123.264 parametros orientado a generacion de texto, conversacion y razonamiento. Esta version concreta reduce el peso a unos 18,62 GB de pesos cuantizados, lo que permite su despliegue en equipos con 24 GB de memoria unificada o superior.

La relevancia de esta publicacion es doble. Por un lado, ofrece una ruta practica para ejecutar un modelo de 32B en hardware de consumo Apple con un presupuesto de memoria contenido. Por otro, la model card documenta con detalle el proceso de cuantizacion y sus mediciones, incluyendo un diagnostico honesto de una regresion en GSM8K. El autor advierte que, pese a la etiqueta de 3-bit, el export final es en la practica una cuantizacion uniforme de 4 bits (group 64) con embeddings de 4 bits y lm_head de 6 bits, por lo que la comparacion justa es contra el 4-bit estandar de MLX y no contra el 3-bit.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor. No se dispone de datos de idiomas declarados ni de especificaciones oficiales del modelo base en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, segun modelo base) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `--max-kv-size 8192`) |
| Tipos de cuantizacion | MLX affine 3-bit etiquetado, en la practica uniforme 4-bit (group 64), embeddings 4-bit, lm_head 6-bit |
| Idiomas soportados | en (ingles, declarado en la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 18,62 GB de pesos |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso de 32B parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen y no se incluyen aqui, por lo que se consideran no disponibles en esta ficha. Lo que si documenta el autor es el proceso de cuantizacion aplicado sobre los pesos originales.

El proceso de cuantizacion consistio en medir el dano de cada tensor lineal del decoder de forma aislada a 2, 3 y 4 bits, usando la divergencia KL entre las distribuciones de siguiente token en fp16 y cuantizada sobre una mezcla de calibracion (3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y una sonda estructurada con prosa, codigo, SQL y markdown). La asignacion de bits fue codiciosa, partiendo de 4 bits en todos los tensores y aplicando la degradacion de menor dano por byte ahorrado hasta encajar en el presupuesto. El resultado practico, segun reconoce el autor, es una cuantizacion uniforme de 4 bits (group 64) con embeddings de 4 bits y lm_head de 6 bits, sin mezcla real de precisiones. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-32B.
- Razonamiento en estilo "thinking" largo: el autor observa que el modelo cuantizado razona correctamente pero con respuestas extensas antes de emitir la respuesta final.
- Generacion de codigo: la model card incluye mediciones de perplejidad sobre codigo Python (3,9427 frente a 3,5031 del bf16).
- Matematicas: capacidad presente en el modelo base, aunque con regresion medida en GSM8K en este export (ver seccion de benchmarks).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; el resto no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX y se ejecuta con mlx-lm, lo que permite desplegarlo en Macs con 24 GB o 36 GB de memoria unificada sin GPU dedicada. Adecuado para desarrolladores que quieren probar un 32B en local.
- Prototipado de asistentes conversacionales: la plantilla de chat incluida (`chat_template.jinja`) permite montar un chatbot de uso interno con contexto de hasta 8192 tokens segun el ejemplo de la model card.
- Generacion y revision de codigo en local: la perplejidad sobre codigo Python se mantiene cercana a la del bf16 (3,9427 frente a 3,5031), por lo que sirve para autocompletado y explicacion de codigo en entornos sin conexion.
- Experimentacion con cuantizacion: el repositorio documenta el metodo y las mediciones, lo que lo convierte en un caso de estudio util para quienes investigan tecnicas de cuantizacion post-entrenamiento y su impacto en perplejidad y benchmarks.
- Tareas de prosa y analisis de texto: la perplejidad en WikiText-2 (11,4757 frente a 9,7287 del bf16) indica una degradacion moderada, aceptable para resumen y redaccion asistida donde no se exige precision matematica.
- Evaluacion comparativa de precisiones: sirve como referencia para comparar el 4-bit uniforme de MLX con el 3-bit estandar, dado que la model card aporta numeros de ambos en el mismo protocolo.
- Despliegue en equipos con 128 GB (Strix Halo): la tabla de la model card confirma compatibilidad con 24 GB, 36 GB y 128 GB, lo que permite usarlo en estaciones de trabajo con memoria amplia.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y fueron medidos con lm-eval-harness 0.4.9 sobre los pesos enviados, dequantizados a bf16 en GPU. Son subconjuntos: MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias y GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de aproximadamente ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 85,3% | 27,0% | 34,0% |
| 3-bit affine estandar, group 64 (simulado) | 80,9% | 83,0% | 78,0% |

Perplejidad sobre los pesos enviados (seq 512, dequantizados con `mx.dequantize` en bf16):

| Modelo | Tamano pesos (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| bf16 referencia | - | 16 | 9,7287 | 3,5031 |
| este repo (leCore Unicron mix) | 18,62 | 4,547 | 11,4757 | 3,9427 |
| 3-bit estandar MLX, group 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

Diagnostico de la regresion en GSM8K (primeros 20 problemas):

| Configuracion | strict | flexible |
|---|---|---|
| bf16 | 70% | 80% |
| este export | 25% | 30% |
| este export con MLP en bf16 | 75% | 75% |
| este export con embeddings en bf16 | 25% | 25% |
| este export con lm_head en bf16 | 20% | 15% |

El autor concluye que la deriva proviene de los pesos MLP cuantizados a 4 bits y que el modelo razona correctamente pero en estilo "thinking" largo, superando el limite de 320 tokens antes de escribir la linea `#### answer`. Recomienda usar cuantizaciones estandar o un presupuesto mayor si se necesita matemáticas few-shot en ese formato.

## Requisitos de hardware

- VRAM/memoria estimada: 18,62 GB de pesos; el autor indica un total de 19,35 GiB incluyendo overhead. Encaja en equipos de 24 GB, 36 GB y 128 GB segun la tabla de la model card.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series). El autor menciona soporte futuro para ROCm y MPS via TensorFold, pero aclara que los loaders estan en PRs abiertos y que aun no se ha generado ningun token desde esos checkpoints.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No se confirma compatibilidad con GPUs NVIDIA consumer en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3-32B-lecore-19g-mlx (este repo) | 32,76B | no disponible | 85,3% (subconjunto) | 27,0% strict | apache-2.0 | MLX safetensors |
| Qwen/Qwen3-32B (bf16 base) | 32,76B | no disponible | no disponible en esta ficha | 70% strict (20 problemas) | apache-2.0 | safetensors |
| 3-bit estandar MLX group 64 | 32,76B | no disponible | 80,9% (subconjunto) | 83,0% strict | apache-2.0 | MLX safetensors |

La comparativa se limita a las variantes documentadas en la model card, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion severa en GSM8K: 27,0% strict frente al 70% del bf16 en el diagnostico de 20 problemas, atribuida a los pesos MLP a 4 bits. No recomendado para matemáticas few-shot en formato corto.
- Etiqueta de cuantizacion enganosa: el repositorio se anuncia como 3-bit, pero el autor reconoce que el export es uniforme 4-bit (group 64) con lm_head a 6 bits. La comparacion justa es contra el 4-bit estandar de MLX.
- Estado "open bake": la model card indica que el circuito no esta probado en los pesos de este commit y que el repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra. Conviene tratar el artefacto con cautela.
- Soporte limitado de plataformas: solo confirmado en mlx-lm sobre Apple Silicon. ROCm y MPS estan en PRs abiertos y sin validacion de generacion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta medido.
- Riesgo de alucinacion: inherente al modelo base; no se aportan mediciones especificas de fidelidad factual en la informacion disponible.
- Sesgos: no documentados en la model card.
- Uso comercial: la licencia apache-2.0 lo permite, pero el autor no ofrece garantias sobre la calidad del export cuantizado.
- Perplejidad no lo cuenta todo: el propio autor advierte que la perplejidad de contexto corto no predice el rendimiento en todas las tareas y recomienda validar las salidas en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6

Nota: los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas y no guardan relacion con este modelo; se descartan por no ser relevantes.
