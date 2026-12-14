# RaameshB/qwen35-0.8b-gdn2-kl0-sft

## Resumen

Qwen3.5-0.8B GDN-2 (KL=0 Tiled, Post-Trained 538 Steps) es un checkpoint experimental de upcycling publicado por el usuario RaameshB sobre el modelo base Qwen/Qwen3.5-0.8B. El autor sustituye el mecanismo de atención lineal del modelo original por una variante GDN-2 (Gated DeltaNet de segunda generación) inicializada con puertas en modo tiled y divergencia KL exactamente cero respecto al checkpoint de partida, y después aplica un ajuste fino supervisado de 538 pasos. El modelo se creó para la White Circle Halo Competition, un certamen orientado a experimentos de atención lineal y arquitecturas híbridas.

La relevancia del artefacto es fundamentalmente metodológica: documenta con detalle cómo inicializar un mecanismo de atención lineal con equivalencia funcional exacta al original (KL=0), qué hiperparámetros se usaron y qué resultados se obtuvieron en un presupuesto de entrenamiento muy corto (unos 21 minutos en una A100 de 80 GB). El autor reconoce explícitamente que el checkpoint final no supera al SFT del modelo stock, por lo que debe tratarse como material de investigación y no como un modelo listo para producción.

El modelo es de tamaño reducido (0,8B de parámetros según el nombre y el modelo base), con ventana de entrenamiento de 16.384 tokens, licencia Apache 2.0 y pesos en BF16 tanto en safetensors como en GGUF. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal GDN-2 (gated delta net de segunda generación), tipo `qwen3_5_text` / `qwen3_5_gdn2` |
| Parametros totales | 0,8B (según nombre del modelo y modelo base; no verificado en la información) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 16.384 tokens (longitud máxima de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; el formato GGUF permite cuantizaciones posteriores (no se listan niveles concretos) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 (pesos); kernels GDN-2 Triton bajo MIT |
| Formato de pesos | safetensors (BF16, `model.safetensors`, 1,73 GB) y GGUF (BF16, `qwen35-0.8b-gdn2-kl0-bf16.gguf`, 1,73 GB, 338 tensores BF16, 54 tensores de puerta) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y sustituye su atención lineal por GDN-2 (`linear_attn_type: "gdn2"`), una variante de gated delta net implementada con kernels Triton del proyecto flash-linear-attention (`fla_gdn2_gva`). La conversión usa una inicialización de puertas en modo tiled que garantiza KL = 0 exacto respecto al checkpoint original, es decir, el modelo convertido reproduce funcionalmente al stock antes de cualquier entrenamiento. El ajuste fino emplea LoRA con r=32 y alpha=64 sobre `q/k/v/o/gate/up/down_proj`, más entrenamiento completo de los módulos `linear_attn` (113,2M parámetros densos de puerta y 202,0M parámetros base entrenables). El optimizador es AdamWBF16 con lr base 4e-5 y 2e-4 (5x) sobre las puertas GDN-2, schedule coseno, `max_length=16384`, packing activado y semilla 42, durante 538 pasos (train_loss final 0,7389) en una NVIDIA A100-SXM4-80GB.

El dataset de entrenamiento consta de 3.800 filas: 2.200 filas multirretorno de corrección de bugs en Python, 1.200 continuaciones de módulos Python derivadas de 2.824 problemas verificados de KodCode/KodCode-V1 y 400 continuaciones de HuggingFaceFW/fineweb-edu (sample-10BT). No se menciona RLHF ni DPO. La innovación técnica principal es el esquema de inicialización tiled con KL=0, que permite arrancar el entrenamiento sin degradar la función original; el autor reporta que GDN-2 rompió simetría correctamente (`var_b: 0 -> 0,00620`, `b_w_l2: 0 -> 1,104`, `max_state_norm_32k = 56,48`).

## Capacidades

- Generación de texto y continuaciones de documentos largos, con contexto de entrenamiento de hasta 16.384 tokens.
- Corrección de bugs en Python en contextos largos (4K–32K tokens), evaluada mediante prompts de bug-fix multirretorno.
- Continuación de módulos Python, entrenada sobre problemas verificados de KodCode.
- Razonamiento sobre código y matemáticas básicas derivado del modelo base Qwen3.5-0.8B (no se detallan capacidades específicas en la model card).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles; el entrenamiento se centró en Python y texto educativo en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en atención lineal: el checkpoint sirve para reproducir el experimento de upcycling GDN-2 con KL=0 y comparar curvas de pérdida y simetría de puertas frente al modelo stock, usando el script `a100_kl0_script.py` del repositorio halo.
- Estudio de inicialización de mecanismos lineales: permite analizar cómo afecta la inicialización tiled a la varianza de las puertas (`var_b`) y a la norma del estado en contextos de 32K durante el entrenamiento.
- Corrección de bugs en Python con contexto largo: el modelo fue entrenado específicamente con 2.200 filas de bug-fix multirretorno y puede emplearse como baseline en pipelines de evaluación de reparación de código con ventanas de 4K a 32K tokens.
- Continuación de módulos Python: adecuado para experimentos de autocompletado de módulos en entornos de investigación, aprovechando las 1.200 filas de continuaciones derivadas de KodCode.
- Evaluación comparativa de checkpoints: al incluir pesos safetensors y GGUF BF16 del mismo checkpoint, permite medir diferencias de rendimiento entre el runtime de Hugging Face y llama.cpp sobre la misma arquitectura `qwen3_5_gdn2`.
- Docencia y divulgación: útil como ejemplo reproducible de post-entrenamiento corto (538 pasos, ~21 minutos en A100) con LoRA más módulos lineales completos, para explicar compromisos entre coste y calidad.
- Baseline negativo controlado: dado que el autor reporta que el modelo no supera al SFT stock, puede usarse como referencia de lo que no funciona en un presupuesto de entrenamiento tan reducido.

## Benchmarks y rendimiento

Resultados medidos por el autor en 1x A100-SXM4-80GB con semilla 42:

| Checkpoint | Pasos | PG19 32K PPL ↓ | Bug-Fix Long pass@1 (60 prompts, 4K–32K) ↑ | HumanEval Short pass@1 (40 prompts) ↑ |
|---|---:|---:|---:|---:|
| stock_step0 | 0 | 25,33 | 0,433 | 0,175 |
| gdn2_kl0_step0 | 0 | 25,33 | 0,433 | 0,175 |
| stock_sft | 538 | 24,23 | 0,367 | 0,000 |
| gdn2_kl0_sft_time | 364 | 28,67 | 0,300 | 0,000 |
| gdn2_kl0_sft_step (este repo) | 538 | 25,63 | 0,317 | 0,025 |

El autor indica que, con este presupuesto corto (538 pasos a 2,471 s/paso frente a 1,670 s/paso del stock), GDN-2 rompió simetría correctamente pero no superó a `stock_sft`. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,6–2 GB solo para pesos (1,73 GB de safetensors), más overhead de activaciones y caché KV; el autor no publica cifras de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100-SXM4-80GB (sm80). Para inferencia, cualquier GPU con al menos 4–6 GB de VRAM debería ser suficiente en BF16, aunque no se confirma en la información.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en GPUs integradas con suficiente memoria unificada; no confirmado por el autor.
- Opciones de despliegue: el repositorio incluye GGUF BF16 con arquitectura `qwen3_5_gdn2`, pensado para llama.cpp y derivados (Ollama, etc.); los pesos safetensors requieren un runtime que soporte la arquitectura `qwen3_5_text` con atención GDN-2 (no se especifica compatibilidad con vLLM o TGI).
- Latencia y throughput: el autor reporta 2,471 s/paso durante el entrenamiento, pero no publica métricas de inferencia (tokens/s, latencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B GDN-2 (este repo) | 0,8B | 16.384 (entrenamiento) | PG19 32K PPL 25,63; Bug-Fix 0,317; HumanEval 0,025 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B stock + SFT | 0,8B | 16.384 (entrenamiento) | PG19 32K PPL 24,23; Bug-Fix 0,367; HumanEval 0,000 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base (stock_step0) | 0,8B | no disponible | PG19 32K PPL 25,33; Bug-Fix 0,433; HumanEval 0,175 | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros modelos de 0,8B de la misma categoría (por ejemplo, variantes de atención lineal de otros proyectos) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce que el checkpoint no supera al SFT del modelo stock en las métricas medidas; no debe presentarse como una mejora de rendimiento.
- La caída de HumanEval Short pass@1 de 0,175 (stock_step0) a 0,025 sugiere degradación severa en generación de código corto tras el ajuste.
- El presupuesto de entrenamiento es muy corto (538 pasos, ~21 minutos), lo que limita la generalización y hace probable el sobreajuste al dataset de 3.800 filas.
- El dataset de entrenamiento está sesgado hacia Python y texto educativo en inglés; no se declaran idiomas soportados ni cobertura multilingüe.
- Riesgo de alucinación y de errores factuales no evaluado en la model card; no hay datos de robustez ni de seguridad.
- Compatibilidad de despliegue limitada: la arquitectura `qwen3_5_gdn2` requiere runtimes que soporten las kernels GDN-2; no se confirma soporte en vLLM, TGI u Ollama.
- La licencia Apache 2.0 cubre los pesos, pero los kernels GDN-2 Triton (`fla_gdn2_gva`) están bajo MIT con atribución a Songlin Yang, Yu Zhang y Zhiyuan Li (fla-org/flash-linear-attention); es necesario conservar esa atribución.
- El recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él; el dato de 1,73 GB corresponde al tamaño del archivo de pesos, no a un recuento exacto.
- No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval completo) más allá de los tres conjuntos reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaameshB/qwen35-0.8b-gdn2-kl0-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Repositorio de código de entrenamiento (halo, rama `work`): https://github.com/WC-Halo-Team-James-and-Raamesh/halo
- Script de entrenamiento: `scripts/benchmarks/gdn2_0p8b_replication/a100_kl0_script.py` (dentro del repositorio anterior)
- Kernels de atención lineal (flash-linear-attention): https://github.com/fla-org/flash-linear-attention
- Dataset KodCode-V1: https://huggingface.co/datasets/KodCode/KodCode-V1
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
