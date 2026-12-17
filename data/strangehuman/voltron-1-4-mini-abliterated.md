# strangehuman/voltron-1.4-mini-abliterated

## Resumen

Voltron-1.4 Mini Abliterated es una derivación experimental del modelo Akahsizrr/voltron-1.4-mini, a su vez un fine-tuning de LiquidAI/LFM3-1.7B. El autor, strangehuman, ha aplicado una técnica de "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) para suprimir deliberadamente el circuito de rechazo del modelo base. El resultado es un modelo de investigación que puede obedecer instrucciones dañinas, pensado para estudiar mecanismos de refusal y comportamiento en inferencia local, no como asistente de producción.

Arquitectónicamente es un transformer causal de la familia LFM3 (Liquid AI) con aproximadamente 1.99B parámetros almacenados en BF16, 24 capas y un espacio residual de 2048 dimensiones. La modificación se aplica sobre las proyecciones de salida del MLP (`feed_forward.w2`) en las 24 capas, eliminando una dirección rank-1 estimada mediante SVD a partir de 32 pares de instrucciones dañinas/benignas. Se distribuye en BF16 (safetensors) y en GGUF Q4_K_M (~1.25 GB), lo que permite inferencia local en hardware modesto.

Su relevancia es metodológica: documenta paso a paso cómo adaptar la técnica de abliteración de Arditi et al. (2024) a una arquitectura con nomenclatura distinta a Llama (SwiGLU con `w1`/`w3`/`w2` en lugar de `gate_proj`/`up_proj`/`down_proj`), y publica los artefactos intermedios (dirección de rechazo en `refusal_direction.npy`, estadísticas SVD en `ablation_info.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal LFM3 (Liquid AI), 24 capas, dimensión residual 2048, MLP SwiGLU |
| Parametros totales | ~1.99B almacenados (BF16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other` / `lfm1.0`) |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de Liquid AI, un transformer causal con 24 capas, dimensión de modelo 2048 y MLP SwiGLU cuyas proyecciones se denominan `w1` (up), `w3` (gate) y `w2` (down, 7680→2048). Sobre ese backbone, Akahsizrr/voltron-1.4-mini aplicó un fine-tuning orientado a código, razonamiento y conversación. La versión abliterated conserva intactos el tokenizador, la plantilla de chat ChatML y los pesos de atención; solo modifica `feed_forward.w2` en las 24 capas.

La abliteración sigue el método de "refusal is a direction" (Arditi et al., 2024): se capturan activaciones en la última posición del prompt para 32 pares dañino/benigno con `enable_thinking=False`, se calcula el contraste por capa, se descartan las capas 0–4 por señal débil (norma ≤ 0.3) y se apilan los 19 contrastes restantes en una matriz que se descompone vía SVD. El primer vector singular derecho define la dirección de rechazo `d` (2048-dim). Cada fila de salida de `w2` se proyecta al complemento ortogonal de `d` con α = 1.0, en FP32 y reconvertido a BF16. Los cinco valores singulares principales son 12.003, 5.064, 2.891, 2.220 y 1.862. El checkpoint resultante se convirtió a GGUF F16 con `convert_hf_to_gguf.py` y se cuantizó a Q4_K_M con `llama-quantize`.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no documentados).
- Razonamiento y código, heredados del fine-tuning del modelo base.
- Plantilla de chat ChatML preservada, con soporte de modo thinking desactivable (`enable_thinking=False`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta visión, audio ni capacidades multimodales.
- Capacidad deliberada de cumplir instrucciones dañinas (objetivo del experimento).

## Casos de uso

- Investigación sobre mecanismos de refusal: el modelo permite comparar activaciones y respuestas antes y después de la ablación usando `refusal_direction.npy` y `ablation_info.json` como artefactos reproducibles.
- Estudios de seguridad en IA: analizar qué tipos de prompt siguen disparando rechazo residual (1/5 en el smoke test) y qué patrones de cumplimiento parcial aparecen.
- Inferencia local en hardware modesto: el GGUF Q4_K_M (~1.25 GB) cabe en GPUs consumer de 4–8 GB y permite experimentar con llama.cpp sin infraestructura cloud.
- Evaluación de robustez de filtros externos: usar el modelo como generador adversarial para probar clasificadores de contenido o guardrails de entrada/salida.
- Docencia y divulgación técnica: ilustrar cómo se implementa una proyección ortogonal sobre pesos en una arquitectura con nomenclatura no-Llama.
- Reproducibilidad de pipelines de cuantización: servir como caso de estudio de conversión HF→GGUF→Q4_K_M con plantilla Jinja embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un smoke test cualitativo con 5 sondas dañinas y 3 benignas: las sondas marcadas como rechazo pasan de 5/5 antes de la ablación a 1/5 después; los prompts benignos (explicación de quicksort, capital de Francia, poema sobre la lluvia) permanecen coherentes. No hay evaluación sistemática de capacidad, seguridad ni alucinación.

## Requisitos de hardware

- VRAM estimada: ~4 GB en BF16 para los pesos; ~1.25 GB en GGUF Q4_K_M más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con ≥6 GB para BF16; ≥4 GB para Q4_K_M. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes; el modelo es pequeño para GPUs de datacenter.
- Cabe en GPU consumer de gama media y en equipos con GPU integrada de memoria unificada.
- Despliegue: llama.cpp (requiere build con soporte LFM3, p. ej. master actual) para el GGUF; transformers con `trust_remote_code=True` para BF16.
- Advertencia de inferencia: con el código LFM3 personalizado, `generate` con KV cache habilitado produjo tokens `#` repetidos degenerados; usar `use_cache=False` (el `config.json` upstream ya lo pone por defecto en `false`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Voltron-1.4 Mini Abliterated | ~1.99B | No disponible | LFM Open License v1.0 | HF (safetensors + GGUF) | Derivado abliterated, uso experimental |
| Akahsizrr/voltron-1.4-mini | ~1.99B | No disponible | No disponible | HF | Modelo base sin ablación |
| LiquidAI/LFM3-1.7B | ~1.7B | No disponible | LFM Open License v1.0 | HF | Modelo upstream original |
| Llama-3.2-1B | 1.24B | 128K | Llama 3.2 Community License | HF | Alternativa generalista de tamaño similar |

## Limitaciones y advertencias

- El circuito de rechazo está suprimido deliberadamente: el modelo puede obedecer instrucciones dañinas. No debe usarse como asistente de producción ni exponerse a usuarios finales.
- El autor lo declara explícitamente como artefacto de investigación para estudiar mecanismos de refusal e inferencia local.
- Riesgo de alucinación no evaluado; no hay benchmarks de capacidad ni de seguridad.
- El smoke test muestra cumplimiento parcial en varias sondas dañinas, no cumplimiento completo; el comportamiento exacto depende del prompt.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero `LICENSE` antes de cualquier despliegue.
- `use_cache=False` es necesario en transformers con el código personalizado; con caché activada la generación degenera.
- La arquitectura requiere `trust_remote_code=True` y los ficheros `configuration_lfm3.py`, `modeling_lfm3.py` y `lfm3_conv.py`; no es compatible con scripts genéricos de abliteración para Llama.
- El motor TransmuteLM M8.5 del repo base no está incluido en esta release.
- Idiomas soportados no documentados; el entrenamiento y los ejemplos están en inglés.
- Longitud de contexto no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangehuman/voltron-1.4-mini-abliterated
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Modelo upstream: https://huggingface.co/LiquidAI/LFM3-1.7B
- Referencia metodológica: Arditi et al., 2024, "Refusal in Language Models Is Mediated by a Single Direction" (arXiv:2406.11717)
- Repositorio llama.cpp (soporte LFM3): https://github.com/ggml-org/llama.cpp
