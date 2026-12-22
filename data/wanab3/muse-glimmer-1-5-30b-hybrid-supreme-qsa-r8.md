# WANAB3/Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA-R8

## Resumen

Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA-R8 es un derivado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario WANAB3. Combina una ablación quirúrgica de los mecanismos de rechazo (abliterated, uncensored) con un indexador de atención dispersa propio denominado QSA-R8 v2, entrenado desde cero con ratio de compresión 8 (block_size=8, topk=256) para habilitar inferencia con contexto de 1M de tokens en configuraciones de doble GPU AMD Radeon AI PRO R9700.

El modelo se distribuye en cinco paquetes de cuantización propietarios denominados Radiance (.rad), con distintos equilibrios de calidad, velocidad y memoria KV: desde una variante BF16 sin pérdida (46,90 GiB) hasta variantes de 4 bits (21,74 GiB) con decodificación especulativa DFlash-2. El autor reporta mejoras de KLD de entre 2,57x y 9,27x frente a la cuantización QAD-INT4 oficial de Meta, manteniendo precisión cercana a BF16 en tareas de razonamiento matemático y NIAH multi-aguja.

La relevancia del modelo radica en su enfoque de ingeniería: demuestra que es posible reducir a la mitad el coste de memoria y ancho de banda de la atención KV mediante un indexador disperso entrenado desde cero, sin sacrificar calidad medible, y ejecutar sesiones completas de 1M de tokens en hardware AMD de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención completa NoPE en 13 capas (L03, L07, ..., L51) e indexador de atención dispersa QSA-R8 v2 |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; el nombre indica 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M de tokens (sesiones completas de 1M en VRAM según el autor) |
| Tipos de cuantizacion | BF16-X12 (sin pérdida), IQ5R-V4-MCKP, IQ4R-V4-MCKP, DIRECT_LUT4 Ultra v2, todas en formato propietario Radiance (.rad) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio transformers) y paquetes Radiance (.rad) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B, un transformer multimodal con 13 capas de atención completa sin codificación posicional (NoPE) distribuidas en las capas L03, L07, ..., L51. Sobre esta base, el autor aplica dos modificaciones principales. Primero, una ablación quirúrgica ponderada por curvatura de cinco dominios (5dom_rho1_a20_1p) en FP64, que modifica únicamente 70 tensores (o_proj y down_proj en L13..L47, con alpha_eff=2.000 y desplazamiento de Frobenius del 2,07% al 5,79%), dejando intactos embeddings, lm_head, encoder de visión, proyecciones Q/K/V/gate/up y las capas L00..L12 y L48..L51. El PPL held-out en BF16 antes de cuantizar es 4,1431 frente a 4,1423 del modelo original (+0,02% sobre 33.342 tokens).

Segundo, se incorpora un indexador QSA-R8 v2 entrenado desde cero (sin pesos externos), inicializado mediante SVD truncada de las proyecciones q_proj/k_proj del profesor BF16 congelado y destilado sobre contextos multi-dominio y NIAH multi-aguja sintéticos de 16K, 32K, 64K y 128K (52 secuencias de entrenamiento, 2,59M tokens, 800-1.000 pasos por capa). El autor reporta un 95,63% del oráculo teórico ratio=8, un 99,13% de acierto de bloque en NIAH multi-aguja (12K-128K) y 14/14 en NIAH multi-profundidad en vivo de 12K a 516K, reduciendo a la mitad la memoria de kv_qsa_bkey, el número de bloques y el ancho de banda de escaneo a 1M. Los paquetes Radiance emplean cuantización Fisher-MCKP, GPTQ cd=2 en I8 para lm_head y atención I8 con Split-K=4, además de un borrador DFlash-2 de 5 capas con decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión y proyector intactos tras la ablación.
- Razonamiento matemático (el autor reporta 12/12 en AIME 2024 para la variante IQ4R-V4-MCKP + I8-Head).
- Recuperación de información en contexto largo: NIAH multi-aguja y multi-profundidad verificado de 12K a 516K.
- Modo sin censura (abliterated): se eliminan los mecanismos de rechazo del modelo base.
- Decodificación especulativa mediante el borrador DFlash-2 de 5 capas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y librería transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 1M y el modo conversacional lo permiten.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o bases de código de hasta 1M de tokens en una sola pasada, aprovechando el indexador QSA-R8 v2 que reduce el coste de atención KV a la mitad y permite mantener sesiones completas de 1M en VRAM (2,3-2,8M tokens KV BF16 por tarjeta según variante).
- Atención al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 1M y al pipeline conversacional; la variante DIRECT_LUT4 Ultra v2 ofrece 365 tok/s de media en single-stream para baja latencia.
- Generación de código en producción: el modelo base es multimodal y de propósito general; puede integrarse en pipelines que requieran razonamiento sobre repositorios completos, aunque no se documenta soporte explícito de tool calling.
- Razonamiento matemático y científico: la variante IQ4R-V4-MCKP + I8-Head reporta 12/12 en AIME 2024 con 22,94 GiB, adecuada para entornos con VRAM limitada que necesiten precisión matemática alta.
- Investigación en seguridad y alineación: al ser una versión abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo base original.
- Evaluación de cuantización y atención dispersa: los cinco paquetes Radiance con métricas KLD, Top-1 y PPL documentadas permiten reproducir experimentos de compresión y comparar con QAD-INT4 oficial.
- Despliegue en hardware AMD profesional: diseñado específicamente para 2x AMD Radeon AI PRO R9700 (gfx1201) mediante el repositorio r9700x2-extreme, útil en entornos con ROCm y sin GPUs NVIDIA.
- Procesamiento de imágenes con contexto largo: al conservar el encoder de visión, puede analizar documentos escaneados o imágenes acompañadas de texto extenso.

## Benchmarks y rendimiento

| Metrica | IQ5R-V4-MCKP | IQ4R-V4-MCKP + I8-Head | DIRECT_LUT4 Ultra v2 | QAD-INT4 oficial (W4A16) | BF16 Stock |
|---|---|---|---|---|---|
| Mean KLD | 0,008265 | 0,01520 | 0,02985 | 0,07664 | no disponible |
| Top-1 Agreement | 97,69% | 96,69% | 95,33% | 91,68% | no disponible |
| PPL (delta vs BF16) | +0,35% (4,0664 vs 4,0523) | +0,64% | +1,65% | +4,13% | 4,0523 |
| Hard OSS (de 98) | no disponible | no disponible | 90/98 (91,84%) | 88/98 (89,80%) | 92/98 (93,88%) |
| AIME 2024 | no disponible | 12/12 (100%) | no disponible | no disponible | no disponible |
| 1M cold prefill | 4.591,6 tok/s | no disponible | 5.010,9 tok/s | no disponible | no disponible |
| 1M shared-prefix B=1 | 146,3 tok/s | no disponible | 320,5 tok/s | no disponible | no disponible |
| Memoria (GiB) | 26,51 | 22,94 | 21,74 | no disponible | 46,8 |

Datos adicionales reportados por el autor: DIRECT_LUT4 Ultra v2 alcanza 365,4 tok/s de media en single-stream sobre 9 longitudes (128 a 1M), 324,1 tok/s a 512K (4,50x frente a RTX 5090 Basalt NVFP4) y 5.466,9 tok/s de prefill a 32K. La variante QSA-R8 v2 logra 95,63% del oráculo ratio=8, 99,13% de acierto de bloque en NIAH multi-aguja y 14/14 en NIAH multi-profundidad de 12K a 516K. La cuantización BF16-X12 + QSA-R8 v2 es sin pérdida (error de Frobenius 0,000e+00).

## Requisitos de hardware

- VRAM estimada: entre 21,74 GiB (DIRECT_LUT4 Ultra v2) y 46,90 GiB (BF16-X12) por modelo; el diseño objetivo es 2x AMD Radeon AI PRO R9700, con 16,58-19,09 GiB por tarjeta dedicados a KV BF16 según variante.
- Capacidad KV: 2.338.584 tokens BF16 KV (IQ5R-V4-MCKP), 2.516.512 (IQ4R-V4-MCKP), 2.702.072 (IQ4R + I8-Head) y 2.791.928 (DIRECT_LUT4 Ultra v2), equivalentes a 2,2-2,7 sesiones completas de 1M.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201) con ROCm; el autor compara con RTX 5090 de 32 GB, que no puede ejecutar 1M (OOM).
- Compatibilidad con GPU de consumo: no disponible para NVIDIA consumer; el diseño está orientado a R9700 profesional.
- Opciones de despliegue: repositorio WANAB3/r9700x2-extreme para ROCm; librería transformers para los pesos safetensors; los paquetes .rad son propietarios y requieren el runtime Radiance del autor.
- Latencia y throughput: 365,4 tok/s single-stream medio (DIRECT_LUT4 Ultra v2), 521,4 tok/s en B=16 a 1M (IQ4R-V4-MCKP), 5.466,9 tok/s de prefill a 32K y 5.010,9 tok/s a 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / Hard OSS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA-R8 (DIRECT_LUT4) | 30B (nominal) | 1M | 0,02985 / 90/98 | Apache-2.0 | Hugging Face (56 descargas) |
| Muse-Glimmer-1.5-30B-INT4 (Meta oficial, QAD) | 30B (nominal) | no disponible | 0,07664 / 88/98 | Apache-2.0 (base) | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16 stock) | 30B (nominal) | no disponible | no disponible / 92/98 | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash-2 | 30B (nominal) | no disponible | no disponible | Apache-2.0 | Hugging Face |

El derivado de WANAB3 mejora la cuantización oficial de Meta en KLD (hasta 9,27x menor en IQ5R) y en Hard OSS (90/98 frente a 88/98), con la mitad de memoria KV y soporte de 1M en dos GPUs AMD. Frente al BF16 stock (92/98) queda a 2 problemas de paridad.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso adicionales en producción.
- La ablación modifica 70 tensores en L13..L47 con desplazamiento de Frobenius de hasta 5,79%, lo que puede introducir degradaciones no medidas en dominios fuera de los cinco evaluados.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; los benchmarks se centran en KLD, PPL, NIAH y razonamiento matemático.
- Idiomas soportados no disponibles: no hay confirmación de cobertura multilingüe más allá del inglés inferido de los benchmarks.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los paquetes Radiance (.rad) y el runtime asociado son propietarios del autor; verificar términos de uso antes de desplegar.
- Hardware muy específico: el rendimiento reportado se mide en 2x AMD Radeon AI PRO R9700 con ROCm; en otras GPU los números pueden variar sustancialmente y las variantes de 1M pueden no caber en GPUs de consumo.
- Recuento de parámetros no verificado y repo de 212,5 GB: el tamaño real de pesos y los requisitos de VRAM deben validarse antes de planificar despliegues.
- Comunidad muy pequeña (56 descargas, 0 likes): no hay validación independiente de las métricas reportadas por el autor.
- Etiquetas think: la model card no menciona etiquetas de razonamiento explícitas; el modo de razonamiento matemático se infiere de los resultados en AIME.

## Enlaces

- Hugging Face: https://huggingface.co/WANAB3/Muse-Glimmer-1.5-30B-Hybrid-Supreme-QSA-R8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-DFlash-2
- Cuantización oficial INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio de runtime ROCm: https://github.com/WANAB3/r9700x2-extreme
- Recibo de ablación: hybrid_bake_receipt.json (referenciado en la model card, sin URL directa)
