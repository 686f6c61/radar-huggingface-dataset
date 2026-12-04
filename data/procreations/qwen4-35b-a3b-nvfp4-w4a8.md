# ProCreations/Qwen4-35B-A3B-NVFP4-W4A8

## Resumen

Qwen4-35B-A3B-NVFP4-W4A8 es una cuantización de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantización la firma ProCreations y emplea el esquema ModelOpt W4A8_NVFP4_FP8: pesos de expertos en NVFP4 con bloques de 16 elementos y activaciones en FP8-E4M3. El resultado es un checkpoint de 46,9 GB que reduce aproximadamente a la mitad el peso del modelo BF16 original (113,7 GB) manteniendo una divergencia muy baja respecto al modelo de referencia.

El modelo base declara 35B de parámetros, aunque el recuento real de tensores en safetensors asciende a 39.858.509.680 parámetros, con 3B activos por token (denominación A3B). La relevancia de esta ficha reside en que el esquema W4A8 combina el ahorro de memoria de los pesos de 4 bits con activaciones de 8 bits, lo que reduce el error de cuantización de activaciones en torno al 89% frente a W4A4 NVFP4, según el autor. El checkpoint está pensado para TensorRT-LLM y kernels GEMM personalizados W4A8, no para SGLang o vLLM estándar.

La licencia es Apache 2.0 y el modelo conserva la columna vertebral BF16, el módulo MTP (multi-token prediction) y la torre de visión del modelo original, además de una tabla PLE (probablemente embedding posicional o de vocabulario) en FP8-E4M3. Está orientado a despliegues de producción en GPU con aceleración TensorRT-LLM donde se prioriza la fidelidad respecto al BF16 por encima del máximo ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), columna vertebral BF16 con expertos enrutados cuantizados |
| Parametros totales | 39.858.509.680 (dato real de safetensors); 35B nominales en la denominación |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8_NVFP4_FP8: pesos NVFP4 (E2M1, group_size=16, escalas E4M3 + escala global FP32) y activaciones FP8-E4M3; tabla PLE en FP8; columna BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (41 entradas de cuantización en hf_quant_config.json: 40 W4A8_NVFP4_FP8 + 1 FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE enrutadas (30.720 proyecciones de experto en total) y 3B de parámetros activos por token. Esta cuantización preserva íntegra la columna vertebral en BF16, el módulo MTP y la torre de visión, y solo cuantiza los pesos de los expertos enrutados en NVFP4 con bloques de 16 elementos, usando escalas de bloque E4M3 y una escala global FP32. Las activaciones se cuantizan en FP8-E4M3 con escalas `input_scale = amax / 448.0` calibradas exactamente sobre las activaciones BF16 reales del MoE.

El proceso de cuantización usó ModelOpt 0.48.0 con optimización `local_hessian` y `fp8_scale_sweep=True` sobre las 30.720 proyecciones de experto, calibrado con 192 secuencias multi-dominio de 2048 tokens más secuencias autodestiladas en BF16. Las escalas de activación FP8 se calibraron con 128 secuencias multi-dominio. El autor verificó el checkpoint exportado descomprimiendo los 30.720 pesos NVFP4 empaquetados en uint8 y obteniendo una similitud coseno de 0,9960 frente al BF16, además de auditar el `hf_quant_config.json` y el `config.json`. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matemático y generación de código, evaluados en los dominios de calibración de la cuantización (Math, Coding, Agentic Coding).
- Capacidad de agente y coding agéntico, con seguimiento de instrucciones (dominio General/IF evaluado).
- Procesamiento de contexto largo, con evaluación específica a 8K tokens (top1_agree de 97,15% frente al BF16).
- Soporte de visión, al conservar la torre de visión del modelo base.
- Módulo MTP (multi-token prediction) preservado, útil para decodificación especulativa en TensorRT-LLM.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de agentes de coding en producción con TensorRT-LLM: el checkpoint está calibrado específicamente para el dominio Agentic Coding (KLD de 0,01865) y conserva el MTP para decodificación especulativa, lo que lo hace adecuado para asistentes que editan código en múltiples pasos.
- Razonamiento matemático en pipelines de verificación: la baja divergencia en el dominio Math (KLD de 0,01552) permite usarlo en sistemas que resuelven y comprueban problemas numéricos donde pequeños errores de cuantización degradan la cadena de razonamiento.
- Generación de código en CI/CD: con 46,9 GB de pesos cabe en una sola GPU de 80 GB (A100/H100) dejando margen para KV cache, y el soporte de kernels W4A8 en TensorRT-LLM permite servir el modelo con latencia controlada.
- Procesamiento de documentos largos: la evaluación a 8K tokens con KLD de 0,01284 y top1_agree de 97,15% respalda su uso en resumen y extracción sobre contextos extensos, aunque la longitud máxima de contexto no está documentada.
- Asistentes multimodales: al conservar la torre de visión, puede emplearse en tareas de descripción de imágenes o extracción de información visual dentro de un pipeline TensorRT-LLM.
- Sustitución de BF16 en servidores con restricciones de memoria: reduce el peso de 113,7 GB a 46,9 GB, permitiendo ejecutar el modelo en una sola GPU de 80 GB en lugar de requerir múltiples GPUs, con una divergencia media de 4 dominios de 0,02988.
- Evaluación comparativa de esquemas de cuantización: sirve como referencia de fidelidad para equipos que comparan W4A8 frente a W4A4, FP8 oficial o EXL3 en el mismo modelo base.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de divergencia (KLD) y acuerdo top-1 frente al BF16, no benchmarks de tareas estándar como MMLU o HumanEval.

| Checkpoint | Formato | Tamano | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Precision 48 prompts | Longitud de tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 (W4A4) | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 (W4A4) | 46,9 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 51,5 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 (este) | W4A8_NVFP4_FP8 | 46,9 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | verificado desde disco | ver notas |
| ProCreations EXL3-3.05bpw | EXL3 3.05bpw | 33,0 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3-4.5bpw | EXL3 4.5bpw | 39,0 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3-5.05bpw | EXL3 5.05bpw | 46,3 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3-6.05bpw | EXL3 6.05bpw | 50,3 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

Según el autor, este W4A8 reduce el KLD entre un 18% y un 38% frente al NVFP4 W4A4 de RadixArk en los cinco dominios evaluados, y se acerca al FP8 oficial en dominios como Math y LongCtx. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 46,9 GB solo de pesos; con KV cache y overhead de runtime, se recomienda una GPU de 80 GB (A100 80GB, H100 80GB) para contextos largos.
- GPU recomendadas: H100, H200, B200 y A100 80GB, con soporte de kernels W4A8 NVFP4 x FP8 en TensorRT-LLM. El esquema no está soportado por SGLang o vLLM estándar, que esperan W4A4 NVFP4.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) por el tamaño de pesos; requeriría al menos una GPU de 48 GB o superior, y el soporte de kernels W4A8 en ese hardware no está documentado.
- Opciones de despliegue: TensorRT-LLM (principal) y kernels GEMM personalizados W4A8. Para SGLang o vLLM, el autor remite a sus variantes NVFP4 W4A4.
- Latencia y throughput: no disponible. El módulo MTP preservado puede habilitar decodificación especulativa en TensorRT-LLM, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | KLD medio 4 dominios | Licencia | Runtime |
|---|---|---|---|---|---|---|
| ProCreations NVFP4-W4A8 (este) | 39,86B (3B activos) | no disponible | W4A8_NVFP4_FP8, 46,9 GB | 0,02988 | Apache 2.0 | TensorRT-LLM / W4A8 |
| ProCreations NVFP4 (W4A4) | 39,86B (3B activos) | no disponible | NVFP4, 46,9 GB | 0,03935 | Apache 2.0 | SGLang / vLLM |
| Qwen4-35B-A3B-FP8 oficial | 39,86B (3B activos) | no disponible | FP8, 60,2 GB | 0,02188 | Apache 2.0 | SGLang / vLLM |
| ProCreations EXL3-4.5bpw | 39,86B (3B activos) | no disponible | EXL3, 39,0 GB | 0,02174 | Apache 2.0 | ExLlamaV3 |

Frente al FP8 oficial, este W4A8 ocupa un 22% menos de disco pero presenta mayor KLD medio (0,02988 frente a 0,02188). Frente al NVFP4 W4A4 del mismo autor, mejora el KLD medio un 24% con idéntico tamaño. Las variantes EXL3 de 4,5 y 5,05 bpw logran menor KLD con menor o similar tamaño, pero requieren el runtime ExLlamaV3 en lugar de TensorRT-LLM.

## Limitaciones y advertencias

- El esquema W4A8_NVFP4_FP8 no es compatible con SGLang ni vLLM estándar; requiere TensorRT-LLM o kernels GEMM W4A8 específicos. Desplegarlo en otros runtimes fallará o dará resultados incorrectos.
- La longitud máxima de contexto no está documentada en la información disponible; la evaluación a 8K no garantiza soporte de contextos mayores.
- Los idiomas soportados no están declarados; el comportamiento multilingüe del modelo base no está verificado en esta cuantización.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una divergencia media de KLD de 0,02988 frente al BF16, mayor en el dominio General/IF (0,06633).
- El dominio General/IF es el más degradado por la cuantización, con un KLD de 0,06633, superior al de las variantes EXL3 de 5,05 y 6,05 bpw.
- No se han publicado evaluaciones de tareas estándar (MMLU, HumanEval, GSM8K) ni datos de sesgo; no se puede certificar el rendimiento en producción sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las métricas publicadas por el autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 W4A4 para SGLang/vLLM: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Variante NVFP4 con 4 capas BF16: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
