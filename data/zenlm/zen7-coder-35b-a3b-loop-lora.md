# zenlm/zen7-coder-35b-a3b-loop-lora

## Resumen

Zen7-Coder-35B-A3B Loop LoRA (`zenlm/zen7-coder-35b-a3b-loop-lora`) es un adaptador LoRA de investigación publicado por Hanzo AI y Zoo Labs Foundation sobre el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit`, derivado a su vez de `Qwen/Qwen4-35B-A3B` (arquitectura `qwen4_moe` con 40 capas físicas y 256 expertos MoE enrutados). El adaptador añade profundidad recurrente ("looped depth") sobre las capas físicas L12–27 con 3 pasadas, generando 72 capas virtuales, y se empaqueta junto a un adaptador de bucle Open-Channel v4.

El objetivo declarado es especializar el modelo base en generación de código agéntico mediante un LoRA de rango 16 entrenado durante 180 iteraciones sobre `hanzoai/zen-agentic-dataset`. Es relevante como artefacto de investigación reproducible: publica SHA-256 de cada fichero, commits inmutables de los repos de origen y recibos de entrenamiento medidos en una Apple M1 Max con MLX, incluyendo un fallo de generación de código documentado explícitamente.

No obstante, el propio autor lo etiqueta como "Pinned Research Adapter Bundle" y remite a `zenlm/zen7-coder-35b-a3b-mlx-4bit` como la release canónica de lanzamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado del repo es 0.0 GB (los pesos del adaptador suman ~44.6 MB según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre `qwen4_moe` (transformer MoE híbrido Gated DeltaNet + atención completa, PLE) con profundidad recurrente ("looped depth") en capas L12–27 |
| Parametros totales | No disponible para el adaptador completo; el LoRA tiene 5.014M parámetros entrenables (~0.009% del base) y el adaptador de bucle 54 tensores (24.515.568 bytes). El modelo base se denomina 35B-A3B |
| Parametros activos | No disponible en la información proporcionada (el sufijo A3B del base sugiere ~3B activos, pero no se confirma) |
| Longitud de contexto | No disponible en la información proporcionada (la API alojada del autor anuncia 1M de contexto, pero no se especifica para este adaptador) |
| Tipos de cuantizacion | Base en 3-bit MLX (ternario AbsMean 1.58-bit según la model card); el adaptador se publica en safetensors MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador LoRA y bucle; el `loop_adapter_mlx.safetensors` se marca además como MIT) |
| Formato de pesos | `adapters.safetensors` (20.076.542 bytes) y `loop_adapter_mlx.safetensors` (24.515.568 bytes), ambos MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un MoE con 40 capas físicas, 256 expertos enrutados, combinación de Gated DeltaNet (atención lineal) y atención completa, y PLE. Sobre ese base, Zen7 añade profundidad recurrente: las capas físicas L12–27 (`core_start=12`, `core_end=28`) se ejecutan con `num_passes=3` (`max_trained_passes=3`), con mixers en las capas 15, 19, 23 y 27 y Open-Channel v4 con `delta_rms_match=true`, produciendo 72 capas virtuales (12 + 3×16 + 12). Las pasadas superiores a 3 son experimentales: las puertas de bucle se saturan en `max_trained_passes - 1`.

El LoRA tiene `rank=16`, `scale=16.0`, 24 capas, y ataca `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`; los expertos MoE dispersos y el GDN permanecen congelados. El entrenamiento se realizó con MLX en Apple M1 Max: 180 iteraciones sobre `hanzoai/zen-agentic-dataset` (config `configs/zen7_coder_35b_a3b_lora.yaml`), AdamW, decaimiento coseno de 1e-4 a 1e-5 con 15 de warmup, `max_seq_length=384`, `seed=43`, `grad_checkpoint=true` y `mask_prompt=true`. La pérdida de validación bajó de 4.286 a 1.245/1.267 (−3.04 nats mejor, −3.02 nats final). El runner `zen7_qwen4_loop_ternary.py` bloquea la carga sobre bases con cuantización distinta salvo que se pase `--allow-parent-mismatch`.

## Capacidades

- Generación de texto y código en el dominio de programación agéntica para el que fue entrenado el LoRA.
- Especialización declarada en "agentic coding" mediante el dataset `zen-agentic-dataset`.
- Profundidad recurrente configurable (hasta 3 pasadas entrenadas sobre L12–27; más pasadas son experimentales).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte multimodal (visión, audio) en la información disponible.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- El autor menciona enlaces a una API alojada con contexto de 1M y modo "thinking" implícito en el ecosistema Zen7, pero no se detalla para este adaptador concreto.

## Casos de uso

- Investigación de profundidad recurrente en transformers: el adaptador permite reproducir experimentos de "looped depth" sobre capas intermedias (L12–27) con 3 pasadas y comparar frente al base sin bucle, gracias a los SHA-256 y commits inmutables publicados.
- Evaluación de adaptadores LoRA de bajo rango sobre MoE: con 5.014M parámetros entrenables (~0.009% del base) y solo 20 MB de pesos, es un caso de estudio de ajuste eficiente sobre un modelo de 35B.
- Reproducción de entrenamiento en hardware de consumo: el schedule completo (180 iteraciones, `max_seq_length=384`, `grad_checkpoint=true`) y los recibos de memoria (24.69–24.71 GB en M1 Max) permiten replicar el pipeline en Apple Silicon con MLX.
- Estudio de modos de fallo en generación de código: la model card documenta un fallo concreto (empaquetado de trits en `u8` con desplazamientos en lugar de acumulación en base 3), útil como caso de análisis de errores de modelos cuantizados.
- Integración en pipelines de MLX: el adaptador y el runner `zen7_qwen4_loop_ternary.py` están pensados para cargarse junto al checkpoint base 3-bit en entornos MLX, no en ecosistemas CUDA.
- Base para experimentos de ajuste posterior: al ser un LoRA de rango 16 con configuración portable (`adapter_config.json` sin rutas locales), puede servir como punto de partida para fine-tuning adicional en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente pruebas de humo sin puntuación ("Observed Ungraded Smoke Outputs"), que el propio autor aclara que no constituyen un benchmark de capacidades:

| Prueba | Resultado | Notas |
|---|---|---|
| Identidad ("Who are you?") | Generación coherente de 82 tokens | 16.1 tok/s, 24.69 GB de memoria pico |
| Rust: empaquetar 5 trits en un `u8` | FAIL | Emplea desplazamientos `<< (i * 3)` en lugar de acumulación en base 3; desborda `u8` para `i >= 3` |

Rendimiento medido en Apple M1 Max con MLX (Looped T=3, 72 capas virtuales): 16.1–16.4 tok/s de generación (16.3 tok/s en generación de código Rust) y 24.69–24.71 GB de RAM unificada pico. Pérdida de validación: 4.286 → 1.245/1.267 tras 180 iteraciones.

## Requisitos de hardware

- VRAM/RAM estimada: ~24.7 GB de memoria unificada pico en Apple M1 Max con el base 3-bit MLX y el bucle T=3 (dato medido por el autor).
- GPU recomendadas: Apple Silicon con MLX (el autor reporta M1 Max); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí en Apple Silicon de gama alta con al menos ~25 GB de memoria unificada; no hay datos para RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: MLX (`mlx_lm.lora` para el adaptador; runner `zen7_qwen4_loop_ternary.py` para el bucle). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 16.1–16.4 tok/s de generación y 25.9–110.0 tok/s de prefill según la prueba, medidos en M1 Max.
- Requiere el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit` (commit `0616102dbedf4746b6f5174344029de1a59f9a6e`) por separado; el adaptador no es autocontenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zenlm/zen7-coder-35b-a3b-loop-lora` | LoRA 5.014M sobre base 35B-A3B | No disponible | Sin benchmarks; smoke test con un FAIL documentado | Apache-2.0 (bucle MIT) | Hugging Face, 0 descargas |
| `zenlm/zen7-coder-35b-a3b-mlx-4bit` | Base 35B-A3B en 4-bit MLX | No disponible | No disponible | Apache-2.0 (según la model card) | Release canónica recomendada por el autor |
| `Qwen/Qwen4-35B-A3B` | 35B-A3B (MoE) | No disponible | No disponible | No disponible en la información | Upstream en Hugging Face |
| `zenlm/zen7-35b-a3b-mlx-3bit` | Base 35B-A3B en 3-bit MLX | No disponible | No disponible | No disponible en la información | Checkpoint base requerido por este adaptador |

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta como "Pinned Research Adapter Bundle" y remite a `zenlm/zen7-coder-35b-a3b-mlx-4bit` como release canónica; no está pensado como release de producción.
- Vinculación estricta al checkpoint base: el runner bloquea la carga sobre bases con cuantización distinta (por ejemplo, ternaria) salvo `--allow-parent-mismatch`; usar el adaptador con otro base puede producir resultados inválidos.
- Pasadas de bucle superiores a 3 son experimentales: las puertas se saturan en `max_trained_passes - 1`.
- Modo de fallo documentado en código: la prueba de humo en Rust produce un empaquetado incorrecto de trits en `u8` (desplazamientos en lugar de acumulación en base 3), con desbordamiento para `i >= 3`.
- Sin benchmarks de capacidades: no hay MMLU, HumanEval, GSM8K ni equivalentes; no se puede evaluar su rendimiento frente a alternativas con datos publicados.
- Entrenamiento muy corto: 180 iteraciones con `max_seq_length=384` sobre un único dataset; la cobertura de tareas y la generalización son limitadas.
- Idiomas no especificados: la model card no lista idiomas soportados.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasas de alucinación; al tratarse de un LoRA de código agéntico, el riesgo de alucinación en APIs y librerías es relevante en producción.
- Licencia: Apache-2.0 para el adaptador y MIT para el bucle; el uso comercial depende también de la licencia del modelo base `Qwen/Qwen4-35B-A3B`, no detallada en la información disponible.
- Ecosistema limitado: solo MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Repositorio sin tracción: 0 descargas y 0 likes; tamaño de repo reportado como 0.0 GB, lo que puede indicar un empaquetado incompleto o mal reportado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Checkpoint base 3-bit MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release canónica recomendada: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Repositorio del autor: https://huggingface.co/zenlm
- Dataset, configs y runner: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- API alojada: https://api.hanzo.ai
