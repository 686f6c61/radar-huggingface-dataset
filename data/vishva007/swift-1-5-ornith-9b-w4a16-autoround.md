# Vishva007/Swift-1.5-Ornith-9B-W4A16-AutoRound

## Resumen

Swift-1.5-Ornith-9B-W4A16-AutoRound es una version cuantizada a 4 bits del modelo multimodal ukisai/Swift-1.5-Ornith-9B, publicada por el usuario Vishva007 como parte de una coleccion de variantes W4A16. El modelo base es un derivado "reasoning-efficient" de ornith-ai/Ornith-1.5-9B, desarrollado por UkisAI, que reduce el consumo de tokens de razonamiento en aproximadamente un 33,1% manteniendo (y mejorando ligeramente) la precision en GPQA-Diamond respecto al modelo original.

La cuantizacion se ha realizado con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200, empleando una mezcla de calibracion de 512 muestras a 4096 tokens orientada a razonamiento, codigo y uso de herramientas agentico. El resultado es un checkpoint de 4.108.213.488 parametros (segun safetensors) con pesos en INT4 y activaciones en 16 bits, empaquetado para su uso con transformers y vLLM. El repositorio ocupa 11,8 GB.

El interes de esta ficha radica en que combina tres elementos poco habituales: una arquitectura hibrida Qwen3.5 con atencion lineal GatedDeltaNet, un encoder de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, todo ello preservando en BF16 las capas sensibles a la cuantizacion. Es relevante para quien necesite desplegar un modelo multimodal con razonamiento y contexto largo (hasta 200K) en hardware mas modesto que el requerido por el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration hibrida: 24 bloques GatedDeltaNet (atencion lineal) + 8 bloques de atencion completa, encoder de vision y cabeza MTP |
| Parametros totales | 4.108.213.488 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 200K tokens (configuracion de servicio vLLM documentada) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size=32, simetrica; capas sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con esquema auto_round (auto-gptq); variantes hermanas en auto_gptq y compressed-tensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida Qwen3.5 que combina 24 bloques de atencion lineal GatedDeltaNet con 8 bloques de atencion completa, un encoder de vision con 27 bloques de transformer y un merger de parches, ademas de una cabeza de prediccion multi-token (MTP) de una capa que habilita decodificacion especulativa nativa. El modelo base fue afinado por UkisAI a partir de ornith-ai/Ornith-1.5-9B con el objetivo de reducir el uso de tokens de pensamiento en aproximadamente un 33,1% e incrementar la precision en GPQA-Diamond en 1,52 puntos porcentuales sobre el modelo original.

La cuantizacion aplica Intel AutoRound (SignRoundConfig) con W4A16, group_size=32 y simetria, con 1200 iteraciones por bloque, batch efectivo de 8, secuencia de 4096 y 512 muestras de calibracion. Se preservan en BF16 231 modulos sensibles: todas las proyecciones de GatedDeltaNet (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj) en las 24 capas lineales, los 27 bloques del encoder de vision y el merger, los 15 tensores de la cabeza MTP y el lm_head. Solo 128 de las 359 capas lineales se cuantizan a INT4. La mezcla de calibracion incluye OpenThoughts3-1.2M (35,16%), OpenCodeReasoning split_0 (21,48%), UltraData-SFT-Agent-2609 (19,92%), OpenCodeInstruct (13,67%) y ultrachat_200k (9,77%), con todas las secuencias por encima de 4096 tokens y trazas de razonamiento intactas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) configurable mediante `enable_thinking`.
- Razonamiento eficiente: reduccion de aproximadamente un 33,1% en tokens de pensamiento respecto al modelo base.
- Generacion y razonamiento sobre codigo, incluyendo trazas de chain-of-thought para problemas competitivos.
- Capacidades matematicas y de STEM derivadas del entrenamiento sobre OpenThoughts3.
- Vision: pipeline image-text-to-text con encoder de vision preservado en BF16.
- Tool calling / function calling: parser `qwen3_xml` y `--enable-auto-tool-choice` documentados en vLLM.
- Razonamiento agentico multi-turno con definiciones de herramientas en XML.
- Decodificacion especulativa nativa mediante la cabeza MTP.
- Contexto largo de hasta 200K tokens con prefix caching y chunked prefill.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 200K tokens, lo que permite adjuntar historiales extensos o documentacion de producto sin truncar, y usar tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling con parser qwen3_xml e integracion en vLLM, lo que facilita su inclusion en pipelines de CI/CD para revision, generacion de tests o explicacion de parches.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto largo, util en extraccion de datos de facturas o tickets.
- Agentes autonomos multi-paso: el entrenamiento sobre UltraData-SFT-Agent y la cabeza MTP para decodificacion especulativa lo hacen adecuado para bucles agenticos donde la latencia importa.
- Razonamiento matematico y STEM asistido: el modo de pensamiento eficiente reduce coste por consulta en escenarios de tutoria o verificacion de calculos, manteniendo trazas auditables.
- Despliegue en hardware limitado: la cuantizacion W4A16 con capas criticas en BF16 permite servir un modelo de 9B multimodal en GPUs con menos VRAM que la version BF16, manteniendo calidad en vision y atencion lineal.
- Procesamiento de codigo competitivo o educacion en programacion: las trazas de razonamiento sobre OpenCodeReasoning permiten generar explicaciones paso a paso de soluciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint cuantizado en la informacion disponible. La model card solo aporta datos relativos del modelo base frente a ornith-ai/Ornith-1.5-9B:

| Metrica | Resultado relativo |
|---|---|
| Reduccion de tokens de pensamiento | ~33,1% menos que el modelo base |
| GPQA-Diamond | +1,52 pp sobre el modelo base |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,8 GB, por lo que el checkpoint W4A16 requiere aproximadamente 12 GB solo para pesos; con KV cache FP8 y contexto largo la huella crece de forma proporcional a la longitud de secuencia.
- GPU recomendadas: el autor realizo la calibracion en NVIDIA H200; para servicio con 200K de contexto y `--gpu-memory-utilization 0.80` conviene una GPU de 40-80 GB (A100, H100, H200). Para contextos mas cortos, una RTX 4090 de 24 GB puede alojar los pesos y un KV cache moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o superiores para contextos medios; en GPUs de 16 GB el margen es muy ajustado y probablemente requiera reducir `--max-model-len`.
- Opciones de despliegue: vLLM >= 0.19.1 con Transformers >= 5.8.1 (documentado); las variantes hermanas soportan TGI y motores compatibles con AutoGPTQ; llama.cpp u Ollama no estan documentados para este formato.
- Latencia y throughput: no disponible. La configuracion de vLLM sugerida incluye prefix caching, chunked prefill, async scheduling, CUDA graphs hasta 256 y offloading de KV a CPU (25,7 GB por rango), lo que sugiere despliegues de alta concurrencia en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-W4A16-AutoRound (este) | 4,1B (checkpoint cuantizado) | 200K | W4A16 AutoRound | apache-2.0 | Hugging Face, vLLM |
| ukisai/Swift-1.5-Ornith-9B (base) | no disponible (modelo 9B) | no disponible | BF16 | apache-2.0 | Hugging Face |
| ornith-ai/Ornith-1.5-9B (ancestro) | no disponible (modelo 9B) | no disponible | BF16 | no disponible | Hugging Face |
| Variantes hermanas GPTQ y LLM-Compressor | mismas pesos W4A16 | 200K | auto_gptq / compressed-tensors | apache-2.0 | Hugging Face, vLLM, TGI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo entrenado con datos web y de razonamiento, es esperable heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no cuantificado; el modo de pensamiento puede producir trazas plausibles pero incorrectas, especialmente en dominios fuera de STEM y codigo.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 200K en vLLM, pero no se especifica el contexto nativo del modelo base; los idiomas soportados no estan declarados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base enlazada en la model card, ya que el checkpoint deriva de ukisai/Swift-1.5-Ornith-9B.
- La cuantizacion preserva en BF16 atencion lineal, vision, MTP y lm_head, pero no se han publicado evaluaciones de la degradacion introducida por los 128 modulos INT4.
- Requiere versiones muy concretas de vLLM (>= 0.19.1) y Transformers (>= 5.8.1); versiones anteriores pueden no cargar el esquema auto_round.
- El checkpoint es un artefacto de terceros (Vishva007) sobre un modelo base de UkisAI; no hay garantias de soporte oficial.
- El uso de `--trust-remote-code` es necesario segun la configuracion documentada, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Vishva007/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Ancestro: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante AutoRound (OpenTensorLab): https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Variante GPTQ (OpenTensorLab): https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Variante LLM-Compressor (OpenTensorLab): https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
