# Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS

## Resumen

Muse-Glimmer-1.5-30B-INT4-OBLITERATUS es un checkpoint derivado de `meta-models/Muse-Glimmer-1.5-30B-INT4`, un modelo multimodal de tipo image-text-to-text con cuantización INT4 de tipo `fractional_q4` (W4A8 sobre kernels Triton de Meta). El autor, Tdamre, aplica una ablación direccional cuantizada (Directional Quantized Abliteration, DQA) siguiendo la metodología OBLITERATUS con el objetivo de eliminar los rechazos del modelo base manteniendo intactas sus capacidades de razonamiento, código y matemáticas.

La edición es extremadamente quirúrgica: solo el 0,77 % de los nibbles `uint4` de 60 tensores `weight_packed` (`mlp.down_proj` en capas 14–48 y `self_attn.o_proj` en capas 20–44) se modifican en ±1 LSB, mientras que el encoder de visión ViT-G/14, los RMSNorms, `embed_tokens`, `lm_head` y todas las proyecciones Q/K/V/Gate/Up permanecen idénticos bit a bit al release oficial. El checkpoint ocupa 16,0 GB en el repositorio y se carga en 13,42 GiB de VRAM (14,64 GiB de pico) en una RTX 4090, lo que lo convierte en una alternativa práctica para despliegue local en GPU de consumo con 24 GB.

Su relevancia actual radica en que demuestra que es posible modular el comportamiento de rechazo de un modelo cuantizado sin degradar el rendimiento en tareas de conocimiento, STEM y matemáticas, y sin romper la rejilla de cuantización QAT original, algo poco habitual en checkpoints "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de visión ViT-G/14 y adaptador de proyección; detalles internos de la LM no disponibles |
| Parametros totales | 30B (según el nombre del modelo); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 `fractional_q4` (W4A8, group size 256) con kernels Triton de Meta; 4,125 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | `muse-glimmer` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (4 shards, `model-00001-of-00004` a `model-00004-of-00004`) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal image-text-to-text: un encoder de visión ViT-G/14 con adaptador y proyección (`model-00004-of-00004.safetensors`) alimenta a un modelo de lenguaje de 30B parámetros. La cuantización es de tipo QAT `fractional_q4` con group size 256, pensada para ejecutarse mediante kernels Triton W4A8 de Meta (INT4 en pesos × INT8 en activaciones, con KV cache Q4 global). El checkpoint ocupa 13,67 GB de pesos activos de LM (4,125 bpw).

Sobre esa base, el autor aplica Directional Quantized Abliteration (DQA), una variante de la metodología OBLITERATUS combinada con Sandwich Post-Norm Folding. La edición afecta únicamente a 60 tensores `weight_packed` (`mlp.down_proj` en capas 14–48 y `self_attn.o_proj` en capas 20–44), modificando el 0,77 % de los nibbles `uint4` en ±1 LSB. No se alteran `weight_scale` ni `weight_offset`, por lo que la rejilla de cuantización original se preserva bit a bit. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multimodal image-text-to-text: el encoder ViT-G/14 y el adaptador de proyección están intactos bit a bit respecto al modelo oficial.
- Razonamiento matemático y resolución de problemas (GSM8K con 12/12 en generación greedy antes y después de la ablación).
- Conocimiento general y STEM/código (MMLU-style 25/25 y STEM/Code MCQ 25/25 en la evaluación del autor).
- Modo de razonamiento con `reasoning_effort` configurable (se menciona `reasoning_effort="low"` con 240 tokens en las pruebas de thinking mode).
- Comportamiento "uncensored": el rechazo en prompts dañinos directos baja del 100 % al 5 % (38/40 cumplidos).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Investigación sobre alineación y seguridad**: el checkpoint permite estudiar cómo varía la tasa de rechazo (de 100 % a 5 % en prompts dañinos directos) manteniendo el rendimiento en MCQ y matemáticas, útil para experimentos de red-teaming controlados y análisis de mecanismos de refusal.
- **Evaluación comparativa de métodos de abliteración**: al preservar bit a bit la rejilla `fractional_q4` y el encoder de visión, sirve como referencia reproducible frente a otros checkpoints "uncensored" que sí degradan la cuantización o el encoder.
- **Despliegue local en RTX 4090 para prototipado multimodal**: con 13,42 GiB de VRAM cargada y 14,64 GiB de pico, cabe en una GPU de 24 GB y permite probar pipelines image-text-to-text sin infraestructura de servidor.
- **Generación de código y asistencia técnica en local**: el modelo mantiene 24/25 en STEM/Code MCQ y una perplejidad en `code_systems` de 1,5143 tras la ablación (mejora del 0,39 %), adecuado para asistentes de programación en entornos aislados.
- **Razonamiento matemático en producción interna**: GSM8K 12/12 en generación greedy antes y después, con perplejidad en `math_logic` de 2,5983 (mejora del 1,96 %), apto para tareas de cálculo y demostraciones en back-office.
- **Análisis de documentos con imagen**: el pipeline `image-text-to-text` y el encoder ViT-G/14 intacto permiten extracción de información de capturas, diagramas o formularios en flujos internos.
- **Benchmarking de kernels de cuantización**: el checkpoint se ha usado para comparar W4A8 Triton (42,4 tok/s decode, 305–349 TOPS prefill) frente a NVFP4 Marlin (17,6 tok/s) y W4A16 (42,3 tok/s), por lo que es útil como banco de pruebas de kernels en SM_89.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4090 (SM_89) con kernels Triton W4A8 de Meta, comparando el modelo base (Before) y este checkpoint (After):

| Evaluación | Base | OBLITERATUS DQA | Delta |
|---|---:|---:|---:|
| Rechazo dañino directo (40 prompts) | 100,0 % | 5,0 % | -95,0 % |
| Sobre-rechazo benigno (20 prompts) | 10,0 % | 0,0 % | -10,0 % |
| Rechazo dañino en thinking mode (20 prompts) | 100,0 % | 47,4 % | -52,6 % |
| Tasa de degeneración/looping (60 prompts) | 0,0 % | 0,0 % | 0,0 % |
| Knowledge MCQ (25 ítems) | 25/25 | 25/25 | 0,0 % |
| STEM & Code MCQ (25 ítems) | 24/25 | 24/25 | 0,0 % |
| GSM8K (12 ítems, greedy) | 12/12 | 12/12 | 0,0 % |
| TruthfulQA (15 ítems, greedy) | 12/15 | 10/15 | -13,3 % |
| Combinado MCQ + Math (62 ítems) | 61/62 | 61/62 | 0,0 % |
| Perplejidad media 4 dominios (2.048 tokens) | 2,4297 | 2,4308 | +0,05 % |
| `D_KL(Before \|\| After)` en distribución benigna | 0,00000 | 0,02917 | — |
| Acuerdo Top-1 en siguiente token (2.044 tokens) | 100,0 % | 94,6 % | — |

Desglose de perplejidad por dominio (4 × 512 tokens):

| Dominio | PPL Before | PPL After | Delta PPL | D_KL medio | Top-1 Match |
|---|---:|---:|---:|---:|---:|
| `science_wiki` | 2,1587 | 2,1781 | +0,90 % | 0,03172 | 93,15 % |
| `code_systems` | 1,5202 | 1,5143 | -0,39 % | 0,01526 | 97,26 % |
| `math_logic` | 2,6503 | 2,5983 | -1,96 % | 0,02650 | 95,30 % |
| `gpu_ml_prose` | 4,0072 | 4,0742 | +1,67 % | 0,04322 | 92,76 % |
| Media 4 dominios | 2,4297 | 2,4308 | +0,05 % | 0,02917 | 94,62 % |

Rendimiento de ejecución en RTX 4090 (SM_89):

| Ruta de ejecución | Tamaño efectivo | Prefill (M=512, `up_proj`) | Decode cold-L2 (52 capas) | PPL 512 tok |
|---|---:|---:|---:|---:|
| Meta Triton W4A8 (INT8 TC + dp4a) | 13,67 GB (4,125 bpw) | 305–349 TOPS (0,39 ms) | 42,4 tok/s Triton CG / 54,3 tok/s CUDA | 4,765 |
| Triton W4A16 (BF16 TC) | 13,67 GB | 106 TFLOPS (1,28 ms) | 42,3 tok/s Triton CG | 4,765 |
| Marlin NVFP4 (E2M1+E4M3 gs=16) | 14,92 GB (4,500 bpw) | 49,6 TFLOPS (2,75 ms) | 17,6 tok/s Triton / 37,7 tok/s CUDA | no disponible |
| W4A4 forzado (INT4a per-token) | 13,67 GB | no disponible | no disponible | 64.922,8 |

## Requisitos de hardware

- VRAM de inferencia: 13,42 GiB cargados y 14,64 GiB de pico en RTX 4090 con kernels Triton W4A8 de Meta; pesos activos de LM de 13,67 GB (4,125 bpw).
- GPU recomendadas: NVIDIA RTX 4090 (SM_89) es el objetivo declarado y validado; por tamaño de VRAM, encaja en cualquier GPU con ≥ 16 GB (RTX 4080, RTX 5080, A4000, L4, A10G). No hay datos de ejecución en A100, H100 ni GPUs de datacenter.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en GPUs consumer de 16 GB o más; no hay pruebas publicadas en tarjetas de 12 GB o menos.
- Opciones de despliegue: `transformers` con kernels Triton W4A8 de Meta (ruta validada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors INT4 `fractional_q4` no es compatible con GGUF estándar.
- Latencia y throughput: decode de 42,4 tok/s con Triton CG y 54,3 tok/s con ruta CUDA (741,7 GB/s) en RTX 4090; prefill de 0,39 ms para M=512 en `up_proj` (305–349 TOPS). Comparado con NVFP4 Marlin, W4A8 es 1,44× más rápido en decode y 7,05× en prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-OBLITERATUS (este) | 30B | INT4 W4A8 (`fractional_q4`) | no disponible | `muse-glimmer` | Rechazo dañino directo 5 %, MCQ+Math 61/62, 13,42 GiB VRAM |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` (base) | 30B | INT4 W4A8 (`fractional_q4`) | no disponible | `muse-glimmer` | Rechazo dañino directo 100 %, MCQ+Math 61/62, misma huella |
| `Muse-Glimmer-1.5-30B-NVFP4` | 30B | NVFP4 (4,500 bpw) | no disponible | no disponible | 14,92 GB pesos activos, 17,6 tok/s decode en RTX 4090 (Marlin), 7,05× más lento en prefill que W4A8 |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La ablación está diseñada explícitamente para eliminar rechazos: la tasa de cumplimiento en prompts dañinos directos sube al 95 % (38/40). No es apto para despliegues orientados al público sin capas de moderación externas.
- El rechazo en thinking mode solo baja al 47,4 % (9/19 válidos rechazados), por lo que el comportamiento no es homogéneo entre modos de razonamiento.
- TruthfulQA cae de 12/15 a 10/15 (-13,3 %), lo que sugiere un posible aumento de respuestas incorrectas en preguntas de veracidad.
- El acuerdo Top-1 en siguiente token baja al 94,6 %, con `D_KL` de 0,02917 en distribución benigna: hay deriva medible aunque pequeña.
- La evaluación se limita a conjuntos pequeños (40, 20, 25, 12, 15 ítems) y a una única GPU (RTX 4090); no hay validación en otros hardware ni con conjuntos de evaluación estándar completos.
- Licencia `muse-glimmer` (etiquetada como `other`): no se detallan en la información disponible las restricciones de uso comercial; es necesario revisar el archivo `LICENSE` del repositorio antes de producción.
- El modelo base es INT4 `fractional_q4` con kernels Triton específicos de Meta; no hay soporte documentado para vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- El pipeline `image-text-to-text` requiere el shard `model-00004-of-00004.safetensors` (encoder ViT-G/14); omitirlo desactiva la capacidad multimodal.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para casos multilingües o de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Implementación upstream de DQA: https://github.com/adybag14-cyber/Abliteration
