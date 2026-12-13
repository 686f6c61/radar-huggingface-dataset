# Raufaser/ThinkingCap-Qwen3.8-27B-hipfire-MQ4L

## Resumen

ThinkingCap-Qwen3.8-27B-hipfire-MQ4L es una cuantizacion del modelo ThinkingCap-Qwen3.8-27B, un fine-tune de Qwen3.8-27B desarrollado por BottleCap AI, publicada por el usuario Raufaser. El modelo base parte de la arquitectura Qwen3.8-27B de Alibaba Cloud, con 27.000 millones de parametros, e incorpora un proceso de ajuste orientado a razonamiento y generacion de texto. Esta version concreta no modifica los pesos en si, sino unicamente su formato numerico: aplica la cuantizacion MQ4-Lloyd propia del motor hipfire.

La relevancia de esta publicacion es fundamentalmente tecnica: introduce el formato MQ4G256V2Lloyd (tipo de cuantizacion 52) de hipfire, que sustituye la rejilla uniforme de 4 bits por un codebook Lloyd-Max de 16 niveles por tensor, manteniendo el mismo ratio de bits. Ademas, incorpora escalas de activacion AWQ derivadas de una matriz de importancia especifica de ThinkingCap. El resultado son ficheros de entre 14,9 y 16,5 GB que solo pueden cargarse con hipfire, no con llama.cpp.

El repositorio incluye tres variantes (tiers) con distinto nivel de precision en capas sensibles: `xt` (lm_head en codec base), `base` (eleva embed y lm_head) y `pro` (eleva tambien `ssm_out`). La licencia es PolyForm Small Business 1.0.0, con permiso adicional para uso personal no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8-27B (no se detalla en la model card; se infiere del modelo base) |
| Parametros totales | 27.000 millones (modelo base ThinkingCap-Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MQ4G256V2Lloyd (tipo 52), 4 bits con codebook Lloyd-Max de 16 niveles y escalas AWQ; tres tiers: xt, base, pro |
| Idiomas soportados | no disponible |
| Licencia | PolyForm Small Business 1.0.0 (con permiso adicional para uso personal no comercial) |
| Formato de pesos | `.mq4l` (formato propietario de hipfire; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ThinkingCap-Qwen3.8-27B. Por el linaje indicado (Qwen3.8-27B → ThinkingCap-Qwen3.8-27B), se trata de un transformer de 27.000 millones de parametros afinado por BottleCap AI. La referencia a `ssm_out` (linear_attn.out_proj) en la descripcion de los tiers sugiere la presencia de capas de atencion lineal con proyecciones de salida especificas, aunque la model card no detalla la composicion exacta de la arquitectura.

El proceso de cuantizacion parte de los safetensors en BF16 del fine-tune, usando la imatrix publicada por mradermacher junto a sus cuantizaciones i1 GGUF. Se aplica cuantizacion AWQ con la opcion `--awq-fix-la-head-order` para remapear las entradas tileadas de las cabezas V de atencion lineal del orden de llama.cpp al orden de Hugging Face. El contenedor MQ4V2 con rotacion FWHT mantiene grupos de 136 bytes, y el codebook Lloyd-Max de 16 niveles por tensor sustituye la rejilla uniforme de 4 bits al mismo ratio de bits. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Razonamiento: el nombre ThinkingCap y la referencia a etiquetas think en el ecosistema del modelo base sugieren capacidad de razonamiento extendido, aunque la model card no lo detalla explicitamente.
- Compatibilidad de formato: los pesos estan en formato MQ4-Lloyd, cargable unicamente con hipfire (build con soporte qt 52).
- No se detallan en la informacion disponible capacidades de codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Despliegue en hardware AMD con hipfire: el modelo esta cuantizado y validado en gfx1100 (RX 7900 XTX, HIP 7.16 / TheRock 10.1), por lo que es adecuado para entornos de inferencia sobre GPUs AMD con el motor hipfire.
- Evaluacion de tecnicas de cuantizacion: los tres tiers permiten comparar el impacto de elevar capas sensibles (embed, lm_head, ssm_out) sobre la fidelidad respecto al profesor, util para investigacion en compresion de modelos.
- Generacion de texto en produccion con restricciones de VRAM: los ficheros de 14,9-16,5 GB permiten ejecutar un modelo de 27.000 millones de parametros en GPUs de consumo con suficiente memoria, siempre que se use hipfire.
- Reproduccion de pipelines de cuantizacion: la model card documenta el comando exacto de `hipfire-quantize`, lo que facilita replicar el proceso con otras imatrices o tiers.
- Investigacion sobre codebooks no uniformes: el formato Lloyd-Max de 16 niveles por tensor es un caso de estudio para comparar frente a rejillas uniformes de 4 bits en terminos de KLD.
- Benchmarking de motores de inferencia: al no ser compatible con llama.cpp, sirve para evaluar el rendimiento de hipfire frente a otros motores en hardware AMD.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion (KLD sobre una porcion WT2 de 24 chunks de 2048 tokens, 24.552 tokens puntuados), comparando MQ4V2 uniforme con AWQ frente a MQ4-Lloyd con AWQ:

| Tier | MQ4V2 uniforme + AWQ | MQ4-Lloyd + AWQ | Reduccion Lloyd |
|---|---:|---:|---:|
| base | 0,042280 | 0,037912 | 10,3% |
| pro | 0,038961 | 0,035965 | 7,7% |
| xt | 0,049629 | 0,044081 | 11,2% |

Estas cifras son comparables entre si, no con las publicadas frente al profesor BF16 en `hipfire-models/qwen3.8-27b`, que usan un profesor distinto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 15 y 17 GB para los pesos segun tier (xt 14,99 GB, base 15,66 GB, pro 16,46 GB), mas overhead de KV cache y contexto.
- GPU validadas: gfx1100 (AMD Radeon RX 7900 XTX) con HIP 7.16 / TheRock 10.1.
- GPU de consumo: cabe en GPUs con 20-24 GB de VRAM (RX 7900 XTX, RTX 3090/4090) para los pesos; el contexto adicional requiere margen.
- Despliegue: exclusivamente mediante hipfire (build con soporte MQ4-Lloyd, qt 52). No compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-hipfire-MQ4L (este) | 27B | no disponible | `.mq4l` (MQ4-Lloyd) | PolyForm Small Business 1.0.0 | hipfire |
| ThinkingCap-Qwen3.8-27B (BF16) | 27B | no disponible | safetensors | PolyForm Small Business 1.0.0 | transformers y otros |
| ThinkingCap-Qwen3.8-27B-i1-GGUF (mradermacher) | 27B | no disponible | GGUF | PolyForm Small Business 1.0.0 | llama.cpp |
| Qwen3.8-27B (base) | 27B | no disponible | safetensors | Apache-2.0 | multiples |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en hipfire; llama.cpp no puede leerlos. Esto limita drasticamente las opciones de despliegue.
- Licencia restrictiva: PolyForm Small Business 1.0.0 permite uso personal no comercial, pero el uso comercial por organizaciones que no califiquen como pequeña empresa requiere licencia separada de BottleCap AI.
- Sin datos de sesgos ni alucinacion: la model card no documenta evaluaciones de sesgo, toxicidad ni tasas de alucinacion.
- Idiomas no declarados: no se especifican los idiomas soportados.
- Contexto no declarado: no se indica la longitud de contexto del modelo base.
- Dependencia de hardware AMD: la validacion se realizo en gfx1100; el rendimiento en otras GPUs (NVIDIA u otras AMD) no esta documentado.
- Sin sidecar MTP: la model card indica que no se incluye sidecar MTP, lo que puede afectar a tecnicas de decodificacion especulativa.
- Calidad medida solo por KLD: las metricas de calidad son de divergencia respecto al profesor, no de rendimiento en tareas downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raufaser/ThinkingCap-Qwen3.8-27B-hipfire-MQ4L
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B/blob/main/LICENSE
- Cuantizaciones i1 GGUF de mradermacher: https://huggingface.co/mradermacher/ThinkingCap-Qwen3.8-27B-i1-GGUF
- Repositorio hipfire: https://github.com/warpfront/hipfire
- PRIOR-ART de hipfire: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
- PR #768 (MQ4-Lloyd): https://github.com/warpfront/hipfire/pull/768
- PR #1029 (ruta gfx1100 Lloyd): https://github.com/warpfront/hipfire/pull/1029
