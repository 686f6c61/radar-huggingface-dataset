# Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom

## Resumen
Hy4.1-Flash-INT4-Halogen-Loom es un repositorio de pesos preparados (no un checkpoint de Transformers ni un GGUF) derivado de la cuantización calibrada `tencent/Hy4.1-flash-INT4` del modelo `tencent/Hy4.1-flash`, publicado por el usuario Quat3rnion. Los pesos están empaquetados para el programa Loom 0.3.0 del proyecto `peonist-ai/textiles` y apuntan específicamente a hardware AMD Strix Halo (`gfx1151`, 128 GiB de memoria unificada), por lo que su uso está atado a ese stack y no a un runtime genérico.

El modelo base es un MoE con MLA (atención multi-cabeza latente) y 41 capas de expertos (512 expertos por capa, top-16), cuantizado en INT4 grupo-128 para los expertos y con una mezcla heterogénea de cuantizaciones para el resto de componentes. El repositorio ocupa 206 GiB en disco (221,1 GB según el tamaño reportado por Hugging Face), pero solo 91,2 GiB quedan residentes en RAM gracias a las tablas Engram respaldadas por fichero.

Es relevante porque ejemplifica una técnica poco común: preparación de pesos con precisión mixta (Q4_0, LDS12-HT5 trellis de 12 bits, BF16 pre-troceado) y decodificación especulativa con cabezal borrador DFly2.1 integrada en los propios ficheros. Para desarrolladores fuera de Strix Halo, en cambio, es un artefacto difícilmente utilizable sin adaptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con MLA (atención multi-cabeza latente), 41 capas de expertos, 512 expertos por capa, top-16; incluye componentes Engram (tablas n-gram) y cabezal borrador DFly2.1 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (la configuración top-16 sobre 512 expertos no permite derivarlos sin datos de tamaño) |
| Longitud de contexto | no disponible (`prefill_capacity=8192` en los pesos densos pre-troceados) |
| Tipos de cuantización | INT4 grupo-128 simétrica (expertos LatentMoE), Q4_0 (lm_head, dense/atención, cabezal DFly2.1), LDS12-HT5 Exact-Viterbi 12-bit LDS-LUT Hadamard-Transform Trellis (proyecciones seleccionadas), BF16/F32 (atención KV, router, gates iHC, RMSNorms), BF16 `n16` pre-troceado (prefill) |
| Idiomas soportados | no disponibles |
| Licencia | Tencent-Hy-License-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (12 ficheros bajo `parameter/`), no apto para Transformers ni GGUF |

## Arquitectura y entrenamiento
La arquitectura base combina Mixture-of-Experts con Multi-Head Latent Attention: 41 capas de expertos de 512 unidades con enrutado top-16, además de proyecciones `attn_kv_a`, `attn_q_a`, `idx_q` y `idx_k` propias de MLA y del mecanismo de indexación. Sobre esa base, el autor aplica una cuantización mixta por tipo de tensor: INT4 grupo-128 en los expertos agrupados en tiles, Q4_0 en las capas densas y en `lm_head`, un esquema trellis de 12 bits con transformada de Hadamard (`LDS12-HT5`) en `kv_b_k`/`kv_b_v`, `routed_down`/`routed_up`, `blk.0.*`, `attn_q_a`, `idx_q` y las proyecciones `v`/`k` de Engram, y BF16/F32 sin cuantizar en `attn_kv_a`, `router_w`, `idx_k`, `idx_head_w`, gates iHC y RMSNorms.

Incluye además dos componentes diferenciales. Por un lado, un módulo de decodificación especulativa DFly2.1 (bloque-paralelo, `draft_depth=7`, emparejado con un anillo de carry 6-gram) en `dfly.safetensors`. Por otro, tablas Engram de n-gramas (`engram_{1,11,21,31}.safetensors`, 118 GiB) respaldadas por fichero y leídas mediante `experimental.hal.file.read_indirect`, de modo que no consumen RAM residente. Los pesos densos y MLA se ofrecen también pre-troceados en bloques `n16` BF16 para GEMM de prefill (`T >= 17`). No hay información disponible en la ficha sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto autoregresiva en modo servidor mediante el programa Loom 0.3.0 (pipeline `text-generation`).
- Prefill optimizado para lotes/secuencias de al menos 17 tokens, con capacidad de prefill de 8192.
- Decodificación especulativa integrada mediante el cabezal DFly2.1 y su anillo de carry 6-gram.
- Memoria aumentada por n-gramas mediante las tablas Engram respaldadas por fichero, con caché de disco y de prefijo.
- Soporte de cuantización mixta de precisión controlada por tipo de tensor (INT4, Q4_0, LDS12-HT5, BF16, F32).
- Capacidades multilingües: no disponibles.
- Tool calling, function calling, agentes, visión, audio y modo "thinking": no disponibles en la información proporcionada.

## Casos de uso
- Despliegue local en un equipo AMD Strix Halo (`gfx1151`, 128 GiB de memoria unificada): el repositorio está preparado específicamente para ese SoC y permite servir el modelo con 91,2 GiB residentes en RAM en lugar de cargar los 206 GiB completos.
- Inferencia en un solo nodo de memoria unificada sin GPU discreta: al aprovechar la memoria unificada del SoC y mantener las tablas Engram en NVMe, se evita la necesidad de una GPU con VRAM dedicada.
- Servicio de baja concurrencia con decodificación especulativa: el cabezal DFly2.1 con profundidad de borrador 7 y anillo de carry 6-gram está pensado para reducir la latencia de decodificación en generación interactiva.
- Prefill de contextos largos en un único nodo: los pesos `dense_pf.safetensors` pre-troceados en `n16` BF16, con `prefill_capacity=8192`, están orientados a GEMM de prefill rápidos cuando el prompt supera 17 tokens.
- Evaluación de la cuantización mixta INT4/Q4_0/LDS12-HT5 frente al modelo base: el repositorio permite reproducir la comparativa de calidad del programa Loom frente a `tencent/Hy4.1-flash-INT4` en el mismo hardware.
- Integración en pipelines de investigación con `peonist-ai/textiles`: el instalador `tools/install.py Quat3rnion/hy41-flash` permite montar el peso y el programa en un directorio local para experimentos reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única cifra de rendimiento mencionada en la model card es `46,2 TF/s` en GEMM de prefill con los pesos densos pre-troceados (`T >= 17`, `prefill_capacity=8192`), que es una cifra de kernel y no una métrica de calidad del modelo. La model card remite a `programs/Quat3rnion/hy41-flash/README.md` para métricas de calidad y benchmarks completos, no incluidos en la información proporcionada.

## Requisitos de hardware
- Memoria: 206 GiB en disco para los 12 ficheros de `parameter/`; 91,2 GiB residentes en RAM en ejecución (las tablas Engram de 118 GiB se leen desde almacenamiento local NVMe y no cuentan como RAM residente).
- Hardware objetivo: AMD Strix Halo, arquitectura `gfx1151`, 128 GiB de memoria unificada. Es el único target documentado.
- GPU discretas (A100, H100, RTX 4090): no soportadas de forma documentada. Con 91,2 GiB de memoria residente, ninguna GPU de consumo con 24 GiB o menos podría cargar el modelo completo en su forma actual.
- Despliegue: exclusivamente mediante el programa Loom 0.3.0 de `peonist-ai/textiles`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el formato no es GGUF ni un checkpoint de Transformers.
- Almacenamiento: disco local NVMe recomendado por la model card para las tablas Engram.
- Latencia y throughput: no disponibles, salvo la cifra de kernel de `46,2 TF/s` en prefill.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantización | Formato | Licencia | Target de hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom | MoE + MLA de 41 capas, 512 expertos top-16 | Mixta: INT4 g128, Q4_0, LDS12-HT5, BF16/F32 | safetensors preparados para Loom | Tencent-Hy-License-1.0 | AMD Strix Halo (`gfx1151`) | 0 descargas, 3 likes; repo propio |
| tencent/Hy4.1-flash-INT4 | MoE + MLA (base del anterior) | INT4 calibrado oficial | Checkpoint oficial | Tencent-Hy-License-1.0 | No especificado | Modelo oficial en Hugging Face |
| tencent/Hy4.1-flash | MoE + MLA (modelo base) | BF16/pesos originales | Checkpoint oficial | Tencent-Hy-License-1.0 | No especificado | Modelo oficial en Hugging Face |

Los tres son la misma familia; no se dispone de datos para comparar con alternativas de otros fabricantes de la misma categoría.

## Limitaciones y advertencias
- El repositorio no es un checkpoint de Transformers ni un GGUF: no se puede cargar con `AutoModel`, vLLM, llama.cpp ni Ollama sin un programa Loom compatible.
- Requiere hardware AMD Strix Halo (`gfx1151`) con 128 GiB de memoria unificada. En cualquier otro hardware el código de la model card no ofrece garantías.
- Las tablas Engram suman 118 GiB y dependen de lectura indirecta desde almacenamiento local: la model card recomienda almacenamiento NVMe local. En almacenamiento lento la latencia de generación se degradará.
- Licencia Tencent-Hy-License-1.0 ("other"): revisar `TENCENT-HY-LICENSE.txt` antes de cualquier uso comercial. No se ha verificado en la información proporcionada si permite uso comercial.
- La model card no documenta idiomas soportados, contexto máximo, número de parámetros ni evaluación de calidad; no es posible dimensionar su huella de alucinación o de sesgos a partir de la información disponible.
- El repositorio tiene 0 descargas y 3 likes, con fecha de creación 24/12/2026 y última actualización 25/12/2026: es un artefacto recién publicado y de autoría individual, sin validación externa conocida.
- La calidad de la cuantización mixta (INT4, Q4_0, LDS12-HT5) frente al modelo base no está cuantificada en la información proporcionada.
- Los ficheros de expertos (74 GiB) y el prefill BF16 pre-troceado (12 GiB) elevan el espacio en disco a 206 GiB; el flujo de instalación del instalador debe prever ese espacio.

## Enlaces
- Repositorio de pesos: https://huggingface.co/Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom
- Licencia: https://huggingface.co/Quat3rnion/Hy4.1-Flash-INT4-Halogen-Loom/blob/main/TENCENT-HY-LICENSE.txt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Cuantización base: https://huggingface.co/tencent/Hy4.1-flash-INT4/tree/2e1120e7a523a05f1092f066e565e0b55c6e887b
- Proyecto textiles: https://github.com/peonist-ai/textiles
- Programa Loom del modelo: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/hy41-flash
- Instrucciones de servicio: https://github.com/peonist-ai/textiles/blob/main/programs/Quat3rnion/hy41-flash/README.md
