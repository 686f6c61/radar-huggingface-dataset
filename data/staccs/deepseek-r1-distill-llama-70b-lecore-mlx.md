# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx

## Resumen
`staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx` es una cuantizacion en 3 bits en formato MLX del modelo `deepseek-ai/DeepSeek-R1-Distill-Llama-70B`, publicada por el usuario `staccs` bajo licencia MIT. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Llama-3.3-70B (transformer denso de 70.000 millones de parametros), orientado a generacion de texto con capacidades de razonamiento en cadena, codigo y matematicas.

La relevancia de esta variante concreta es que aplica una cuantizacion mixta no uniforme (denominada "lecore" o "Unicron mix") con asignacion greedy de bits por capa segun el dano medido en perplejidad, en lugar de una cuantizacion 3-bit uniforme. Segun la model card, el resultado pesa 26,77 GB frente a los 30,87 GB de una cuantizacion MLX 3-bit estandar, con una perplejidad en WikiText-2 de 14,13 frente a 155,23 de la cuantizacion uniforme.

El repositorio esta marcado como "open bake" y la propia model card indica que varias verificaciones (carga con el loader estandar, trazabilidad SHA-256, Leanify, invariantes de nodo) estan pendientes o fallidas, por lo que debe tratarse como un artefacto experimental y no como un checkpoint validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (LlamaForCausalLM), cuantizado en MLX |
| Parametros totales | 70.000 millones (modelo base DeepSeek-R1-Distill-Llama-70B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `--max-kv-size 8192`) |
| Tipos de cuantizacion | MLX 3-bit affine mixta (histograma de tensores lineales: 2 bits en 251, 3 bits en 205, 4 bits en 102, 16 bits en 2); embeddings 4-bit, lm_head 6-bit, group size 64 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (5 shards, 26,77 GB totales; 24,94 GiB de pesos) |

## Arquitectura y entrenamiento
El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre Llama-3.3-70B, una arquitectura transformer densa con atencion causal estandar. DeepSeek-R1-Distill-Llama-70B se entreno mediante destilacion supervisada de trazas de razonamiento generadas por DeepSeek-R1, lo que le confiere capacidad de producir cadenas de pensamiento antes de la respuesta final (etiquetas think en el modelo base). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante concreta es el esquema de cuantizacion. Cada tensor lineal del decoder se cuantizo de forma aislada a 2, 3 y 4 bits (MLX affine, group size 64) y se midio el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion (3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y sondas estructuradas de prosa, codigo, SQL y markdown). Los bits se asignaron de forma greedy: se parte de 4 bits en todas las capas y se aplica repetidamente la degradacion con menor dano por byte ahorrado hasta ajustar el presupuesto de tamano. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades
- Generacion de texto en ingles con modo conversacional (pipeline `text-generation`, plantilla de chat incluida en `chat_template.jinja`).
- Razonamiento en cadena de pensamiento heredado del destilado de DeepSeek-R1 (etiquetas think).
- Resolucion de problemas matematicos y tareas de codigo (segun los resultados parciales de GSM8K y perplejidad en codigo Python reportados en la model card).
- Inferencia local en Apple Silicon mediante MLX (`mlx-lm`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo `language: en`.

## Casos de uso
- Razonamiento matematico asistido en local: el modelo puede resolver problemas de aritmetica y algebra paso a paso generando cadenas de pensamiento; es adecuado para entornos con requisitos de privacidad donde no se puede enviar el problema a una API externa, aprovechando que el checkpoint cabe en un Mac de 36 GB o mas.
- Asistencia a la programacion en Python: los datos de perplejidad en codigo Python (6,90 frente a 3,85 en bf16) indican que conserva capacidad de modelado de codigo; puede usarse para autocompletado y explicacion de fragmentos en un IDE local.
- Prototipado de investigacion sobre cuantizacion: este repositorio sirve como referencia reproducible de un esquema de asignacion greedy de bits por capa con metricas de dano KL; util para investigadores que estudien tecnicas de compresion de modelos.
- Evaluacion comparativa de cuantizaciones en Apple Silicon: permite contrastar el esquema lecore frente a la cuantizacion MLX 3-bit uniforme en tareas de perplejidad y generacion, usando el mismo runtime `mlx-lm`.
- Generacion de texto offline en estaciones de trabajo Mac: con 26,77 GB de pesos puede ejecutarse en un Mac con 36 GB de memoria unificada (ajustando `iogpu.wired_limit_mb`), lo que permite demos y prototipos sin GPU dedicada.
- Banco de pruebas de pipelines de evaluacion: los scripts de lm-eval-harness documentados (MMLU 5-shot y GSM8K 5-shot sobre subconjuntos) pueden reutilizarse para validar el impacto de la cuantizacion en tareas downstream.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card del repositorio y se midieron sobre los pesos enviados, dequantizados a bf16 en GPU.

Perplejidad (secuencia 512, WikiText-2 test de 32704 tokens y codigo Python de 8176 tokens):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl | Python ppl |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 8,2625 | 3,8528 |
| Este repo (leCore Unicron mix) | 26,77 | 3,033 | 14,1309 | 6,8978 |
| MLX 3-bit estandar, group 64 | 30,87 | 3,500 | 155,2344 | 11,5845 |

Benchmarks con lm-eval-harness 0.4.9 (MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 69,8 % | 83,0 % | 86,0 % |
| MLX 3-bit affine group 64 (simulado) | 25,3 % | 0,0 % | 0,0 % |

La model card advierte que estos resultados son sobre subconjuntos y que cabe esperar un ruido de muestreo de aproximadamente ±2 a ±4 puntos. No se ejecutaron benchmarks downstream adicionales.

## Requisitos de hardware
- VRAM o memoria unificada: los pesos ocupan 26,77 GB; la model card indica un total de 27,44 GiB incluyendo overhead, y clasifica el checkpoint como no apto para 24 GB, apto para 36 GB y para 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con al menos 36 GB de memoria unificada (por ejemplo, Mac con chip M-series de 36 GB o superior). En la tabla de la model card se menciona tambien Strix Halo de 128 GB como plataforma objetivo.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) segun la propia tabla del repositorio. No hay datos para A100 o H100 en la informacion proporcionada.
- Opciones de despliegue: `mlx-lm` en Apple Silicon (comando `mlx_lm.generate` documentado). El soporte de TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun la model card, todavia no se ha generado ningun token desde esos loaders.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste del sistema: en un Mac de 36 GB puede ser necesario elevar el limite de memoria wired de la GPU, por ejemplo `sudo sysctl iogpu.wired_limit_mb=30000`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | WikiText-2 ppl | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx | 70B | MLX 3-bit mixta (2/3/4 bits) | 26,77 GB | 14,13 | 69,8 % | MIT | Hugging Face (MLX) |
| MLX 3-bit uniforme del mismo base | 70B | MLX 3-bit affine group 64 | 30,87 GB | 155,23 | 25,3 % (simulado) | MIT | Conversion estandar con `mlx_lm.convert` |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (bf16) | 70B | bf16 | no disponible | 8,26 | no disponible | MIT | Hugging Face oficial |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de 70B. El checkpoint bf16 de referencia es el mas preciso en perplejidad pero requiere aproximadamente 140 GB en bf16, muy por encima de las plataformas objetivo de esta cuantizacion.

## Limitaciones y advertencias
- Estado experimental: la model card etiqueta el repositorio como "open bake" con la puerta de validacion en estado pendiente o fallido en varias filas (`stock-loader` pending, `base-identity` pending, `forward-reads-circuit` fail, `sha256-trace` pending, `leanify-trace` pending, `node-invariant` pending). La propia card retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos.
- Sin validacion de carga completa: no consta que se haya ejecutado una carga completa con `from_pretrained` del loader estandar (no existe `STOCK-LOAD.json`).
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas; la cuantizacion agresiva a 2 y 3 bits en 456 de los 560 tensores lineales puede ampliar este riesgo.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada; el ejemplo usa `--max-kv-size 8192`, que es un limite de cache KV, no necesariamente el contexto nativo.
- Ruido en benchmarks: los resultados de MMLU y GSM8K son sobre subconjuntos (10 preguntas por asignatura y 100 problemas) con ±2 a ±4 puntos de ruido de muestreo.
- Compatibilidad de plataforma: solo MLX en Apple Silicon esta documentado como funcional; los loaders para ROCm y MPS estan en PRs abiertos sin generacion de tokens verificada.
- Licencia MIT: permite uso comercial, pero el estado de validacion del checkpoint desaconseja su uso en produccion sin evaluacion propia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces presentes en la model card (sitio del autor, ajenos al modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas homonimo (boardgamegeek.com, sticcy.cc, amazon.com) y no guardan relacion con este modelo.
