# tahamajs/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el módulo `MoEDeltaKVPagedAttention` (clave de registro `moe_deltakv_paged`) del framework NeuralOps. El objetivo no es superar al modelo base, sino validar una arquitectura de atención híbrida subcuadrática (MoE + DeltaKV + paged attention) manteniendo intacta la calidad del modelo original tras un proceso de destilación de conocimiento en dos etapas.

El modelo conserva la arquitectura Qwen2 subyacente (hidden_size 896, 14 cabezas de consulta y 2 cabezas KV con GQA, head_dim 64) y se ha ajustado sobre WikiText-2 (`Salesforce/wikitext`, split de validación) con `seq_len=512` y 284 pasos de optimización. La perplejidad final en validación es de 1745.31, idéntica a la del checkpoint inmediatamente posterior a la cirugía (delta +0.00), lo que indica que la destilación no degradó la métrica pero tampoco la mejoró.

Su relevancia es principalmente de investigación: sirve como banco de pruebas reproducible para estudiar atención híbrida paged con mezcla de expertos en un modelo pequeño (0.5B), licencia MIT y pesos en safetensors de ~1 GB, lo que permite experimentar en una única GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida `moe_deltakv_paged` (patrón `hybrid_3_1`) |
| Parametros totales | ~0.5B (heredados de Qwen2.5-0.5B; no se detalla el recuento exacto tras la cirugía) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con `seq_len=512`; el módulo soporta ejecución dense cuando `page_size >= seq_len` o paged en caso contrario) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944.59 MB + `attention_weights.safetensors` 86.38 MB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía" de atención mediante `QwenAttentionAdapter`, que mapea las proyecciones originales de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de cabezas KV cuando es necesario y respeta el contrato de bypass de una sola `o_proj`. El patrón `hybrid_3_1` intercala bloques: 18 de las 24 capas usan `moe_deltakv_paged` y 6 capas ancla de atención cuadrática completa se conservan en los índices 3, 7, 11, 15, 19 y 23. El módulo `MoEDeltaKVPagedAttention` tiene dos rutas de ejecución: atención dense completa cuando `num_pages <= 1` (es decir, `page_size >= seq_len`) o cuando `enable_moe=False`, y atención paged con MoE en el resto de casos. Soporta causal, bidireccional, cross-attention, GQA nativo y operador de atención personalizado; el soporte de RoPE figura como `N/A`.

El ajuste se realizó con destilación de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineamiento con backbone congelado) ejecutó 86 pasos en 54.5 s con `lm_head` desactivado y pérdida combinada de MSE y coseno sobre estados ocultos por capa (peso coseno 0.25). La etapa 2 (destilación multi-capa de representaciones) ejecutó 198 pasos en 125.4 s con peso coseno 0.50. En total, 284 pasos y 180.3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15119 MB en autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 1745.31 (baseline post-cirugía, etapa 0) a 1745.31 tras la destilación, sin recuperación ni degradación medible.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention a nivel de módulo (`supports_causal`, `supports_bidirectional`, `supports_cross_attention` marcados como `Yes`).
- Soporte nativo de GQA (Grouped Query Attention) con 14 cabezas de consulta y 2 cabezas KV.
- Ejecución dual: ruta dense cuando el número de páginas es 1 o `enable_moe=False`, y ruta paged MoE en el resto de configuraciones.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite reproducir y extender experimentos con `MoEDeltaKVPagedAttention` sobre un modelo de 0.5B, comparando la ruta dense frente a la paged con MoE en una única GPU consumer.
- Validación de cirugía de atención: sirve para comprobar el comportamiento de `QwenAttentionAdapter` y del contrato de una sola `o_proj` antes de aplicar el mismo patrón a modelos mayores de la familia Qwen2.
- Benchmarking de destilación de conocimiento: con la telemetría de dos etapas publicada (86 + 198 pasos, pérdidas MSE y coseno), es un caso reproducible para estudiar técnicas de KD capa a capa.
- Prototipado de inferencia paged: útil para probar mecanismos de paginación de KV cache y su impacto en perplejidad y memoria en modelos pequeños.
- Educación y demos técnicas: el tamaño (~1 GB en safetensors) y la licencia MIT permiten incluirlo en tutoriales y notebooks sobre modificación de bloques de atención.
- Experimentos de ablación de capas ancla: al conservar 6 capas cuadráticas en índices fijos, permite estudiar el efecto de la proporción dense/híbrida en la calidad del modelo.
- Base para fine-tuning posterior: al mantener la estructura Qwen2 y el tokenizer original (10.89 MB), puede reutilizarse como punto de partida en tareas en inglés con recursos limitados.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-moe-deltakv-paged-wikitext2 | wikitext-2-raw-v1 (validation) | Perplejidad | 1745.31 |

Datos de telemetría del proceso de destilación (declarados por el autor):

| Etapa | Pasos | Tiempo | Perplejidad |
|---|---:|---:|---:|
| Baseline post-cirugía (etapa 0) | 0 | 0 s | 1745.31 |
| Etapa 1: alineamiento con backbone congelado | 86 | 54.5 s | no disponible |
| Etapa 2: destilación multi-capa | 198 | 125.4 s | no disponible |
| Final | 284 | 180.3 s | 1745.31 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La perplejidad de 1745.31 es muy alta en términos absolutos para WikiText-2, lo que sugiere que la cirugía degradó notablemente al modelo base y que la destilación no logró recuperarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (~0.5B parámetros, pesos safetensors de ~1 GB), la inferencia en FP16 requiere aproximadamente 1-2 GB de VRAM más la caché KV.
- VRAM observada en entrenamiento: 15119 MB de pico en autocast FP16 con parámetros maestros FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para entrenamiento o experimentación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16.
- Opciones de despliegue: la model card muestra carga vía `transformers` con `apply_qwen_attention_surgery` y vía `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al usar un módulo de atención personalizado (`is_custom_attention=True`) es probable que estos motores no lo soporten sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen-2.5-0.5b-moe-deltakv-paged-wikitext2 | ~0.5B | no disponible | 1745.31 | MIT | Hugging Face (74 descargas) |
| Qwen/Qwen2.5-0.5B (modelo base) | 0.5B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de 0.5B (p. ej. SmolLM2-360M, Llama-3.2-1B) | 0.36B-1B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de perplejidad ni de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Perplejidad muy elevada (1745.31 en WikiText-2): el modelo no es apto para uso en producción como generador de texto de calidad; su valor es experimental.
- La destilación no recuperó calidad respecto al checkpoint post-cirugía (delta +0.00), por lo que la cirugía de atención degradó sustancialmente al modelo base Qwen2.5-0.5B.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- No se documenta longitud de contexto efectiva tras la cirugía; el entrenamiento usó `seq_len=512` y el módulo cambia de ruta dense a paged según el número de páginas.
- Riesgo de alucinación alto dado el bajo rendimiento medido; no hay evaluaciones de fidelidad factual.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de redistribuir o comercializar derivados.
- Dependencia de código externo: requiere el paquete `neuralops` y el script `apply_qwen_attention_surgery` para cargar correctamente el checkpoint; no es un modelo estándar de `transformers`.
- Al usar atención personalizada, es probable que no funcione directamente en motores de inferencia optimizados (vLLM, llama.cpp, TGI) sin modificaciones.
- El modelo tiene 74 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.
- El soporte de RoPE figura como `N/A` en el módulo, lo que puede afectar a tareas que dependan de posicionamiento rotatorio estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
