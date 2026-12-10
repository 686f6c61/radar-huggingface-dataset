# pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7-GGUF

## Resumen

Qwen4-35B-A3B-LangCohesive-v3.7-GGUF es una versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-LangCohesive-v3.7, un ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario pentacoxian-dev y está orientado a su ejecución con llama.cpp en hardware de consumo, manteniendo la coherencia multilingüe en 13 idiomas y la estabilidad en conversaciones multi-turno. La serie se denomina "Pro" e incluye tres niveles de cuantización: Q4_K_M-Pro, IQ3_S-Pro e IQ3_XXS-Pro.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales (según los datos de safetensors) y, por su nomenclatura A3B, aproximadamente 3.000 millones de parámetros activos por token. Incorpora innovaciones arquitectónicas como DeltaNet con compuertas, Hyper-Connections, Qwen Sparse Attention y una tabla de embeddings por capa basada en n-gramas (PLE) que reside en RAM de CPU en lugar de VRAM. La ventana de contexto alcanza los 262.144 tokens.

La relevancia de esta publicación radica en su estrategia de cuantización: en lugar de usar llama-quantize estándar, aplica matrices de importancia multilingües (imatrix) de 96 y 192 fragmentos sobre 13 idiomas más código, y protege tensores sensibles (lm_head, embeddings, compuertas DeltaNet, proyecciones K/V de atención dispersa) en precisiones altas. Esto permite ejecutar un modelo de 56.000 millones de parámetros con contexto completo de 262K en una sola GPU de 24 o 32 GiB, algo que con cuantizaciones convencionales degradaría gravemente el rendimiento en idiomas CJK y la estabilidad multi-turno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet con compuertas, Hyper-Connections, Qwen Sparse Attention y Per-Layer Embedding (PLE) por n-gramas |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q4_K_M-Pro, IQ3_S-Pro, IQ3_XXS-Pro (con protección de tensores sensibles) |
| Idiomas soportados | en, ja, zh, ko, fr, de, es, pt, ru, ar, vi, id |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 56.376 millones. Integra componentes poco habituales: capas DeltaNet con compuertas (parámetros ssm_beta_alpha) para modelado de secuencias, Hyper-Connections (tensores hc_*) como mecanismo de mezcla entre capas, Qwen Sparse Attention con proyecciones K/V dedicadas (attn_k, attn_v) y una tabla de Per-Layer Embedding (PLE) basada en n-gramas de 20.000 millones de parámetros que se mantiene en RAM de CPU (13,11 GiB en Q5_0) sin consumir VRAM. El ajuste LangCohesive-v3.7 introduce ediciones quirúrgicas de rango 1 sobre el lm_head para reforzar la cohesión lingüística y evitar bucles en conversaciones multi-turno.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Respecto a la cuantización, el autor documenta el uso de dos matrices de importancia: una de 96 fragmentos y otra de 192 fragmentos balanceados, ambas cubriendo 13 idiomas más código, con 633 entradas de tensor. La serie Pro protege en precisiones altas (BF16, Q8_0, Q6_K, Q5_0) los tensores más sensibles a la cuantización: lm_head, token_embd, per_layer_token_embd, compuertas DeltaNet, proyecciones K/V de atención dispersa y mixers de Hyper-Connection. Los tres niveles evitan el suelo de 2 bits en los expertos enrutados del MoE, que según el autor provoca caídas sistemáticas de precisión en expertos especializados en CJK.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 262.144 tokens.
- Modo de razonamiento explícito (thinking), con etiquetas think en la model card.
- Capacidades multilingües en 13 idiomas: inglés, japonés, chino, coreano, francés, alemán, español, portugués, ruso, árabe, vietnamita e indonesio.
- Cohesión lingüística reforzada mediante ediciones sobre lm_head, orientada a mantener el idioma de la conversación sin deriva.
- Estabilidad multi-turno y mecanismos anti-bucle documentados por el autor.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.

## Casos de uso

- Asistencia multilingüe en atención al cliente: el modelo mantiene conversaciones multi-turno en 13 idiomas con contexto de 262K tokens, lo que permite conservar historiales largos de cliente sin truncar y sin deriva de idioma gracias a las ediciones de cohesión lingüística.
- Procesamiento de documentos extensos: análisis, resumen y extracción de información de contratos, informes o expedientes que superen los 100.000 tokens, aprovechando la ventana completa en una sola GPU de 24 o 32 GiB.
- Generación y revisión de código en pipelines de desarrollo: el modelo base Qwen4 está orientado a tareas de código y la imatrix incluye datos de código; se puede integrar en herramientas de revisión o generación asistida con llama.cpp como backend.
- Traducción y localización entre los 13 idiomas soportados: la imatrix multilingüe y la protección de embeddings (Q6_K) preservan la fidelidad en idiomas CJK, donde las cuantizaciones estándar degradan el rendimiento.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: el nivel IQ3_S-Pro cabe en una RTX 4090 o 3090 (24 GiB) con contexto completo de 262K y aproximadamente 186 tok/s de decodificación, adecuado para prototipos y entornos de investigación.
- Chatbot de razonamiento con modo thinking: para tareas que requieren cadena de razonamiento explícita en varios idiomas, con la ventaja de que el PLE reside en CPU y libera VRAM para la caché KV.
- Investigación sobre cuantización: los artefactos publicados (imatrix, recetas de tipos de tensor, informes de validación en Gaudi2 y RTX 5090) permiten reproducir y estudiar el efecto de la protección de tensores en modelos MoE multilingües.

## Benchmarks y rendimiento

La información disponible incluye resultados de MMLU, MMMLU-JA y MMMLU-ZH verificados en una RTX 5090 para los tres niveles, pero los valores numéricos concretos no se detallan en el texto proporcionado (solo se indica que IQ3_S-Pro empata con Q4_K_M-Pro en japonés MMMLU-JA). No se han publicado en la información disponible los resultados completos de benchmarks.

| Benchmark | Q4_K_M-Pro | IQ3_S-Pro | IQ3_XXS-Pro |
|---|---|---|---|
| MMLU | no disponible (ver compact_quant_eval.json) | no disponible | no disponible |
| MMMLU-JA | no disponible | empata con Q4_K_M-Pro | no disponible |
| MMMLU-ZH | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Q4_K_M-Pro: pesos GPU de 20,98 GiB; VRAM total de 28,27 GiB (28.951 MiB) con caché KV q8_0 a 262K de contexto. Recomendado para GPU de 32 GiB (por ejemplo, RTX 5090). Decodificación de aproximadamente 200 tok/s.
- IQ3_S-Pro: pesos GPU de 15,85 GiB; VRAM total de 23,31 GiB (23.873 MiB) a 262K de contexto. Cabe en GPU de 24 GiB (RTX 4090, RTX 3090). Decodificación de aproximadamente 186 tok/s.
- IQ3_XXS-Pro: pesos GPU de 14,91 GiB; VRAM total de 22,38 GiB (22.920 MiB) a 262K de contexto. Para GPU de 16 GiB con contexto de 8K a 16K, o para máximo margen de caché KV en GPU de 24 GiB. Decodificación de aproximadamente 190 tok/s.
- La tabla PLE de 13,11 GiB en Q5_0 reside en RAM de CPU y no consume VRAM; se requiere RAM de sistema suficiente (al menos unos 14 GiB adicionales).
- Opciones de despliegue: llama.cpp (soporte Qwen4 desde el PR #33626 en adelante), con backend compatible con endpoints.
- El tamaño del repositorio es de 98,6 GB, incluyendo los tres archivos GGUF y los artefactos auxiliares.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LangCohesive-v3.7-GGUF (este) | 56.376 millones (MoE, ~3B activos) | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56.376 millones (MoE, ~3B activos) | no disponible en la información | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B-LangCohesive-v3.7 (BF16) | 56.376 millones (MoE, ~3B activos) | 262.144 | Apache 2.0 | Hugging Face (pesos BF16) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del ajuste fino; se recomienda evaluar en el dominio de despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking no garantiza corrección factual.
- Las cuantizaciones de 3 bits (IQ3_S, IQ3_XXS) pueden degradar tareas de razonamiento complejo frente a Q4_K_M-Pro, aunque el autor reporta empate en MMMLU-JA.
- El modelo está ajustado para 13 idiomas; otros idiomas pueden presentar deriva o menor calidad.
- El contexto de 262K requiere caché KV q8_0 y hardware con VRAM suficiente; en GPU de 16 GiB el contexto efectivo se reduce a 8-16K.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.
- El rendimiento de decodificación citado (186-200 tok/s) corresponde a una RTX 5090 y puede variar según el hardware, la longitud de contexto y la implementación.
- El repositorio incluye artefactos de verificación (manifiestos, checksums, informes de validación) que el autor publica como garantía de integridad; se recomienda verificar los SHA-256 antes de su uso en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: PR #33626 (referenciado en la model card, sin URL directa en la información disponible)
