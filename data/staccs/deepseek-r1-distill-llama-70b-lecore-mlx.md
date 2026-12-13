# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx

## Resumen

DeepSeek-R1-Distill-Llama-70B-lecore-mlx es una cuantizacion de 3 bits en formato MLX del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-70B, publicada por el usuario staccs. El modelo base es un destilado de razonamiento de DeepSeek (familia R1) sobre la arquitectura Llama de 70.000 millones de parametros, disenado para generar cadenas de razonamiento largas antes de responder. Esta version concreta aplica una mezcla de cuantizacion por capas ("leCore Unicron mix") que asigna 2, 3 o 4 bits a tensores lineales segun el dano medido en perplejidad, con embeddings a 4 bits y lm_head a 6 bits.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un modelo de 70B en un Mac con 36 GB de memoria unificada, algo imposible con los pesos en bf16 (unos 140 GB). Por otro, el autor documenta un proceso de cuantizacion sensible al dano con metricas de perplejidad y resultados de benchmarks en subconjuntos de MMLU y GSM8K, lo que permite evaluar el coste real de la compresion frente a una cuantizacion uniforme de 3 bits.

Conviene senalar que la model card incluye advertencias explicitas sobre el estado del artefacto: el autor retira afirmaciones previas sobre "circuitos" embebidos en los pesos y mantiene una tabla de comprobaciones ("gate") en la que varias filas figuran como pendientes o fallidas. El repositorio debe tratarse, por tanto, como una cuantizacion experimental de un modelo destilado, no como un checkpoint validado de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM, model_type: llama) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija max-kv-size 8192) |
| Tipos de cuantizacion | MLX affine de 3 bits con mezcla por capas (2, 3 y 4 bits en tensores lineales; embeddings 4 bits, lm_head 6 bits, group size 64) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 5 shards, 26,77 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama con 70.000 millones de parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. La destilacion transfiere el comportamiento de generacion de cadenas de pensamiento largas (etiquetas think) a una arquitectura Llama estandar, de modo que el modelo produce razonamiento explicito antes de la respuesta final. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La innovacion de esta publicacion esta en la cuantizacion. El autor cuantiza cada tensor lineal por separado a 2, 3 y 4 bits (MLX affine, group 64 durante la medicion) y mide el dano como divergencia KL entre la distribucion de siguiente token en fp16 y en la version cuantizada, sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 train, 1.022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown). Despues asigna bits de forma codiciosa: parte de 4 bits en todos los tensores y aplica repetidamente la degradacion con menor dano por byte ahorrado hasta encajar en el presupuesto de tamano. El histograma resultante de tensores lineales es: 251 a 2 bits, 205 a 3 bits, 102 a 4 bits y 2 a 16 bits. La conversion se realiza con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento multi-paso mediante cadenas de pensamiento explicitas (etiquetas think), heredadas de la destilacion de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas aritmeticos, evidenciado por los resultados en GSM8K del propio autor.
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU).
- Generacion y comprension de codigo, con perplejidad medida sobre un slice de codigo Python.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes, vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles segun el campo `language` del repositorio.

## Casos de uso

- Razonamiento matematico asistido en local: con un 83,0% estricto en el subconjunto de GSM8K medido, el modelo puede resolver problemas aritmeticos paso a paso en un Mac de 36 GB, util para prototipos de tutoria o verificacion de calculos sin enviar datos a la nube.
- Analisis de codigo y generacion de scripts: la perplejidad de 6,90 sobre codigo Python (frente a 3,85 en bf16) indica que el modelo conserva competencia en codigo pese a la cuantizacion, adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo sobre Apple Silicon.
- Experimentacion con modelos de razonamiento en hardware de consumo: investigadores sin acceso a GPUs de datacenter pueden estudiar el comportamiento de cadenas de pensamiento de un destilado de R1 en un solo equipo, gracias a los 26,77 GB de pesos.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio sirve como caso de estudio reproducible de asignacion de bits por capa guiada por divergencia KL, con perplejidad y benchmarks publicados para comparar contra cuantizaciones uniformes.
- Procesamiento por lotes de texto en ingles offline: tareas de resumen, clasificacion o reescritura que no requieran baja latencia pueden ejecutarse en local con `mlx-lm`, evitando costes de API y manteniendo los datos en el dispositivo.
- Docencia y demostraciones de razonamiento en modelos abiertos: la licencia MIT y el formato MLX facilitan su uso en cursos y talleres sobre modelos de lenguaje y tecnicas de compresion.

## Benchmarks y rendimiento

Resultados publicados por el autor. MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias y GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de mas o menos 2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 69,8% | 83,0% | 86,0% |
| 3-bit affine uniforme, group 64 (simulado) | 25,3% | 0,0% | 0,0% |

Perplejidad sobre pesos enviados, dequantizados a bf16 (WikiText-2 test, 32.704 tokens; codigo Python, 8.176 tokens; secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl | Python ppl |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 8,2625 | 3,8528 |
| Este repositorio (leCore Unicron mix) | 26,77 | 3,033 | 14,1309 | 6,8978 |
| MLX 3-bit uniforme, group 64 | 30,87 | 3,500 | 155,2344 | 11,5845 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 26,77 GB solo para pesos; la model card indica 27,44 GB totales y que no cabe en un equipo de 24 GB.
- Cabe en un Mac con 36 GB de memoria unificada, aunque puede requerir elevar el limite de memoria cableada de la GPU: `sudo sysctl iogpu.wired_limit_mb=30000`.
- Cabe tambien en un equipo con 128 GB (por ejemplo, Strix Halo) segun la tabla del autor.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en este formato MLX; el autor no documenta una variante GGUF.
- Despliegue: `mlx-lm` sobre Apple Silicon. El autor menciona soporte futuro para TensorFold (ROCm, MLX, MPS) mediante pull requests abiertos, sin que se haya generado ningun token desde esos checkpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Este repositorio (leCore mix) | 70,5B | no disponible | MLX 3-bit mixta | 69,8% (subconjunto) | 83,0% strict (subconjunto) | MIT | safetensors MLX |
| DeepSeek-R1-Distill-Llama-70B (base) | 70,5B | no disponible | bf16 | no disponible en esta ficha | no disponible en esta ficha | MIT | safetensors |
| MLX 3-bit uniforme (simulado por el autor) | 70,5B | no disponible | MLX 3-bit group 64 | 25,3% (subconjunto) | 0,0% (subconjunto) | no aplica | safetensors MLX |

No se dispone de datos de benchmarks de otras alternativas de 70B en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- Solo ingles: el campo `language` del repositorio declara unicamente en, por lo que el rendimiento en castellano no esta garantizado ni medido.
- La cuantizacion degrada la calidad: la perplejidad en WikiText-2 pasa de 8,26 (bf16) a 14,13, y en codigo Python de 3,85 a 6,90.
- Los benchmarks son subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de muestreo de 2 a 4 puntos; no deben tomarse como cifras comparables a evaluaciones completas.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente en cadenas de pensamiento largas; no se han publicado evaluaciones de factualidad.
- La model card retira afirmaciones previas sobre circuitos embebidos en los pesos y mantiene comprobaciones pendientes o fallidas (por ejemplo, `forward-reads-circuit` figura como fail y no existe manifiesto de circuitos); el artefacto no esta validado de extremo a extremo por el autor.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; su proposito no esta documentado de forma verificable.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero el autor no ofrece garantias sobre el estado del checkpoint ni sobre el cumplimiento de las condiciones del modelo base.
- Formato MLX exclusivo: no hay GGUF ni safetensors estandar, lo que limita el despliegue a Apple Silicon con `mlx-lm`.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que restringe su uso en pipelines de produccion complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
