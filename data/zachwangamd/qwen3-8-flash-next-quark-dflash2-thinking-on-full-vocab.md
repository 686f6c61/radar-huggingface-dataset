# ZachWangAMD/Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab

## Resumen

Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab es un modelo borrador (draft model) para decodificación especulativa, no un modelo generativo autónomo. Lo desarrolla el usuario ZachWangAMD y se entrena sobre el modelo objetivo Qwen/Qwen3.8-Flash-Next, al que acompaña en tiempo de servicio para acelerar la inferencia. Su función es proponer bloques de 7 tokens en un único forward pass, que el modelo objetivo verifica después, reduciendo el número de pasos de decodificación necesarios por token generado.

Técnicamente implementa el método DFlash2 con tamaño de bloque 8, y emplea una arquitectura de 5 capas de atención completa (hidden 2560, MLP 9728, 32 cabezas de consulta y 8 de clave/valor, dimensión de cabeza 128) más convolución local de bloque y un selector de candidatos de bajo rango. El modelo tiene 682 millones de parámetros y se distribuye en BF16. No dispone de embeddings ni de cabeza LM propios: en servicio reutiliza los del modelo objetivo, cuyo vocabulario cubre 248.320 tokens sin poda alguna ("full vocab").

Su relevancia es doble: por un lado, documenta una receta completa de entrenamiento de un draft DFlash2 sobre hardware AMD (8× Instinct MI350X) con la herramienta Quark; por otro, expone con claridad las limitaciones de despliegue actuales, ya que requiere un parche no incluido en vLLM upstream para poder servirse. Está entrenado exclusivamente en modo thinking y su licencia es qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft: 5 capas full-attention (hidden 2560, MLP 9728, 32 query / 8 KV heads, head dim 128), convolucion local de bloque, selector de candidatos de bajo rango (rank 256 sobre top 16) |
| Parametros totales | 681.708.800 (682M, excluyendo embedding y LM head del objetivo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; entrenado con secuencias de hasta 8.192 tokens y evaluado con hasta 4.096 tokens por turno |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El draft es un transformer de 5 capas de atención completa con mezclador de hiperconexión final, que lee los estados ocultos del objetivo en las capas 1, 12, 23, 34 y 43 (indexadas desde 0) mediante una lectura "mixed" de los 4 flujos residuales. Cada paso propone un bloque de 7 tokens especulativos (tamaño de bloque 8, incluyendo el token ancla) en un solo forward pass, y el objetivo verifica el bloque. El selector de candidatos de bajo rango (rank 256 sobre los 16 candidatos más probables) cubre los 248.320 tokens del vocabulario del objetivo sin poda.

El entrenamiento partió de un cold start sobre 617.196 conversaciones más un conjunto de desarrollo disjunto de 512 filas. Los prompts provienen de una mezcla de chat, matemáticas, código, traducción e instrucción: UltraChat-200k, UltraFeedback, Tulu-3 SFT, Orca-Math, NuminaMath-CoT, MetaMathQA, OpenCodeInstruct, Magicoder-OSS-Instruct, self-oss-instruct, WildChat-1M, Arena human-preference 140k, HelpSteer3, SmolTalk y Tatoeba. Todas las respuestas fueron regeneradas por el objetivo BF16 en modo thinking (temperatura 1.0, top-p 0.95, top-k 20), con secuencias de hasta 8.192 tokens y eliminación de filas solapadas con suites de evaluación (coincidencia exacta o de 13-gramas). La receta: 3 épocas (14.463 pasos) con batch global 128, AdamW, LR 3e-4 con decaimiento coseno, 4% de warmup, sin weight decay y clipping de gradiente 1.0. La pérdida combina 1.0 × cross-entropy + 0.45 × L1 respecto al último estado oculto del objetivo + 1.0 × cross-entropy del selector, con pesos por posición de bloque de exp(-k/4). Se usó un nodo de 8× AMD Instinct MI350X (cuatro GPUs para extracción de estados ocultos con dos servidores tensor-parallel-2 y cuatro para entrenamiento FSDP con backend TorchSpec), con una duración aproximada de 45 horas.

## Capacidades

- Decodificación especulativa: propone bloques de 7 tokens por forward pass que el modelo objetivo verifica, con el objetivo de reducir la latencia de generación.
- Cobertura de vocabulario completo: el selector de candidatos abarca los 248.320 tokens del objetivo, sin poda.
- Modo thinking: entrenado y evaluado exclusivamente con `enable_thinking: true`; no se midió la aceptación con thinking desactivado.
- Reutilización de embeddings y LM head del objetivo: el repositorio solo contiene los pesos del draft.
- No es un modelo generativo autónomo: no produce texto por sí mismo ni puede usarse sin el modelo objetivo Qwen3.8-Flash-Next.
- Sin soporte de tool calling, agentes, visión, audio ni capacidades multilingües propias documentadas (heredaría el comportamiento del objetivo, pero no se documenta aquí).

## Casos de uso

- Aceleración de inferencia en producción con Qwen3.8-Flash-Next: el draft se integra como modelo especulativo en vLLM y reduce el número de forward passes del objetivo por token generado, con una longitud de aceptación media de 3,75 tokens en la evaluación.
- Servicio de razonamiento matemático de baja latencia: es la tarea con mayor aceptación (AL 4,83, tasa del 54,8%), por lo que resulta adecuada para pipelines de resolución de problemas paso a paso con thinking activado.
- Traducción automática en línea: con AL 4,10 y tasa de aceptación del 44,3%, aporta ganancias notables en cargas de traducción, uno de los dominios incluidos en el entrenamiento.
- Generación aumentada por recuperación (RAG): AL 3,89 y 41,2% de aceptación, útil en asistentes documentales que concatenan contexto largo y requieren respuestas rápidas.
- Despliegue en clústeres AMD Instinct: la receta y la evaluación están hechas sobre MI350X con ROCm, por lo que sirve de referencia para equipos que operan infraestructura AMD y quieren decodificación especulativa.
- Investigación en decodificación especulativa: el repositorio documenta el método DFlash2, la configuración de bloques y las métricas por tarea, lo que facilita reproducir y comparar variantes de draft models.
- Evaluación comparativa de aceptación por dominio: las métricas desglosadas por tarea (matemáticas, traducción, RAG, QA, MT-Bench, resumen) permiten decidir en qué cargas compensa activar el draft.

## Benchmarks y rendimiento

Evaluación en Spec-Bench (480 prompts, 6 tareas, ambos turnos de MT-Bench), thinking on, decodificación greedy (T=0) y hasta 4.096 tokens por turno. AL es la longitud de aceptación media (tokens aceptados + 1); la tasa de aceptación es (AL − 1) / 7.

| Tarea | AL | Tasa de aceptacion |
|---|---|---|
| Razonamiento matematico | 4,83 | 54,8% |
| Traduccion | 4,10 | 44,3% |
| RAG | 3,89 | 41,2% |
| QA | 3,35 | 33,6% |
| MT-Bench | 3,19 | 31,3% |
| Resumen | 3,14 | 30,5% |
| **Media por tarea** | **3,75** (IC 95%: 3,65–3,87) | **39,3%** |

Agregando todos los tokens en lugar de promediar por tarea, la AL es 3,41. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no es generativo autónomo.

## Requisitos de hardware

- El draft en sí ocupa 1,4 GB en BF16 (682M parámetros), pero no puede ejecutarse de forma aislada: requiere el modelo objetivo Qwen3.8-Flash-Next en BF16.
- El objetivo necesita dos GPUs con tensor parallel 2; la evaluación se realizó en AMD Instinct MI350X.
- VRAM del objetivo: no disponible en la información proporcionada.
- GPU recomendadas: AMD Instinct MI350X (configuración probada). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- No cabe en GPU de consumo de forma autónoma, ya que depende del objetivo completo.
- Despliegue: vLLM con soporte DFlash2 (imagen `vllm/vllm-openai-rocm:nightly-rocm100-77154ca6116ae34cbfe314beef1016bde9b63989`, vLLM 0.32.0rc1.dev100+g77154ca61), `VLLM_USE_V2_MODEL_RUNNER=1`, `--language-model-only`, `--block-size 1728`, backend ROCM_ATTN y `num_speculative_tokens` = 7. Requiere un parche no incluido en el repositorio ni en vLLM upstream que habilite `dflash` para Qwen3.8-Flash-Next y devuelva los estados ocultos auxiliares.
- Latencia y throughput: no disponibles de forma absoluta; la ganancia depende de la longitud de aceptación medida por tarea.

## Comparativa con modelos similares

No se dispone de información sobre otros draft models DFlash2 comparables para Qwen3.8-Flash-Next en la documentación proporcionada.

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este draft (Quark-DFlash2) | 682M | hasta 8.192 en entrenamiento | DFlash2, bloque 8, 7 tokens | qwen-community-1.0 | Hugging Face, requiere parche vLLM |
| Draft alternativo para Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |
| Draft alternativo para Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es utilizable con vLLM upstream sin modificar: el repositorio no incluye el parche necesario para habilitar `dflash` en Qwen3.8-Flash-Next ni para devolver los estados ocultos auxiliares.
- Solo se entrenó y evaluó con thinking activado; no se midió la aceptación con thinking desactivado.
- Las métricas de aceptación varían mucho por tarea: del 54,8% en matemáticas al 30,5% en resumen, por lo que la ganancia real depende de la carga.
- En la imagen ROCm probada, el servidor especulativo falló al arrancar sin `--per-request-spec-decode-metrics detailed` (error `torch.topk`: "no kernel image is available").
- No dispone de embeddings ni LM head propios; depende completamente del objetivo y de su revisión concreta (`812d96e10a0dd82b69d749e68693698cf6c36daa`).
- Licencia qwen-community-1.0: conviene revisar sus términos antes de uso comercial, ya que se etiqueta como "other".
- Riesgo de alucinación y sesgos: no evaluados de forma independiente; heredaría los del modelo objetivo, no documentados aquí.
- Idiomas soportados: no disponibles.
- Sin datos de benchmarks de calidad, tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/ZachWangAMD/Qwen3.8-Flash-Next-Quark-DFlash2-Thinking-On-Full-Vocab
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- AMD Quark: https://quark.docs.amd.com
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
