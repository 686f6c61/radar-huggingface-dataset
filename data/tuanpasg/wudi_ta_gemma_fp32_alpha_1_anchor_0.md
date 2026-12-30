# tuanpasg/wudi_ta_gemma_fp32_alpha_1_anchor_0

## Resumen
`tuanpasg/wudi_ta_gemma_fp32_alpha_1_anchor_0` es un modelo fusionado (model merging) publicado en Hugging Face por el usuario tuanpasg. Se construye a partir del modelo base `google/gemma-2-2b` aplicando el algoritmo experimental `wudi_merge` (variante `wudi_all_linear`) sobre tres checkpoints afinados en tareas distintas: `MergeBench/gemma-2-2b_instruction`, `MergeBench/gemma-2-2b_math` y `MergeBench/gemma-2-2b_coding`. El objetivo es combinar en un único conjunto de pesos las capacidades de seguimiento de instrucciones, matemáticas y programación sin perder el comportamiento del modelo original.

El proceso partió de los pesos en precisión fp32 y generó el estado final en `bfloat16` (aunque el repositorio conserva el nombre `fp32` en el identificador), mapeando el cálculo sobre CPU y reservando la GPU (`wudi_device: cuda`) para el solver numérico. Se ejecutaron 300 iteraciones (`wudi_iter: 300`) con `learning_rate` 1e-5, `weight_decay` 0.0, `wudi_alpha: 1.0`, `wudi_K: 0.7` y esparsificación TIES (`ties_sparsify`), excluyendo las matrices de embeddings (`embed_tokens.weight`) y la cabeza de lenguaje (`lm_head.weight`) para preservar el tokenizador y el vocabulario intactos. El merge completo tardó unos 7534 segundos (≈2 horas) y el repositorio ocupa 5,3 GB con 2.614.341.888 parámetros.

Su relevancia para desarrolladores e investigadores es metodológica: sirve como referencia reproducible de un merge multi-tarea sobre Gemma 2 2B con un algoritmo no estándar (WUDI), útil para estudiar si la fusión de pesos supera al reentrenamiento conjunto en modelos de 2B y para comparar frente a métodos clásicos como Task Arithmetic, TIES-Merging o DARE. No obstante, se trata de un artefacto experimental sin model card de uso, sin licencia declarada y con 0 descargas en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 2, `gemma2`), pesos fusionados con `wudi_merge` |
| Parametros totales | 2.614.341.888 (≈2,61 mil millones) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible en la model card (Gemma 2 2B admite 8k tokens; no confirmado en este artefacto) |
| Tipos de cuantizacion | No disponible (el merge se generó en `bfloat16`; el repositorio indica `fp32` en el nombre) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tags: safetensors, gemma2, region:us) |
| Tamano del repositorio | 5,3 GB |
| Algoritmo de fusion | `wudi_merge` (variante `wudi_all_linear`, 300 iteraciones, lr 1e-5) |
| Checkpoints de origen | `MergeBench/gemma-2-2b_instruction`, `MergeBench/gemma-2-2b_math`, `MergeBench/gemma-2-2b_coding` |
| Capas excluidas del merge | `embed_tokens.weight`, `lm_head.weight` |
| Tiempo de fusion | 7534,249 s (≈2 h) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Gemma 2 de 2B parámetros de Google, un transformer decoder-only denso con atención y normalizaciones propias de la familia (RoPE, RMSNorm, activación GeGLU). No se ha reentrenado ni aplicado RLHF/DPO específico en este artefacto: el estado final se obtiene exclusivamente mediante combinación de pesos de tres modelos afinados por MergeBench, cada uno especializado en una tarea (instrucciones, matemáticas y código).

La innovación reside en el algoritmo `wudi_merge`, que en esta configuración usa la variante `wudi_all_linear`, esparsificación TIES (`wudi_sparsify_variant: ties_sparsify`) con factor `wudi_K: 0.7`, un `alpha` de 1.0, `warm_start` desactivado y un fallback a Task Arithmetic (`wudi_fallback`) si alguna capa no converge. Los embeddings y la cabeza de salida quedan fuera de la fusión para evitar degradar el vocabulario y la correlación entre tokens y logits. No hay información sobre el dataset subyacente, el número de tokens de entrenamiento de los checkpoints fuente ni sobre datos de evaluación durante el merge, más allá del registro de las 300 iteraciones y de un `stability_eps` de 1e-12 que indica control numérico en el solver.

## Capacidades
- Generación de texto en inglés y otros idiomas heredados del modelo base Gemma 2 (sin confirmación explícita en la model card).
- Seguimiento de instrucciones, gracias al checkpoint `gemma-2-2b_instruction` fusionado.
- Razonamiento matemático básico, procedente del checkpoint `gemma-2-2b_math`.
- Generación y completado de código, procedente del checkpoint `gemma-2-2b_coding`.
- Conversación multi-turno con el formato de chat de Gemma 2 (protocolo `gemma`), no documentado en la model card.
- Capacidad de tool calling, agentes y búsqueda multi-paso: no disponible de forma verificada en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso
- **Comparación metodológica de técnicas de model merging**: usar este artefacto como punto de referencia frente a Task Arithmetic, TIES-Merging o DARE sobre los mismos tres checkpoints y medir si `wudi_merge` mantiene las tres habilidades.
- **Prototipo de asistente instruccional**: servir como base para chatbots experimentales en entornos de desarrollo, aprovechando la fusión del checkpoint instructivo con el base para tareas cotidianas de redacción y preguntas.
- **Asistente de código en entornos de investigación**: la mezcla de los checkpoints de coding e instruction permite generar fragmentos de código y explicarlos en el mismo turno; adecuado para experimentar con integración en IDE open source.
- **Resolución de problemas matemáticos académicos**: el checkpoint `gemma-2-2b_math` aporta capacidad de razonamiento aritmético y algebraico básico; útil para generar datasets sintéticos de enunciados y soluciones paso a paso.
- **Investigación sobre colapso de capacidades en merges**: analizar la curva de pérdida por capa entre los tres checkpoints originales y esta fusión para estudiar la interferencia entre tareas.
- **Generación de datos sintéticos multilingües en pipelines de investigación**: el modelo base Gemma 2 2B es conocido por cubrir más de 20 idiomas; puede usarse como generador de datos de entrenamiento supervisado en experimentos de destilación.
- **Evaluación comparativa de tasas de alucinación tras la fusión**: usar el artefacto en bancos de prueba de QA abierto para documentar si el merge introduce más errores factuales que el base o los checkpoints individuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia en `bfloat16`**: aproximadamente 5,5–6 GB solo para los pesos (2,61B × 2 bytes ≈ 5,2 GB) más overhead de activaciones y caché KV, totalizando ~7–8 GB.
- **VRAM estimada en cuantización 8 bits**: ~3–3,5 GB; en 4 bits (GPTQ/AWQ/GGUF Q4_K_M): ~1,8–2,5 GB.
- **GPU recomendadas (fp16/bf16)**: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB; también funciona en RTX 4090 24 GB, RTX 3090 24 GB y RTX 4070 Ti 12 GB sin problemas.
- **¿Cabe en GPU de consumo?**: sí. En cuantización 4 bits cabe incluso en GPUs de 8 GB (RTX 3060 Ti, RTX 4060); en `bf16` requiere al menos 8 GB, siendo cómodo desde 12 GB.
- **Opciones de despliegue**: vLLM (soporte Gemma 2), llama.cpp/GGUF (cuantización previa a partir de los safetensors), Ollama (mediante implantación propia del GGUF), TGI, transformers con `device_map="auto"`, y ejecución en CPU con `wudi_device` original o `llama.cpp`.
- **Latencia y throughput**: no disponibles en la información proporcionada. Como referencia, modelos Gemma 2 2B en RTX 4090 con vLLM suelen superar las 1000 tokens/s en batch, pero no hay mediciones específicas para este artefacto.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tuanpasg/wudi_ta_gemma_fp32_alpha_1_anchor_0` | 2,61B | no disponible | no disponible | HF, 0 descargas (mutado en el Hub) |
| `google/gemma-2-2b` (base) | 2,61B | 8k | Gemma Terms of Use | HF, ampliamente disponible |
| `google/gemma-2-2b-it` (instruct) | 2,61B | 8k | Gemma Terms of Use | HF, ampliamente disponible |
| `MergeBench/gemma-2-2b_instruction` | 2,61B | 8k | no disponible | HF (checkpoint específico de tarea) |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32k | Apache 2.0 | HF |

Comparación por categoría: dentro de los modelos de ~2B orientados a instrucciones y código, el modelo fusionado conserva la arquitectura de Gemma 2 2B, pero no hay benchmarks publicados que permitan afirmar ventajas sobre el base o el instructivo de Google. Frente a Mistral-7B, este modelo es tres veces más pequeño, pero con contexto presumiblemente menor (8k si hereda la configuración de Gemma 2 2B) y sin la cobertura de licencia clara de Apache 2.0.

## Limitaciones y advertencias
- **Licencia ausente**: el repositorio no declara la licencia, lo que impide su uso comercial o redistribución sin consultar primero con el autor y con las condiciones de Gemma de Google (los pesos derivados heredan la Gemma Terms of Use).
- **Naturaleza experimental**: es un merge académico con 0 descargas y 1 like; no hay evidencia de evaluación en tareas reales.
- **Colapso de capacidades**: los métodos de model merging tienden a degradar alguna de las tareas fusionadas (especialmente en modelos pequeños como 2B), y no hay métricas publicadas que cuantifiquen este deterioro.
- **Riesgo de alucinación**: al combinar tres checkpoints sin datos de calibración, la probabilidad de generar contenido plausible pero incorrecto puede ser mayor que en el modelo base; no hay estudios de factualidad.
- **Contexto y idiomas**: la model card no confirma los 8k tokens de contexto ni la lista de idiomas, aunque se presumen heredados de Gemma 2 2B.
- **Metadato confuso**: el nombre del repo sugiere fp32 pero el `dtype` declarado en los argumentos del merge es `bfloat16`; conviene verificar la precisión real de los safetensors antes de desplegarlo.
- **Sin soporte declarado de tool calling ni agentes**: no hay evidencia de que el protocolo de chat o la integración con funciones esté verificada en este artefacto.
- **Sin pipeline declarado en el Hub**: la etiqueta `pipeline` no está definida, por lo que herramientas automáticas pueden no detectar el modelo como `text-generation`.

## Enlaces
- [Hugging Face: tuanpasg/wudi_ta_gemma_fp32_alpha_1_anchor_0](https://huggingface.co/tuanpasg/wudi_ta_gemma_fp32_alpha_1_anchor_0)
- [Modelo base: google/gemma-2-2b](https://huggingface.co/google/gemma-2-2b)
- [Checkpoint de instrucciones: MergeBench/gemma-2-2b_instruction](https://huggingface.co/MergeBench/gemma-2-2b_instruction)
- [Checkpoint de matemáticas: MergeBench/gemma-2-2b_math](https://huggingface.co/MergeBench/gemma-2-2b_math)
- [Checkpoint de código: MergeBench/gemma-2-2b_coding](https://huggingface.co/MergeBench/gemma-2-2b_coding)
- [Organización MergeBench en Hugging Face](https://huggingface.co/MergeBench)
