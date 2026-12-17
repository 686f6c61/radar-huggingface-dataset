# shisuiki/Qwen4-35B-A3B-DFly2

## Resumen

Qwen4-35B-A3B-DFly2 es un modelo borrador (drafter) de decodificación especulativa publicado por el usuario shisuiki, diseñado específicamente para acelerar la inferencia del modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo completo: se trata de un componente auxiliar de 447,34 M de parámetros en BF16 que propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de verificación necesarios para generar la misma salida.

La versión v2 (arquitectura R2-Lean-445M) introduce un bus HyperConnection de tres flujos (HC3), cuatro capas block-parallel con atención cruzada hacia las capas QSA [23, 27, 31, 35] del modelo objetivo, y una etapa secuencial AttentiveCorrection que atiende a la capa QSA L39. Su rasgo más distintivo es que opera con 0 B/token de caché KV de borrador, frente a los 1.024 B/token del MTP nativo de una capa y los 5.120 B/token del DFlash2 de cinco capas.

Es relevante ahora porque la decodificación especulativa se ha convertido en la técnica estándar para reducir la latencia de modelos MoE grandes en producción, y este drafter demuestra que se puede obtener una aceptación de tokens superior a la del MTP oficial sin coste adicional de memoria de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | R2-Lean-445M: bus HC3 de 3 flujos, 4 capas block-parallel (block_size = 8, γ = 7) con atención cruzada a QSA [23, 27, 31, 35], más etapa secuencial AttentiveCorrection con FFN I_hc = 4.096 que atiende a QSA L39 |
| Parametros totales | 447.341.584 (447,34 M) en BF16 |
| Parametros activos | No disponible (no es un modelo MoE; es un drafter denso sobre un objetivo MoE) |
| Longitud de contexto | No disponible de forma explícita; el diseño QSA permite coste de atención O(1) hasta 1 M de contexto en el modelo objetivo |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en BF16; el tag q4_dfly2_kv_r2 hace referencia al formato de runtime, no a una cuantización publicada del drafter) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 894,7 MB, 99 tensores) |

## Arquitectura y entrenamiento

El drafter se organiza en tres etapas. La etapa A consume el estado pre-mixer HyperConnection 4×2048 del modelo objetivo y lo proyecta a un bus nativo HC3 de 3×2048 mediante proyecciones compartidas al estilo MTP (fc_hidden / fc_embedding) más un adaptador de bajo rango r = 256 (b3 → HC3), con mask_emb ortogonal por slot y un slot_gate diferenciable. La etapa B consta de cuatro capas GatedResidual HC3 (hc_count = 3, hc_lowrank = 192) con atención Q-gate fusionada (16 cabezas Q, 2 cabezas KV, head_dim = 256, partial_rotary_factor = 0,25, rope_theta = 1e7) y MLP SwiGLU de intermediate_size = 8.192, que atienden de forma cruzada a los pares (K, V) post-RoPE congelados de las capas QSA [23, 27, 31, 35] del objetivo. La etapa C es un mixer HC3 final con FFN SwiGLU de I_hc = 4.096, proyección de tres flujos elevada una vez por bloque, atención cruzada a QSA L39 y KV intra-bloque causal [0..k], seguida de una final_out_norm compartida (Qwen4RMSNorm de dimensión 2048).

La alineación con QSA es clave: el drafter solo lee las entradas (K, V) seleccionadas por el indexador del objetivo (indexer_budget = 2048, indexer_compress_ratio = 4), lo que mantiene el coste de atención constante. El drafter comparte los embed_tokens y el lm_head congelados del modelo objetivo, que no se duplican en el checkpoint. Se entrenó con 3.750 M de tokens procedentes del dataset shisuiki/Qwen4-35B-A3B-Traces v2, compuesto por rollouts en BF16, FP8 y UD-Q8_K_XL. La versión v1 (HC1, 318,87 M de parámetros, 1.830 M de tokens) usa un layout incompatible, por lo que los runtimes que solo soportan HC1 deben fijar revision="v1".

## Capacidades

- Generación de tokens candidatos en modo borrador para decodificación especulativa con ancho de bloque block_size = 8 (1 token ancla más γ = 7 tokens especulativos, AL máximo de 8,0).
- Atención cruzada directa sobre las representaciones (K, V) del modelo objetivo Qwen4-35B-A3B en las capas QSA 23, 27, 31 y 35, más L39 en la etapa de corrección.
- Caché KV de borrador de 0 B/token, lo que elimina el coste de memoria asociado a mantener estado propio entre pasos.
- Corrección atencional secuencial por bloque (AttentiveCorrection) con compuerta por bloque y KV causal intra-bloque.
- Compatibilidad con el runtime shisuiki/honeycomb mediante el backend q4sfuse sobre 1Cat-vLLM.
- No dispone de capacidades propias de generación libre, razonamiento, código, visión, tool calling ni multilingüismo: su única función es proponer tokens para el modelo objetivo.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en producción: integrar el drafter en el pipeline de decodificación especulativa del runtime honeycomb para reducir el número de pasos de verificación por token generado, con una ganancia medida de 4,383 tokens aceptados por paso en el conjunto de seis benchmarks frente a 3,404 de la versión v1.
- Despliegue con restricciones de memoria: al consumir 0 B/token de caché KV de borrador, es adecuado para servir el modelo objetivo con lotes grandes o contextos muy largos donde un MTP nativo (1.024 B/token) o un DFlash2 de cinco capas (5.120 B/token) agotarían la VRAM disponible.
- Razonamiento matemático de alta latencia: en GSM8K y MATH-500 el drafter alcanza AL de 5,512 y 5,509 con T = 1,0, por lo que reduce de forma notable el tiempo hasta el primer token completo en cargas de matemáticas con cadenas de razonamiento largas.
- Generación de código asistida: en HumanEval y MBPP obtiene AL de 5,076 y 4,775, lo que lo hace útil en asistentes de código que generan bloques largos de texto estructurado.
- Agentes con llamadas a herramientas: en el dominio tool_agent alcanza AL de 5,568 en modo greedy, adecuado para bucles de agente con múltiples pasos donde la latencia por turno es crítica.
- Contextos largos con código: en long_code (5K–20K con QSA disperso) mantiene AL de 3,928 en greedy, lo que permite acelerar tareas de edición sobre repositorios extensos sin penalización de memoria de caché.
- Evaluación comparativa de técnicas de decodificación especulativa: los ficheros eval_r2_final_merged.json y eval_r2_vs_mtp1207_endmin.json permiten reproducir la comparación frente al MTP-1207 oficial en una suite sellada de 11 dominios.

## Benchmarks y rendimiento

Los resultados publicados miden la longitud de aceptación (AL), definida como tokens de salida verificados divididos por pasos de verificación, con γ = 7 y AL máximo de 8,0, sobre Qwen4-35B-A3B-FP8 con modo thinking activado y max_new_tokens = 512.

| Dataset | Llamadas | v2 AL, T = 1,0 | v2 AL, greedy | v1 AL (T = 1,0 / greedy) |
|---|---:|---:|---:|---:|
| GSM8K | 32 | 5,512 | 5,358 | 4,199 / 4,553 |
| MATH-500 | 32 | 5,509 | 5,641 | 4,402 / 4,476 |
| AIME 2026 | 30 | 4,160 | 4,337 | 3,409 / 3,585 |
| HumanEval | 32 | 5,076 | 5,198 | 3,913 / 4,300 |
| MBPP | 32 | 4,775 | 4,995 | 3,947 / 4,080 |
| MT-Bench (2 turnos) | 32 | 2,928 | 3,050 | 2,286 / 2,364 |
| Agregado de los 6 | 190 | 4,383 | 4,517 | 3,404 / 3,546 |

Aceptación por slot en v2 con T = 1,0 (s1..s7, agregado de los 6 benchmarks): [81,7; 66,2; 53,5; 44,2; 36,9; 31,3; 26,3] por ciento.

Evaluación en dominios reservados con max_new_tokens = 384:

| Dominio | Llamadas | AL, T = 1,0 | AL, greedy |
|---|---:|---:|---:|
| hard_math | 8 | 4,871 | 5,158 |
| tool_agent | 8 | 4,450 | 5,568 |
| hard_code | 8 | 3,923 | 4,016 |
| long_code (5K–20K QSA disperso) | 8 | 3,661 | 3,928 |

El repositorio incluye además una comparación directa frente al MTP-1207 oficial (eval_r2_vs_mtp1207_endmin.json), pero los valores concretos de esa comparación no están detallados en la información disponible.

## Requisitos de hardware

- VRAM para el drafter: 894,7 MB en BF16 para los pesos (99 tensores). El modelo objetivo Qwen4-35B-A3B debe residir aparte y no está incluido en este repositorio.
- Caché KV de borrador: 0 B/token, por lo que no añade memoria de estado por token de contexto.
- GPU recomendadas: no disponible de forma explícita. El runtime de referencia es shisuiki/honeycomb con backend q4sfuse sobre 1Cat-vLLM, orientado a GPUs de datacenter; no se documenta compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible. El tamaño del drafter (menos de 1 GB) es reducido, pero el requisito dominante es la VRAM del modelo objetivo de 35B.
- Opciones de despliegue: shisuiki/honeycomb (q4sfuse sobre 1Cat-vLLM). No se mencionan vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican medidas de latencia ni de tokens por segundo; el único indicador de rendimiento es la longitud de aceptación (AL) de las tablas anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Caché KV de borrador | AL agregado (6 benchmarks, T = 1,0) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-DFly2 v2 | 447,34 M | 0 B/token | 4,383 | apache-2.0 | Hugging Face (shisuiki) |
| Qwen4-35B-A3B-DFly2 v1 | 318,87 M | No disponible | 3,404 | apache-2.0 | Hugging Face (revision="v1") |
| MTP nativo de 1 capa (Qwen4-35B-A3B) | No disponible | 1.024 B/token | No disponible | No disponible | Incluido en el modelo objetivo |
| DFlash2 de 5 capas | No disponible | 5.120 B/token | No disponible | No disponible | No disponible |

La comparación con MTP-1207 oficial se documenta en el repositorio mediante eval_r2_vs_mtp1207_endmin.json, pero los valores numéricos no están incluidos en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede generar texto por sí solo, requiere el modelo objetivo Qwen4-35B-A3B y un runtime compatible (honeycomb con q4sfuse sobre 1Cat-vLLM).
- Cambio de arquitectura incompatible entre v1 y v2: los runtimes que solo soportan el layout HC1 deben fijar revision="v1"; cargar v2 en un runtime HC1 fallará.
- La aceptación cae de forma marcada en los slots altos (s7 al 26,3 % en el agregado), por lo que el beneficio real depende del ancho de bloque configurado y del tipo de texto.
- El rendimiento en MT-Bench es el más bajo de la suite (AL de 2,928 con T = 1,0), lo que indica menor eficacia en conversación multi-turno que en matemáticas o código.
- Los datos de evaluación se limitan a seis benchmarks y once dominios reservados; no hay resultados publicados de MMLU, razonamiento general ni multilingüismo.
- No se especifican los idiomas soportados ni sesgos conocidos; al heredar las representaciones del modelo objetivo, cualquier sesgo de este se traslada al drafter.
- La licencia apache-2.0 cubre los pesos del drafter, pero el uso comercial está sujeto además a la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El número de descargas (315) y de likes (3) es bajo, por lo que la validación comunitaria es escasa.
- No se publican requisitos de hardware ni medidas de latencia, lo que dificulta estimar el speedup real en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shisuiki/Qwen4-35B-A3B-DFly2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de trazas: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Traces
- Runtime honeycomb: https://github.com/shisuiki/honeycomb
