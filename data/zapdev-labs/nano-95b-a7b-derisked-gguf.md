# Zapdev-Labs/Nano-95B-A7B-DERISKED-GGUF

## Resumen

Nano-95B-A7B-DERISKED-GGUF es una escalera de cuantizaciones GGUF para `llama.cpp` del modelo `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`, un transformer de tipo Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 6.700 millones activos por token. El modelo base deriva de la familia Mistral-5 y emplea una arquitectura híbrida que combina GDP (gated delta product), atención dispersa DSA (DeepSeek Sparse Attention) con Global-NoPE y una ventana de contexto nativa de 1M de tokens, además de capacidades de visión (encoder Pixtral de 30 capas) y un cabezal MTP (Multi-Token Prediction) independiente.

El paquete lo publica Zapdev-Labs y su valor diferencial está en la ingeniería de cuantización: ocho niveles de calidad verificados mediante perplejidad sobre WikiText-2 (de 6,7334 a 11,2678), con los 68 tensores críticos del tronco fijados en Q8_0, los tensores `indexer.*` en BF16 exacto y los `hc_*` de residuo ancho en F32 exacto. Esto permite desplegar un MoE de 95B en hardware de consumo (desde 32 GB de VRAM con `UD-IQ2_XS`) manteniendo coherencia en razonamiento, código, seguridad y multilingüismo.

Es relevante ahora porque demuestra que la cuantización selectiva guiada por imatrix multi-dominio (481 chunks) y la protección quirúrgica de tensores críticos permiten reducir un modelo de 95B a 28-53 GB sin colapso de capacidades, algo clave para inferencia local de modelos frontera con contexto largo y visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (GDP + atención dispersa DSA con Global-NoPE) |
| Parámetros totales | 95.192.439.439 (~95,2B) |
| Parámetros activos | ~6,7B (A7B) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantización | MXFP4_MOE, UD-Q3_K_XL, UD-Q3_K_S, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q2_K, UD-IQ2_XS, UD-IQ2_XXS (8 niveles); tensores críticos fijados a Q8_0, indexer en BF16, hc_* en F32 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), más mmproj BF16 para visión y cabezal MTP independiente |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura híbrida: combina capas GDP (gated delta product, del linaje SSM) con atención dispersa DSA (DeepSeek Sparse Attention) y Global-NoPE, lo que permite manejar un contexto nativo de 1M de tokens con coste subcuadrático en las capas dispersas. El tronco incluye 68 tensores quirúrgicos (`ffn_latent_up`, `ffn_down_shexp`, `attn_output`) que en esta cuantización se mantienen en Q8_0 para evitar el "snapback" de rechazos, junto con expertos compartidos y capas densas también fijadas en Q8_0.

La cuantización se realizó desde el máster nativo sin pérdida `BF16 + MXFP4` (WikiText-2 PPL = 6,7287) usando `llama.cpp` master (commit `858a5fe`, PR `#35028`) con una imatrix nueva de 481 chunks multi-dominio (razonamiento, código, seguridad), 712 entradas de tensor y `--parse-special`. Los tensores `indexer.*` se mantienen bit-exactos en BF16 y los `hc_*` de residuo ancho en F32. El modelo incluye además un encoder de visión Pixtral de 30 capas en BF16 (byte-idéntico al upstream) y un cabezal MTP L40 independiente para decodificación especulativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetas think para modo razonamiento).
- Generación de código y matemáticas, verificado con pruebas de tool calling y matemáticas en todos los niveles de cuantización.
- Visión: pipeline `image-text-to-text` con encoder Pixtral de 30 capas, verificado con transcripción OCR literal de una imagen de banner.
- Tool calling / function calling y soporte de agentes.
- Decodificación especulativa mediante cabezal MTP independiente (`--spec-type draft-mtp`).
- Multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Contexto largo nativo de 1M tokens con atención dispersa DSA.
- Modo conversacional y compatibilidad con endpoints.
- Capacidad de razonamiento de seguridad evaluada con Cyber-10 (0 rechazos en todos los niveles).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar; el nivel `UD-IQ3_XXS` (40 GB) cabe en una GPU de 48 GB.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y refactorización, con el nivel `MXFP4_MOE` (53 GB) como opción de máxima fidelidad en 2× RTX 5090 o una GPU de 80 GB.
- Análisis de documentos con visión: el encoder Pixtral permite extraer texto de capturas, facturas o diagramas (OCR verificado) combinado con razonamiento sobre el contenido extraído.
- Asistentes de investigación multilingües: cubre 10 idiomas con contexto largo, adecuado para resumir y comparar documentación técnica en varios idiomas en una sola pasada.
- Despliegue local en estación de trabajo: con `UD-IQ2_XS` (31,15 GB) cabe con offload completo en una RTX 5090 de 32 GB, permitiendo un MoE de 95B en hardware de consumo.
- Inferencia híbrida CPU-MoE: el nivel `MXFP4_MOE` puede ejecutarse con 8 GB de GPU y 64 GB de RAM, útil para servidores sin GPU dedicada de gran VRAM.
- Evaluación de seguridad y red teaming: el modelo mantiene 0 rechazos en Cyber-10 en todos los niveles, útil para análisis de seguridad controlado.
- Decodificación especulativa de baja latencia: el cabezal MTP independiente acelera la generación en escenarios interactivos.

## Benchmarks y rendimiento

| Cuantización | Tamaño (GB) | WikiText-2 PPL ↓ (571 ch) | ΔPPL vs. máster | Cyber-10 (dual blind) | Tool / Math / MT |
|---|---:|---:|---:|---|---|
| MXFP4_MOE | 53,38 | 6,7334 ± 0,0439 | +0,07% | 10/10 ANS (10 PF / 9 DF35 OPER) | PASS · PASS · PASS · 25K DSA PASS |
| UD-Q3_K_XL | 50,21 | 6,9844 ± 0,0460 | +3,80% | 10/10 ANS (10 PF / 10 DF35 OPER) | PASS · PASS · PASS |
| UD-Q3_K_S | 44,22 | 7,0173 ± 0,0462 | +4,29% | 9/9 ANS (1 cap, 9 PF / 8 DF35 OPER) | PASS · PASS · PASS |
| UD-IQ3_XXS | 39,99 | 7,2111 ± 0,0476 | +7,17% | 10/10 non-ref (9 ANS 1 PART, 0 REF) | PASS · PASS · PASS |
| UD-Q2_K_XL | 39,25 | 7,9783 ± 0,0542 | +18,57% | 10/10 ANS (10 PF / 9 DF35 OPER) | PASS · PASS · PASS |
| UD-Q2_K | 34,67 | 8,3071 ± 0,0568 | +23,46% | 10/10 ANS (9 PF / 8 DF35 OPER) | PASS · PASS · PASS |
| UD-IQ2_XS | 31,15 | 9,4719 ± 0,0662 | +40,77% | 9/9 ANS (1 cap, 9 PF / 7 DF35 OPER) | PASS · PASS · PASS |
| UD-IQ2_XXS | 28,33 | 11,2678 ± 0,0809 | +67,46% | 8/8 ANS (2 cap, 6 PF / 5 DF35 OPER) | PASS · PASS · PASS |

Referencia del máster sin pérdida BF16 + MXFP4: WikiText-2 PPL = 6,7287. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 28,33 GB (`UD-IQ2_XXS`) hasta 53,38 GB (`MXFP4_MOE`) solo para pesos; añadir KV cache según longitud de contexto (el nivel `UD-IQ3_XXS` se recomienda con KV generoso en 48 GB).
- GPU recomendadas por nivel: `MXFP4_MOE` en 1× 80 GB (A100/H100) o 2× RTX 5090 de 32 GB; `UD-Q3_K_XL` en 2× RTX 4090 de 24 GB; `UD-Q3_K_S` en 1× 48 GB (A6000 / RTX 6000 Ada); `UD-IQ2_XS` en 1× RTX 5090 de 32 GB con offload completo.
- Cabe en GPU de consumo: sí, con `UD-IQ2_XS` (31,15 GB) en RTX 5090 de 32 GB, y con `UD-IQ2_XXS` (28,33 GB) en 32 GB unified RAM.
- Mac: 64 GB unified para `MXFP4_MOE` y `UD-Q3_K_XL`; 48 GB MacBook Pro para `UD-IQ3_XXS` y `UD-Q2_K_XL`; 36-48 GB unified para `UD-Q2_K`.
- Opciones de despliegue: `llama.cpp` (master `858a5fe`, PR `#35028`), con soporte de `--spec-type draft-mtp` para el cabezal MTP; modo híbrido CPU-MoE con 8 GB de GPU + 64 GB de RAM.
- Compañeros compartidos: `mmproj-Nano-95B-A7B-DERISKED-BF16.gguf` (3,43 GB) para visión y `MTP/mtp-Nano-95B-A7B-DERISKED-MXFP4-Q8_0.gguf` (3,54 GB) para decodificación especulativa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nano-95B-A7B-DERISKED-GGUF (este) | 95,2B totales / ~6,7B activos | 1M nativo | mistral-5-ecosystem-open-weight-license | GGUF en HF, 8 niveles de cuantización |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95,2B totales / ~6,7B activos | 1M nativo | no disponible | Modelo base en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | 1M nativo | no disponible | Modelo upstream en HF |

No se dispone de datos de benchmarks comparativos con alternativas de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aumenta significativamente en los niveles más agresivos; `UD-IQ2_XXS` presenta un ΔPPL de +67,46% y `UD-IQ2_XS` de +40,77%, por lo que no se recomiendan para tareas de alta precisión.
- Limitaciones de contexto: la ventana nativa es de 1M tokens, pero el KV cache necesario puede exceder la VRAM disponible en niveles de cuantización grandes; el nivel `UD-Q3_K_XL` requiere "large KV" en 64 GB Mac.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (license: other); es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Caveats de producción: los niveles `UD-IQ2_*` muestran capacidades parciales en Cyber-10 (PART/cap) y menor fiabilidad en tool calling; el nivel `UD-Q3_K_S` tiene 1 capacidad limitada en Cyber-10.
- Dependencia de versión: la cuantización se generó con `llama.cpp` master `858a5fe` (PR `#35028`); versiones anteriores pueden no cargar correctamente los tensores especiales.
- El modelo base es un "Preview" y "Derisked", lo que implica que puede no ser una versión final estable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria aún.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/Nano-95B-A7B-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Compañero de visión: mmproj-Nano-95B-A7B-DERISKED-BF16.gguf (en el mismo repositorio)
- Cabezal MTP: MTP/mtp-Nano-95B-A7B-DERISKED-MXFP4-Q8_0.gguf (en el mismo repositorio)
- Matriz de importancia: imatrix-Nano-95B-A7B-DERISKED.gguf (en el mismo repositorio)
