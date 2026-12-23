# zenlm/zen7-35b-a3b-ternary-loop-lora

## Resumen

Zen7-35B-A3B Ternary + Looped LoRA (repositorio `zenlm/zen7-35b-a3b-ternary-loop-lora`) es un paquete de adaptadores LoRA de investigación publicado por Hanzo AI y Zoo Labs Foundation bajo licencia Apache-2.0. No es un modelo autonomo: requiere un checkpoint base compatible (`zenlm/zen7-35b-a3b-mlx-3bit`, derivado de `Qwen/Qwen4-35B-A3B`) y un runner de MLX para funcionar. El paquete combina dos componentes: un adaptador LoRA de identidad y runtime nativo de 5,014 M de parametros (rank 16) y un adaptador recurrente que aplica profundidad en bucle sobre las capas fisicas L12-L27.

El modelo base es un MoE `qwen4_moe` de 35B parametros totales y 3B activos, con 40 capas fisicas, 256 expertos enrutados, atencion hibrida Gated DeltaNet (lineal) mas atencion completa, y compresion ternaria de 1,58 bits aplicada a 25,77B parametros MoE mediante cuantizacion Lloyd-Max. El adaptador recurrente repite el bloque central tres veces, generando 72 capas virtuales efectivas.

Su relevancia es fundamentalmente experimental: demuestra una receta completa de compresion ternaria mas profundidad recurrente sobre hardware Apple Silicon (MLX), con trazabilidad de commits y manifiestos de cuantizacion. No obstante, el propio autor advierte de que la base ternaria se obtuvo por doble PTQ (BF16 a 3 bits a ternario) sin QAT, lo que introduce ruido de cuantizacion en tareas de recall estructurado y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen4 MoE: atencion lineal Gated DeltaNet + atencion completa, PLE) con adaptador LoRA y profundidad recurrente en bucle |
| Parametros totales | 35B en el modelo base (25,77B en parametros MoE enrutados comprimidos a ternario) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la API alojada anuncia 1M de contexto, no verificable para este adaptador) |
| Tipos de cuantizacion | Ternaria 1,58 bits (Lloyd-Max/TWN sobre {-gamma, 0, +gamma}, group_size=32), almacenada como MLX 2-bit affine; base de origen en 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX): `adapters.safetensors` (20.076.542 bytes) y adaptador recurrente (24.515.568 bytes); biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) tiene 40 capas fisicas, 256 expertos MoE enrutados y un diseno hibrido que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa, mas PLE (probablemente embeddings posicionales lineales). Sobre el se aplica una compresion ternaria de 1,58 bits a 25.769.803.776 parametros MoE repartidos en 96 tensores (capas L4-L35), preservando las capas de borde (0-3 y 36-39), la atencion densa, GDN y el experto compartido. El cuantizador usa tres iteraciones de Lloyd-Max/TWN con solucion cerrada L2-optima, con una densidad media de ceros de 0,3223 y una entropia media de 1,5846 bits por trit; el resultado ocupa 22,96 GB en MLX 2-bit affine (1,070x respecto a los 24,57 GB de la fuente de 3 bits).

El adaptador LoRA tiene rank 16, escala 16,0, 24 capas y 5,014 M de parametros (0,009% del total), apuntando a `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`; los 256 expertos MoE dispersos y `linear_attn` permanecen congelados. El adaptador recurrente repite las capas fisicas L12-L27 (`core_start=12`, `core_end=28`) con `num_passes=3` y `max_trained_passes=3`, con mezcladores en las capas 15, 19, 23 y 27 y Open-Channel v4 (`delta_rms_match=true`), produciendo 72 capas virtuales. Mas de 3 pasadas se marca como experimental.

El entrenamiento se realizo en Apple M1 Max con MLX: 180 iteraciones sobre `hanzoai/zen-agentic-dataset` (subconjunto `data/zen7-identity`), AdamW con decaimiento coseno de 1e-4 a 1e-5, warmup de 15, `max_seq_length=384`, `seed=42`, `grad_checkpoint=true` y `mask_prompt=true`. La perdida de validacion bajo de 4,833 a 0,763 (-4,07 nats) en 180 iteraciones (iter 1: 4,833; iter 45: 2,036; iter 90: 1,086; iter 180: 0,763). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen4 MoE (capacidad heredada del base, no verificada en este adaptador).
- Identidad y runtime nativo de Zen 7: el LoRA fija la identidad del modelo y su descripcion de arquitectura (se observa en el smoke test).
- Razonamiento multi-paso mediante profundidad recurrente: T=3 pasadas sobre el bloque central, equivalente a 72 capas virtuales.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado y la model card no las detalla).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision, audio: no disponible.

## Casos de uso

- Investigacion sobre profundidad recurrente en transformers: el adaptador permite experimentar con bucle de capas (T=3, 72 capas virtuales) sobre un MoE de 35B sin reentrenar el modelo completo, usando `mixer_layers` y Open-Channel v4 como puntos de control.
- Evaluacion de cuantizacion ternaria extrema: sirve para medir el impacto de la compresion Lloyd-Max de 1,58 bits en un MoE real, comparando la perdida de validacion (4,833 a 0,763) y el comportamiento en tareas de recall frente a la base de 3 bits.
- Prototipado en Apple Silicon: con 23,08 GB de memoria unificada pico y 6,9 tok/s en M1 Max, es viable ejecutar un MoE de 35B en un portatil con 32 GB de RAM unificada, algo imposible en BF16.
- Reproduccion de pipelines de cuantizacion: el manifiesto `ternary_manifest.json` y los commits fijados permiten reproducir la cadena BF16 a 3 bits a ternario y auditar la receta de compresion.
- Desarrollo de adaptadores de identidad y alineacion ligera: el LoRA de 5,014 M de parametros (0,009% del total) demuestra como fijar identidad y comportamiento con un coste de entrenamiento minimo (180 iteraciones, secuencia 384).
- Base para fine-tuning posterior: al congelar los expertos MoE y entrenar solo atencion y experto compartido, el adaptador puede servir como punto de partida para especializaciones de dominio sin tocar los 25,77B parametros ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un smoke test sin evaluar (bare prompt, sin system prompt) que no constituye un benchmark de capacidades:

| Metrica | Valor |
|---|---|
| Velocidad de generacion (M1 Max, 1,58-bit + T=3) | 6,9 tok/s |
| Memoria unificada pico | 23,08 GB |
| Velocidad antes del adaptador (smoke) | 20,0 tok/s |
| Perdida de validacion (180 iter) | 4,833 a 0,763 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,08 GB pico observados en Apple M1 Max con la base ternaria de 1,58 bits y T=3; el peso comprimido ocupa 22,96 GB en MLX 2-bit affine.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (M1 Max, M2 Max, M3 Max, M4 Max). El repositorio usa la biblioteca MLX, por lo que no hay soporte nativo para CUDA en este paquete.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 32 GB o mas; no es viable en GPUs NVIDIA de consumo con 24 GB en esta configuracion.
- Opciones de despliegue: MLX con el runner `zen7_qwen4_loop_ternary.py` (incluido en `hanzoai/zen-agentic-dataset`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 6,9 tok/s en M1 Max con el adaptador y T=3; 20,0 tok/s en el smoke previo al adaptador.
- Requisito adicional: el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit` debe descargarse por separado; el runner impone compatibilidad de cuantizacion del padre salvo que se pase `--allow-parent-mismatch`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen7-35b-a3b-ternary-loop-lora (este) | 35B totales / 3B activos (adaptador de 5,014 M) | No disponible | Ternaria 1,58 bits + LoRA | Apache-2.0 | Hugging Face, requiere base MLX 3-bit |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B / 3B | No disponible | 3 bits MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | BF16 (upstream) | No disponible en la informacion | Hugging Face |
| zenlm/zen7-35b-a3b (release canonico) | 35B / 3B | 1M (segun API alojada) | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia Zen 7 y su upstream porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Doble PTQ sin QAT: la base ternaria se obtuvo encadenando BF16 a 3 bits a ternario (`source_was_requantized=true`), lo que introduce ruido de cuantizacion en recall de listas multi-elemento y generacion de codigo estructurado; el autor recomienda ejecutar Lloyd-Max o QAT directamente desde los pesos BF16 de Qwen4-35B-A3B para produccion.
- No es un modelo autonomo: sin el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit` y el runner compatible no carga; el repositorio pesa 0,0 GB porque solo contiene adaptadores.
- Profundidad recurrente experimental: mas de 3 pasadas (`T>3`) no estan entrenadas y las puertas de bucle se saturan en `max_trained_passes - 1`.
- Dependencia de MLX: el paquete esta orientado a Apple Silicon; no hay pesos GGUF ni soporte CUDA documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de capacidades ni de fidelidad factual.
- Idiomas: no disponibles; el campo de idiomas del repositorio esta vacio.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base upstream (Qwen4-35B-A3B) tiene su propia licencia no detallada aqui y debe verificarse antes de produccion.
- Rendimiento bajo: 6,9 tok/s en M1 Max con el adaptador activo, insuficiente para muchas cargas interactivas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-15 y actualizado el 2026-12-18.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Checkpoint base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release canonico Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Organizacion ZenLM: https://huggingface.co/zenlm
- Dataset, configuraciones y runner: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- API alojada: https://api.hanzo.ai
