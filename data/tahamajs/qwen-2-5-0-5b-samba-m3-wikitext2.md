# tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2` es un checkpoint experimental publicado por el autor tahamajs (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente parte de sus bloques de atención por el módulo `samba_m3` de la librería NeuralOps. El módulo combina atención local de ventana deslizante con un componente Mamba espectral, dentro de un patrón híbrido 3:1 que reemplaza 18 de las 24 capas de atención y conserva 6 capas cuadráticas como anclas. El objetivo declarado es explorar atención subcuadrática en un transformer pequeño ya entrenado, no ofrecer un modelo listo para producción.

El checkpoint se ha ajustado con destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación), recuperando la perplejidad desde 2553,41 tras la cirugía hasta 219,15 tras 49 pasos de optimización. Es un artefacto de investigación reproducible y de tamaño reducido (unos 143,49 MB de pesos en `attention_weights.safetensors`), relevante para quienes estudian patrones híbridos de atención y quieren evaluar el impacto de reemplazar atención cuadrática por alternativas subcuadráticas en modelos ya preentrenados.

El modelo conserva la arquitectura base de Qwen2.5-0.5B (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y se distribuye bajo licencia MIT. No incluye pesos completos del modelo base: solo los pesos de atención modificados, que deben cargarse sobre `Qwen/Qwen2.5-0.5B` mediante el adaptador `QwenAttentionAdapter`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido con módulo `samba_m3` (atención local de ventana deslizante + Mamba espectral) en 18 de 24 capas y atención cuadrática completa en las capas [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible (hereda la base Qwen2.5-0.5B; pesos de atención modificados: 143,49 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la base Qwen2.5-0.5B soporta hasta 32 768 tokens, pero la model card no confirma el contexto efectivo tras la cirugía) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 143,49 MB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía de atención" mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y expande automáticamente las cabezas KV 7 veces donde es necesario, respetando el contrato de proyección de salida única (`Single-o_proj`). El patrón `hybrid_3_1` sustituye 18 de las 24 capas por bloques `SAMBAM3Block` y mantiene 6 capas cuadráticas completas como anclas en los índices 3, 7, 11, 15, 19 y 23. El módulo `samba_m3` declara soporte causal, bidireccional, de atención cruzada y GQA nativo, y no usa RoPE (`supports_rope: N/A`).

El ajuste se realizó con destilación de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineación con backbone congelado) duró 15 pasos (55,5 s) con `lm_head` desactivado y pérdida de MSE y coseno sobre estados ocultos por capa (peso 0,25). La etapa 2 (destilación de representaciones multicapa) duró 34 pasos (127,0 s) con peso 0,50. En total fueron 49 pasos en 182,9 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15 875 MB en autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 2553,41 antes de la destilación a 219,15 al final.

## Capacidades

- Generación de texto autorregresiva causal en inglés, heredada de la base Qwen2.5-0.5B.
- Soporte experimental de atención bidireccional y de atención cruzada a nivel de módulo (`samba_m3`), aunque el checkpoint se ha entrenado para modelado causal.
- Compatibilidad con GQA nativo dentro del módulo `samba_m3`.
- No se declara soporte específico de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la model card.
- Capacidad multilingüe limitada al inglés según el campo `language: en`.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite medir cómo cambia la perplejidad y el comportamiento de generación al sustituir atención cuadrática por un híbrido de ventana local más Mamba espectral, usando WikiText-2 como referencia reproducible.
- Evaluación comparativa de patrones híbridos: sirve para contrastar configuraciones `hybrid_3_1` frente a otras topologías del registro `ATTENTION_REGISTRY` de NeuralOps sobre la misma base Qwen2.5-0.5B.
- Prototipado de módulos de atención: los desarrolladores pueden integrar `SAMBAM3Block` en sus propios experimentos mediante `apply_qwen_attention_surgery` y el adaptador `QwenAttentionAdapter`.
- Pruebas de destilación de conocimiento: el repositorio documenta la telemetría de dos etapas (perplejidad antes y después, número de pasos, VRAM pico) y puede usarse como plantilla para reproducir pipelines de destilación sobre modelos pequeños.
- Experimentos de inferencia con la API `neuralops.hub.load_surgeried_model`, útil para validar la carga modular de pesos quirúrgicos desde Hugging Face Hub en entornos de investigación.
- Docencia y divulgación técnica: por su tamaño reducido (unos 143 MB de pesos de atención) y su licencia MIT, es adecuado para demostrar en clase o en talleres cómo se modifica la atención de un transformer preentrenado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 219,15 |

Telemetría interna de la destilación (según la model card):

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 2553,41 |
| Perplejidad causal post-KD | 219,15 |
| Delta de perplejidad | -2334,26 |
| Etapa 1 (alineación con backbone congelado) | 15 pasos, 55,5 s |
| Etapa 2 (destilación de representaciones multicapa) | 34 pasos, 127,0 s |
| Pasos y tiempo totales | 49 pasos, 182,9 s |
| VRAM pico | 15 875 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el checkpoint final; durante el entrenamiento se registró un pico de 15 875 MB en FP16 con parámetros maestros en FP32. Para inferencia en FP16 sobre la base de 0,5B, el peso del modelo ronda 1 GB, aunque la model card no lo confirma.
- GPU recomendadas: no disponibles; el entrenamiento se ejecutó en una GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más para la base de 0,5B en FP16, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` con `apply_qwen_attention_surgery` y `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2` | Base 0,5B (pesos de atención: 143,49 MB) | No disponible | 219,15 (validation, declarado por el autor) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` | 0,5B | 32 768 tokens (según la base) | No disponible en la información | Apache 2.0 (según la base) | Hugging Face |
| Otros checkpoints del registro `ATTENTION_REGISTRY` de NeuralOps | No disponible | No disponible | No disponible | MIT (según el repositorio NeuralOps) | Hugging Face / GitHub |

La model card no proporciona comparativas directas con modelos de la misma categoría ni métricas de la base sin cirugía en el mismo split, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Es un artefacto de investigación: no hay evidencia de que el modelo mantenga las capacidades conversacionales, de código o de razonamiento de la base Qwen2.5-0.5B tras la cirugía de atención.
- La perplejidad de 219,15 es muy superior a la de modelos de 0,5B bien ajustados; el checkpoint no está pensado para uso en producción.
- Los benchmarks declarados no están verificados (`verified: false` en el `model-index`).
- Solo se distribuyen los pesos de atención modificados (`attention_weights.safetensors`); es obligatorio cargar la base `Qwen/Qwen2.5-0.5B` y aplicar el adaptador `QwenAttentionAdapter` para que el modelo funcione.
- El módulo `samba_m3` no usa RoPE (`supports_rope: N/A`), lo que puede afectar a la extrapolación de contexto más allá de la longitud de entrenamiento (`seq_len=512`).
- El modelo está entrenado y etiquetado solo para inglés.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la base) que debe respetarse al combinarlos.
- La model card declara uso de IA en la documentación (AIP-2) y publicación por Hoosha AI, no afiliada a la aplicación comercial `hoosha.ai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
