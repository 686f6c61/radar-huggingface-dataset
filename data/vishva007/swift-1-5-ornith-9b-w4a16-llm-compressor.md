# Vishva007/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor

## Resumen

Swift-1.5-Ornith-9B-W4A16-LLM-Compressor es una versión cuantizada a 4 bits (W4A16) del modelo multimodal ukisai/Swift-1.5-Ornith-9B, publicada por el usuario Vishva007. El modelo base es un derivado de ornith-ai/Ornith-1.5-9B, un modelo de razonamiento de UkisAI que reduce el uso de tokens de pensamiento en torno a un 33,1 % y mejora la precisión en GPQA-Diamond en 1,52 puntos porcentuales respecto al original. La cuantización se ha realizado con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200.

La arquitectura es un híbrido Qwen3_5ForConditionalGeneration que combina 24 bloques de atención lineal GatedDeltaNet con 8 bloques de atención completa, además de un codificador visual y una cabeza de predicción multi-token (MTP) de una capa para decodificación especulativa. El modelo resultante conserva en BF16 las capas sensibles (atención lineal, visión, MTP y lm_head) y cuantiza a INT4 únicamente 128 de las 359 capas lineales, lo que da un total de 4.936.588.784 parámetros en safetensors.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de razonamiento con contexto de hasta 200K tokens en hardware más modesto que el modelo original en BF16, manteniendo las capacidades de pensamiento eficiente, tool calling y comprensión de imágenes. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration (24 bloques GatedDeltaNet de atención lineal + 8 bloques de atención completa + codificador visual + cabeza MTP) |
| Parametros totales | 4.936.588.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 200K tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size=32, simétrica; capas sensibles en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con compressed-tensors (llm_compressor); variantes AutoRound y GPTQ disponibles en otros repositorios |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida Qwen3_5ForConditionalGeneration en la que 24 de los bloques usan atención lineal GatedDeltaNet y 8 usan atención completa, lo que reduce el coste computacional en secuencias largas manteniendo capacidad de atención global. Incluye un codificador visual con 27 bloques de transformer y un merger de parches, además de una cabeza MTP de una capa que habilita decodificación especulativa nativa.

La cuantización se realizó con Intel AutoRound (SignRoundConfig) con 1200 iteraciones por bloque, batch_size=2, acumulación de gradiente de 4 (batch global efectivo de 8), seqlen=4096 y 512 muestras de calibración. El conjunto de calibración combina OpenThoughts3-1.2M (35,16 %), OpenCodeReasoning split_0 (21,48 %), UltraData-SFT-Agent-2609 (19,92 %), OpenCodeInstruct (13,67 %) y ultrachat_200k (9,77 %), todas con plantillas de chat y trazas de razonamiento (etiquetas think) intactas. Se preservaron en BF16 las 24 capas de atención lineal, el codificador visual completo, la cabeza MTP y el lm_head, mientras que las proyecciones de atención completa y MLP se cuantizaron a INT4.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento eficiente (reducción de ~33,1 % en tokens de pensamiento respecto al base).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador visual preservado en BF16.
- Generación de código, razonamiento competitivo y matemáticas, según el mix de calibración.
- Soporte de tool calling y function calling (parser qwen3_xml en vLLM, enable-auto-tool-choice).
- Soporte de agentes multi-turno y trayectorias con definiciones XML de herramientas.
- Decodificación especulativa nativa gracias a la cabeza MTP preservada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 200K tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de ejecución.
- Razonamiento sobre documentación técnica con imágenes: al ser multimodal, puede analizar capturas, diagramas o esquemas junto al texto para responder consultas técnicas.
- Agentes autónomos de resolución de tareas: la combinación de tool calling, modo thinking y contexto largo permite planificar y ejecutar flujos multi-paso con estado persistente.
- Análisis de repositorios y code review: con 200K de contexto puede procesar archivos completos y razonar sobre dependencias, aunque la ventana efectiva depende de la memoria disponible.
- Asistentes de investigación en STEM: el calibrado con OpenThoughts3 y OpenCodeReasoning favorece tareas de matemáticas y ciencia con trazas de razonamiento.
- Despliegue en hardware con VRAM limitada: al ser W4A16, permite servir el modelo en GPUs que no admitirían la versión BF16, manteniendo precisión en capas críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona, para el modelo base, una reducción del ~33,1 % en tokens de pensamiento y una mejora de +1,52 pp en GPQA-Diamond respecto a ornith-ai/Ornith-1.5-9B, sin cifras absolutas.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,7 GB en safetensors; en inferencia W4A16 con KV cache FP8 y contexto largo se recomienda al menos 24 GB para contextos moderados y 48-80 GB para contextos cercanos a 200K.
- GPU recomendadas: NVIDIA H200 (usada para la calibración), A100 80GB, H100; para contextos reducidos, RTX 4090 (24 GB) o L40S.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantización W4A16 y contextos limitados; el contexto completo de 200K requiere GPUs de datacenter.
- Opciones de despliegue: vLLM ≥ 0.19.1 con kernels Marlin compressed-tensors (recomendado), transformers ≥ 5.8.1 con backend auto-round; variantes GPTQ para TGI/AutoGPTQ.
- Latencia y throughput: no disponibles; la configuración sugerida usa max-num-seqs 16, max-num-active-seqs 8, chunked prefill de 8K y offloading de KV a CPU de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B-W4A16 (este) | 4,94B | 200K | W4A16 + BF16 mixto | Apache 2.0 | Hugging Face (3 variantes) |
| ukisai/Swift-1.5-Ornith-9B (base) | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face |
| ornith-ai/Ornith-1.5-9B (original) | No disponible | No disponible | BF16 | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A16 puede degradar ligeramente la precisión en tareas sensibles, aunque se preservaron en BF16 las capas críticas.
- Riesgo de alucinación inherente a modelos de razonamiento; el modo thinking no garantiza corrección factual.
- Idiomas soportados no documentados; el calibrado se centró en inglés técnico y código.
- El contexto de 200K requiere configuración específica de vLLM y memoria significativa; no está garantizado en todos los entornos.
- Dependencia de versiones concretas (vLLM ≥ 0.19.1, transformers ≥ 5.8.1) y de trust-remote-code.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del original Ornith-1.5-9B.
- El repositorio tiene pocas descargas (108) y un solo like; no hay validación comunitaria extensa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Vishva007/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Variante GPTQ: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Licencia del base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
