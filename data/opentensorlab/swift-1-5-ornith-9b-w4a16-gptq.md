# OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ

## Resumen

Swift-1.5-Ornith-9B-W4A16-GPTQ es una version cuantizada a 4 bits de los pesos (W4A16) del modelo multimodal ukisai/Swift-1.5-Ornith-9B, publicada por OpenTensorLab. El modelo base es un derivado de razonamiento eficiente de ornith-ai/Ornith-1.5-9B, que segun la model card reduce el uso de tokens de pensamiento en aproximadamente un 33,1 % y mejora la precision en GPQA-Diamond en 1,52 puntos porcentuales respecto al modelo original. Esta version cuantizada busca reducir el coste de memoria y aumentar el throughput en inferencia sin degradar las capacidades de razonamiento ni las habilidades multimodales.

La cuantizacion se ha realizado con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200, usando una mezcla de calibracion de 512 muestras y 4096 tokens centrada en razonamiento STEM, codigo competitivo, trayectorias agenticas con tool use y conversacion general. El resultado es un checkpoint en formato auto_gptq compatible con vLLM (kernels GPTQ/Marlin), TGI y motores compatibles con AutoGPTQ, lo que lo hace directamente desplegable en infraestructura de produccion existente.

La relevancia actual del modelo radica en su combinacion de arquitectura hibrida Qwen3.5 (atencion lineal GatedDeltaNet + atencion completa), encoder de vision, cabeza de prediccion multi-token (MTP) para decodificacion especulativa nativa y contexto de hasta 200K tokens, todo ello empaquetado en un checkpoint de 4 bits de aproximadamente 11,8 GB. Esto permite ejecutar un modelo multimodal de razonamiento de 9B en GPUs de gama alta consumer y en nodos de inferencia con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3_5ForConditionalGeneration (24 bloques GatedDeltaNet de atencion lineal + 8 bloques de atencion completa, encoder de vision y cabeza MTP) |
| Parametros totales | 4.108.213.488 (segun safetensors del checkpoint cuantizado; el modelo base se denomina 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 200K tokens (configuracion de serving recomendada) |
| Tipos de cuantizacion | W4A16, group_size=32, simetrica, con 231 modulos sensibles preservados en BF16 (capas linear_attn, vision encoder, merger, MTP y lm_head) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato auto_gptq (compatible con GPTQ/Marlin) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida Qwen3.5 que combina 24 bloques de atencion lineal GatedDeltaNet con 8 bloques de atencion completa, un encoder de vision con 27 bloques de transformer y patch merger, y una cabeza de prediccion multi-token (MTP) de una capa para decodificacion especulativa nativa. Esta combinacion busca reducir el coste computacional del contexto largo manteniendo la calidad de atencion en tareas que requieren recuperacion precisa de informacion.

La cuantizacion se realizo con Intel AutoRound (SignRoundConfig) con 1200 iteraciones por bloque, batch_size=2, gradient_accumulate_steps=4 (batch global efectivo de 8), seqlen=4096 y 512 muestras de calibracion. Se preservaron en BF16 231 modulos sensibles: todas las proyecciones de las capas GatedDeltaNet (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj), el encoder de vision completo, el merger, los 15 tensores de la cabeza MTP y el lm_head. Solo 128 de las 359 capas lineales se cuantizaron a INT4 (proyecciones q/k/v/o y gate/up/down de los bloques de atencion completa y MLP). El dataset de calibracion combino OpenThoughts3-1.2M (35,16 %), OpenCodeReasoning split_0 (21,48 %), UltraData-SFT-Agent-2609 (19,92 %), OpenCodeInstruct (13,67 %) y ultrachat_200k (9,77 %), con todas las secuencias verificadas por encima de 4096 tokens y con plantillas de chat y trazas think intactas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento eficiente (reduccion de aproximadamente 33,1 % en tokens de pensamiento respecto al modelo base).
- Razonamiento matematico y STEM, con calibracion especifica sobre trazas de OpenThoughts3.
- Generacion y razonamiento sobre codigo, incluyendo codigo competitivo con cadena de pensamiento.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante encoder de vision preservado en BF16.
- Soporte de tool calling y function calling, con parser qwen3_xml en vLLM y calibracion sobre trayectorias agenticas con definiciones XML de herramientas.
- Razonamiento agentico multi-turno y multi-paso.
- Decodificacion especulativa nativa gracias a la cabeza MTP preservada en BF16.
- Contexto largo de hasta 200K tokens con KV cache en FP8 y prefix caching.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 200K tokens y a la preservacion del encoder de vision, lo que permite adjuntar capturas o documentos escaneados en la conversacion.
- Generacion de codigo en produccion: soporta tool calling con parser qwen3_xml y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion, con un coste de memoria reducido por la cuantizacion W4A16.
- Agentes autonomos con uso de herramientas: la calibracion sobre UltraData-SFT-Agent-2609 y la cabeza MTP permiten construir agentes que planifican, invocan APIs y verifican resultados con latencia reducida por decodificacion especulativa.
- Analisis de documentos tecnicos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre diagramas, tablas y figuras en informes de ingenieria o papers, manteniendo el contexto completo del documento en una sola ventana.
- Razonamiento cientifico asistido: el modo de pensamiento eficiente y la mejora reportada en GPQA-Diamond lo hacen adecuado para asistentes de investigacion que necesitan justificar respuestas con cadenas de razonamiento mas cortas y economicas.
- Despliegue en infraestructura con memoria limitada: al ocupar aproximadamente 11,8 GB en disco y requerir menos VRAM que el modelo en BF16, puede servirse en GPUs consumer de gama alta o en nodos con multiples instancias por GPU mediante vLLM con KV cache en FP8.
- Procesamiento por lotes de codigo y matematicas: la calibracion sobre OpenCodeReasoning y OpenCodeInstruct lo orienta a tareas de generacion y verificacion de codigo a gran escala con throughput alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta, para el modelo base ukisai/Swift-1.5-Ornith-9B, una reduccion de aproximadamente 33,1 % en tokens de pensamiento y una mejora de 1,52 puntos porcentuales en GPQA-Diamond respecto a ornith-ai/Ornith-1.5-9B. No se proporcionan cifras absolutas de MMLU, HumanEval, GSM8K ni de la degradacion introducida por la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 11,8 GB en disco; con overhead de activaciones, KV cache y contexto largo se recomienda un minimo de 16-24 GB de VRAM para contextos moderados y 48-80 GB para contextos cercanos a 200K con KV cache en FP8.
- GPU recomendadas: NVIDIA H200 (usada para la calibracion), H100, A100 80GB para serving de alta concurrencia; RTX 4090 (24 GB) para inferencia single-stream con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas, limitando la longitud de contexto y el numero de secuencias concurrentes.
- Opciones de despliegue: vLLM >= 0.19.1 (kernels GPTQ/Marlin), TGI, AutoGPTQ, transformers >= 5.8.1 con backend auto-round; tambien existe la variante LLM-Compressor para kernels compressed-tensors W4A16 Marlin.
- Latencia y throughput estimados: no disponible. La configuracion de serving recomendada en la model card usa max-num-seqs 16, max-num-active-seqs 8, chunked prefill de 8K tokens, prefix caching SHA256, KV cache en FP8 y offloading de KV a CPU de 8 GB, lo que sugiere un objetivo de throughput moderado con contexto muy largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-W4A16-GPTQ (este) | 4.108.213.488 en checkpoint cuantizado (base 9B) | hasta 200K | W4A16, group_size=32 | apache-2.0 | Hugging Face, formatos AutoRound, GPTQ y LLM-Compressor |
| ukisai/Swift-1.5-Ornith-9B (base) | 9B (denominacion) | no disponible | BF16 | apache-2.0 | Hugging Face |
| ornith-ai/Ornith-1.5-9B | 9B (denominacion) | no disponible | BF16 | no disponible | Hugging Face |
| OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound | mismos pesos cuantizados | hasta 200K | W4A16, group_size=32 | apache-2.0 | Hugging Face |
| OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor | mismos pesos cuantizados | hasta 200K | W4A16, group_size=32 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una degradacion de precision no cuantificada en la informacion disponible; no se han publicado evaluaciones comparativas frente al modelo en BF16.
- Aunque se preservan en BF16 los modulos sensibles (GatedDeltaNet, vision, MTP y lm_head), las proyecciones de atencion completa y MLP en INT4 pueden afectar a tareas de recuperacion precisa en contextos muy largos.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modo de pensamiento eficiente reduce tokens pero puede omitir pasos de verificacion en problemas complejos.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera de los idiomas presentes en el dataset de calibracion.
- La licencia apache-2.0 permite uso comercial, pero las condiciones del modelo base y del modelo original deben verificarse de forma independiente, ya que la model card enlaza a la licencia del repositorio base.
- Requiere versiones concretas de software (vLLM >= 0.19.1, transformers >= 5.8.1) y el flag trust-remote-code, lo que implica ejecutar codigo del repositorio.
- El contexto de 200K solo es practico con KV cache en FP8, offloading de KV a CPU y chunked prefill; sin estas optimizaciones la VRAM necesaria crece de forma significativa.
- La cabeza MTP debe cargarse desde model_extra_tensors.safetensors para aprovechar la decodificacion especulativa; si el runtime no la soporta, se pierde esa ventaja de latencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
- Dataset de calibracion OpenThoughts3: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset de calibracion OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset de calibracion UltraData-SFT-Agent: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset de calibracion OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibracion ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
