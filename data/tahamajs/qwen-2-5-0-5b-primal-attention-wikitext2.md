# tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B en el que el autor (tahamajs, proyecto NeuralOps) ha sustituido quirúrgicamente parte de los bloques de atención del decoder por un operador denominado `PrimalAttention` ("Self-Attention through Asymmetric Kernel SVD in Primal Representation"), una atención subcuadrática registrada en el `ATTENTION_REGISTRY` de NeuralOps. El modelo parte de `Qwen/Qwen2.5-0.5B` (0,5 mil millones de parámetros, arquitectura Qwen2 con GQA de 14 cabezas de query y 2 de KV, `head_dim=64`, `hidden_size=896`) y se ha destilado sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

La relevancia es fundamentalmente de investigación: demuestra un patrón de "cirugía de atención" híbrido 3:1 en el que 18 de las 24 capas usan `primal_attention` y 6 capas cuadráticas ancla se conservan en los índices [3, 7, 11, 15, 19, 23]. Tras dos etapas de destilación de conocimiento (414 pasos, 180,1 s), la perplejidad en validación de WikiText-2 baja de 139,84 (baseline cero-shot tras la cirugía) a 26,12. Es un artefacto de pesos de atención (123,89 MB en `attention_weights.safetensors`), no un modelo autónomo: requiere cargar la base Qwen2.5-0.5B y aplicar la cirugía antes de inyectar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida 3:1 (`primal_attention` en 18/24 capas + atención cuadrática completa en 6/24 capas ancla) |
| Parametros totales | 0,5 mil millones (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la base Qwen2.5-0.5B soporta hasta 32 768 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (solo se documenta FP16 en el entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (123,89 MB), más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (368 B) |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-0.5B cuyo adaptador `QwenAttentionAdapter` mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 de KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de cabezas KV donde es necesario y un contrato de bypass de `o_proj` único. El operador `PrimalAttention` soporta atención causal autorregresiva, bidireccional y cross-attention, pero no GQA nativo ni RoPE declarado (`supports_gqa: No`, `supports_rope: N/A`). El patrón de cirugía `hybrid_3_1` intercala 3 capas sustituidas por cada capa cuadrática ancla.

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado, 126 pasos, 54,5 s) omite `lm_head` y usa MSE y coseno por capa con peso 0,25; la etapa 2 (KD de representación multicapa, 288 pasos, 125,4 s) usa MSE y coseno por capa con peso 0,50. En total, 414 pasos y 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con pico de VRAM de 15 638 MB en autocast FP16 con parámetros maestros FP32 del estudiante.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con pipeline `text-generation`.
- Atención causal, bidireccional y cross-attention a nivel de operador (`PrimalAttention`).
- Capacidad de recuperación de representaciones tras la cirugía gracias a la destilación de dos etapas (perplejidad final 26,12 en WikiText-2).
- Soporte conversacional heredado de la base Qwen2.5-0.5B (tag `conversational`), aunque no se documenta fine-tuning de instrucciones en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `primal_attention` frente a atención cuadrática completa en un modelo pequeño (0,5B) con una métrica objetiva (perplejidad en WikiText-2), útil para validar implementaciones de operadores en NeuralOps.
- Experimentos de cirugía de atención: permite estudiar el efecto del patrón `hybrid_3_1` (18 capas sustituidas, 6 ancla) sobre la estabilidad del entrenamiento y la recuperación de perplejidad tras la sustitución.
- Destilación de conocimiento como técnica de recuperación: el pipeline de dos etapas (alineamiento con backbone congelado + KD multicapa) documentado aquí puede replicarse en otros modelos pequeños para recuperar calidad tras modificaciones arquitectónicas.
- Benchmarking de kernels de atención: al ser un modelo de 0,5B con pesos de atención separados (123,89 MB), es adecuado para medir latencia y throughput de implementaciones de `primal_attention` en GPU consumer sin requerir grandes recursos.
- Educación y prototipado: ejemplo didáctico de cómo se inyectan pesos quirúrgicos sobre un modelo base mediante `apply_qwen_attention_surgery` y `load_state_dict(strict=False)`.
- Evaluación de contratos de adaptador: útil para probar el `QwenAttentionAdapter` (expansión 7x de cabezas KV, bypass de `o_proj` único) en un entorno controlado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 validation perplexity (post-KD) | 26,12 | Resultado final declarado por el autor; `verified: false` |
| WikiText-2 validation perplexity (pre-KD, Stage 0) | 139,84 | Baseline cero-shot tras la cirugía |
| Delta de perplejidad | -113,71 | Recuperación tras la destilación |
| Pasos totales de optimización | 414 (180,1 s) | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en entrenamiento | 15 638 MB | FP16 autocast con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la base (0,5B parámetros) y el artefacto de atención (123,89 MB en safetensors), la inferencia en FP16 requiere del orden de 1-2 GB de VRAM, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizó con un pico de 15 638 MB de VRAM, compatible con GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090, A100, H100), pero el autor no especifica el hardware utilizado.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo, pero no hay confirmación explícita en la información proporcionada.
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) junto con `neuralops.hub.load_surgeried_model` o la función `apply_qwen_attention_surgery` del repositorio NeuralOps. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2` | 0,5B | No disponible | WikiText-2 PPL 26,12 | MIT | Hugging Face (503 descargas, 1 like) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | Hasta 32 768 tokens (según Qwen) | No disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoría (operadores de atención subcuadrática en modelos de 0,5B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint contiene únicamente pesos de atención (`attention_weights.safetensors`); no es un modelo autónomo y requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de la inferencia.
- El resultado de perplejidad (26,12) está marcado como `verified: false` en el model-index; es un dato declarado por el autor, no verificado de forma independiente.
- El modelo solo declara soporte de inglés (`en`); no hay evidencia de capacidades multilingües.
- `PrimalAttention` no soporta GQA nativo ni RoPE declarado, lo que puede limitar la compatibilidad con el ecosistema estándar de Qwen2.5 y con herramientas de despliegue optimizadas.
- El entrenamiento se limita a WikiText-2 con `seq_len=512`; no se documenta fine-tuning de instrucciones, alineamiento (RLHF/DPO) ni evaluación en tareas de razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un modelo de 0,5B destilado sobre un corpus enciclopédico, cabe esperar las limitaciones típicas de modelos pequeños.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según Qwen) que debe respetarse.
- La model card incluye una política de uso de IA (TM-AIP v1.1) del autor; conviene revisarla antes de uso en producción.
- El repositorio referencia el ID `Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2` en los ejemplos de código, distinto del ID `tahamajs/...` de esta ficha; puede tratarse de un alias o de una discrepancia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
