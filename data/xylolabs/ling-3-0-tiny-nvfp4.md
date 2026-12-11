# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una versión cuantizada a FP4 del modelo Ling-3.0-tiny, desarrollado originalmente por inclusionAI (equipo de Ant Group) y cuantizado por Xylolabs. Se trata de un modelo de generación de texto de arquitectura híbrida (bailing_hybrid) con 7.893 millones de parámetros totales, del cual se ha cuantizado a NVFP4 el conjunto de proyecciones de los expertos MoE enrutados, manteniendo en BF16 las capas densas, atenciones, routers, embeddings y cabeza de salida.

La relevancia de esta ficha reside en que es un build de cuantización de precisión muy baja (4 bits, formato NVFP4 E2M1) orientado a despliegue en vLLM y SGLang, con un proceso de calibración sofisticado (Block-OBS, GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas) que busca minimizar la degradación respecto al checkpoint BF16 original. El resultado es un modelo de 5,81 GB de pesos que cabe en GPUs de consumo con suficiente VRAM.

El modelo base Ling-3.0-tiny pertenece a la familia Ling de inclusionAI, orientada a modelos MoE de razonamiento y conversación. Esta variante conserva la licencia MIT del upstream y está pensada para inferencia eficiente en producción con soporte de tool calling y contexto conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (bailing_hybrid), con atenciones KDA/MLA y capas densas |
| Parámetros totales | 7.893.392.800 (7,89 mil millones) |
| Parámetros activos | no disponible (MoE con 128 expertos enrutados en capas 1 a 23; número de expertos activos no especificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16); variantes W4A16 y W4A4; pesos densos, atenciones, routers, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible (corpus de calibración bilingüe, idiomas concretos no especificados) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized); 2 shards, 5,81 GB totales |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura híbrida denominada bailing_hybrid, que combina capas densas con capas de mezcla de expertos (MoE). Según la model card, el modelo contiene 128 expertos enrutados distribuidos en las capas 1 a 23, con proyecciones gate_proj, up_proj y down_proj por experto, sumando 8.832 proyecciones lineales de expertos enrutados. La capa 0 es densa. Las proyecciones de atención (KDA/MLA), los expertos compartidos, los routers MoE, los embeddings y el lm_head se mantienen en BF16 sin cuantizar.

El proceso de cuantización de Xylolabs aplica FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16 a todas las proyecciones de expertos enrutados, usando escalas globales unificadas por experto para gate_proj y up_proj (compatibilidad con FusedMoE de vLLM). La calibración combina Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, shrinkage empírico-bayesiano ponderado por hits para expertos de baja activación, refit Gauss-Seidel de escalas E4M3 y descenso por coordenadas E2M1 sobre un corpus bilingüe sin solapamiento con los textos de evaluación. El modelo base fue entrenado por inclusionAI; los detalles de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y deben consultarse en la model card del upstream.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Ling-3.0-tiny.
- Razonamiento multi-paso y resolución de problemas, según las capacidades del modelo base (no detalladas en esta ficha).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; debe verificarse en la model card del upstream.
- Capacidades multilingües: el corpus de calibración es bilingüe, pero los idiomas concretos no se especifican.
- Inferencia eficiente en vLLM y SGLang gracias al formato compressed-tensors nvfp4-pack-quantized.
- Compatibilidad con FusedMoE de vLLM mediante escalas globales unificadas por experto.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Despliegue de chatbot conversacional en producción: el modelo puede servir conversaciones multi-turno en vLLM con un footprint de 5,81 GB, lo que permite ejecutarlo en una sola GPU de consumo con VRAM suficiente y reducir costes de inferencia frente al BF16.
- Inferencia en GPUs de consumo para desarrollo y prototipado: al ocupar menos de 6 GB en pesos, cabe en tarjetas como RTX 4090 o RTX 3090, facilitando pruebas locales de aplicaciones basadas en MoE sin necesidad de hardware de datacenter.
- Servicio de generación de texto a gran escala con vLLM: la cuantización W4A16 o W4A4 reduce el ancho de banda de memoria y aumenta el throughput por GPU en comparación con el checkpoint BF16, adecuado para APIs de texto.
- Evaluación de técnicas de cuantización FP4: el build incluye métricas de KL y top-1 frente al BF16, lo que lo convierte en un caso de referencia para investigadores que estudian la degradación de modelos MoE cuantizados a 4 bits.
- Integración en pipelines de SGLang: el formato nvfp4-pack-quantized es compatible con SGLang, permitiendo servir el modelo con decodificación especulativa u otras optimizaciones del runtime.
- Despliegue en entornos con restricciones de memoria: para aplicaciones edge o contenedores con límites de VRAM, el tamaño de 5,81 GB permite ejecutar el modelo en GPUs de 8-12 GB junto con el contexto y el overhead del runtime.
- Investigación sobre calibración de expertos MoE: el proceso de calibración documentado (Block-OBS, GPTQ intra-bloque, shrinkage por hits) sirve como referencia reproducible para cuantizar otros modelos MoE con expertos de baja activación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente al checkpoint BF16 (control self-KL 0.000000) sobre tres textos de evaluación compartidos (WikiText-2, Chat y Held-out, posiciones 256..510):

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83% | 0,036230 | 95,27% | 0,063466 | 93,97% | 0,068815 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77% | 0,076437 | 93,17% | 0,131580 | 91,54% | 0,132677 | 6/7 |
| RTN NVFP4 mismo tamaño (W4A16) | 5,81 GB | 0,145944 | 92,76% | 0,057845 | 93,99% | 0,100962 | 92,66% | 0,101584 | no disponible |
| RTN NVFP4 mismo tamaño (W4A4) | 5,81 GB | 0,230691 | 90,94% | 0,094270 | 92,24% | 0,158297 | 91,09% | 0,161086 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo se documentan métricas de fidelidad de cuantización (KL y top-1) frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,81 GB; con contexto, overhead del runtime y caché KV, se recomienda al menos 8-10 GB de VRAM para W4A16 y algo más para W4A4.
- GPUs recomendadas: A100, H100, L40S para despliegue en producción con vLLM/SGLang; RTX 4090, RTX 3090, RTX 4080 para desarrollo local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti/4060 Ti 8 GB en el límite; RTX 4070/4080/4090 con margen).
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.0-tiny-NVFP4 --trust-remote-code`) y SGLang, según la model card. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ling-3.0-tiny-NVFP4 (este) | 7,89 mil M | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face |
| Ling-3.0-tiny (BF16 upstream) | 7,89 mil M | no disponible | BF16 | MIT | Hugging Face |
| Ling-3.0-tiny-MLX-8bit (Xylolabs) | 7,89 mil M | no disponible | MLX 8-bit | MIT | Hugging Face |
| Ling-3.0-tiny-MLX-4bit (Xylolabs) | 7,89 mil M | no disponible | MLX 4-bit | MIT | Hugging Face |
| Ling-3.0-tiny-Tenstorrent-Tensix (Xylolabs) | 7,89 mil M | no disponible | Tensix | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por Xylolabs, ya que no se dispone de datos de rendimiento de modelos alternativos de la misma categoría en la información proporcionada. No se dispone de benchmarks de tareas para comparar con otros modelos de 7-8 mil millones de parámetros.

## Limitaciones y advertencias

- La cuantización FP4 introduce degradación medible: el KL medio es 0,068815 en W4A16 y 0,132677 en W4A4, con top-1 de 93,83% y 91,77% respectivamente, frente al BF16.
- El modo W4A4 (activaciones también en FP4) degrada más la fidelidad que W4A16; debe elegirse según tolerancia a la pérdida de precisión.
- Solo se cuantizan las proyecciones de expertos enrutados; el resto del modelo permanece en BF16, por lo que el ahorro de VRAM es parcial respecto al BF16 completo.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no especificados; el corpus de calibración es bilingüe pero los idiomas concretos no se detallan.
- Longitud de contexto no disponible; debe consultarse la model card del upstream.
- Requiere `--trust-remote-code` en vLLM por el uso de código personalizado (bailing_hybrid).
- Compatibilidad limitada a runtimes que soporten compressed-tensors nvfp4-pack-quantized (vLLM, SGLang); no se documenta soporte en llama.cpp, Ollama o TGI.
- Licencia MIT permite uso comercial, pero debe respetarse el aviso NOTICE y la atribución al upstream inclusionAI.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes, por lo que su validación comunitaria es inexistente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base upstream: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión upstream: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no enlazado externamente)
- CSV de precisión por tamaño: accuracy-by-size.csv (referenciado en la model card, no enlazado externamente)
