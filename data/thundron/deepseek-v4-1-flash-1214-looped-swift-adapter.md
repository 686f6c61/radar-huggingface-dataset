# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter

## Resumen
DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter es un adaptador de tipo LoRA publicado por el usuario thundron sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo completo: pesa aproximadamente 63 MB en BF16 (126 MB en FP32) y añade al modelo base capacidades de profundidad recurrente (looping en las capas L24–35 con una "coda" en L36–37), compresión de trazas de razonamiento (Offline Swift) y un mecanismo adaptativo denominado `phase_latch` que decide cuándo escalar de T=1 a T=2/3 pasos de cómputo.

El adaptador está empaquetado en formato MLX para Apple Silicon y forma parte de una familia de artefactos ("Megazord") que incluye parches de abliteración, GGUF cuantizados y builds EXL3 para DGX Spark. Su relevancia inmediata radica en que reduce la longitud de las trazas de razonamiento sin degradar la precisión en HumanEval+, y en que preserva de forma bit-exacta la salida del modelo base con T=1, lo que permite usarlo como capa adicional sin reentrenar el drafter de decodificación especulativa DSpark.

El modelo base apunta a una arquitectura MoE con 384 expertos enrutados (etiquetados MXFP4), capacidades de visión, tool calling y un contexto que el autor menciona de hasta 1M de tokens en las builds EXL3. La licencia declarada del adaptador es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE con profundidad recurrente (looped transformer, `LoopCD`) y mecanismo adaptativo `phase_latch`; el modelo base es DeepSeek-V4.1-Flash-1214 |
| Parámetros totales | ~31,5 M (adaptador); params del modelo base no disponibles |
| Parámetros activos | No aplica al adaptador (LoRA rank-16); params activos del base no disponibles |
| Longitud de contexto | No disponible para el adaptador; el base es citado con hasta 1M de tokens en las builds EXL3 |
| Tipos de cuantización | BF16 (~63 MB), FP32 (~126 MB); el adaptador en sí no se cuantiza |
| Idiomas soportados | en, zh, ru, it, fr (según la model card) |
| Licencia | MIT |
| Formato de pesos | MLX (librería `mlx`, Apple Silicon) |
| Repo principal | thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter |

## Arquitectura y entrenamiento
El adaptador añade LoRA de rango 16 sobre atención y expertos compartidos en las capas L24–35 (bloque "core") con un `WorkspaceEntry` convexo con rank 128 y `b_init_scale=12.0`, más LoRA de rango 16 en las capas L36–37 ("coda"). Las capas L38–39 permanecen estrictamente congeladas para no romper la decodificación especulativa de 5 tokens del drafter DSpark. Los 384 expertos enrutados MXFP4 del modelo base permanecen congelados (KLD = 0.000 frente al base oficial).

El entrenamiento del adaptador combina trazas on-policy verificadas en sandbox del modelo base (561 filas sobre Codeforces `stdin/stdout`, DAPO-Math `\boxed{}`, KodCode `py_assert`, trazas con estado y retención KL-only), con selección Best-of-N de la respuesta más corta correcta (compresión media de −14,67% y −25,59% frente a la más larga) y decontaminación por 13-gramos a nivel de token (0/561 de contaminación). Los objetivos incluyen Dual Progressive Margin, Partial-Span Anchor Dropout (0,35), CoT Clause Elision (0,35 × 0,20) y un anclaje KL Top-128 con `lam_kl=0.1`.

## Capacidades
- Generación de texto y razonamiento en modo thinking (la model card menciona "etiquetas think" con IDs de control)
- Razonamiento con profundidad adaptativa: el multiplicador T (1 → 2 → 3) se decide por señales gratuitas del paso T=1 (divergencia inter-stream en L35, `hc_mult=4`, y EMA de entropía de logits con `ema_alpha=0.08`)
- Codificación: entrenado con trazas verificadas de Codeforces, KodCode y DAPO-Math
- Matemáticas con formato `\boxed{}` (por las trazas de entrenamiento DAPO-Math)
- Tool calling / function calling (etiquetado en la model card y capacidades del base)
- Capacidades de visión e imagen-texto-a-texto (heredadas del base y declaradas en el pipeline)
- Multilingüe en cinco idiomas: inglés, chino, ruso, italiano y francés
- Compatible con decodificación especulativa DSpark sin reentrenar el drafter
- Compresión de trazas de razonamiento ("Offline Swift") sin degradación significativa de precisión (ver resultados)
- Integración en Apple Silicon vía MLX

## Casos de uso
- **Compresión de razonamiento en producción:** el adaptador reduce la longitud de la traza sin perder precisión (median 340,5 → 293,0 tokens en HumanEval+ con −13,95% de longitud y precisión 90,24% vs 91,46% del base). Se aplica a cualquier pipeline que genere cadenas de razonamiento largas y quiera reducir latencia y coste de salida por petición.
- **Inferencia en Apple Silicon:** al estar empaquetado en MLX y pesar ~63 MB en BF16, es directamente cargable en Macs con chip de la serie M bajo el runtime MLX, evitando dependencias CUDA para ejecuciones locales del modelo base.
- **Razonamiento adaptativo coste-consciente:** el `phase_latch` con trigger de stall permite ejecutar T=1 en peticiones triviales y escalar automáticamente a T=2/3 en peticiones complejas, equilibrando latencia y calidad sin intervención manual.
- **Pipelines de generación de código con verificación:** las trazas se entrenaron con `py_assert` (KodCode) y `stdin/stdout` de Codeforces, por lo que encaja en flujos de generación y testeo automático de funciones Python o soluciones competitivas.
- **Agentes con tool calling:** el modelo base soporta tool calling; el adaptador conserva esa capacidad (las capas L38–39 permanecen congeladas) y puede integrarse en bucles multi-paso con contexto largo heredado del base.
- **Evaluación e investigación de recurrent-depth transformers:** el adaptador sirve como referencia reproducible para estudiar el efecto del looping en NLL/KL (resultados publicados en la model card con test exacto de signos sobre N=40 filas).
- **Complemento a la decodificación especulativa DSpark:** al congelar L38–39 y mantener bit-exact T=1, el adaptador se aplica sobre el base sin invalidar el drafter de 5 tokens, útil en despliegues donde ya se emplea DSpark.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para el adaptador en formatos como MMLU, GSM8K o similares. La model card sí incluye métricas de validación propias (NLL y KL sobre 40 filas estratificadas) y un resultado downstream en HumanEval+:

| Arm | Mean Val NLL | Δ NLL vs Stock T=1 | Mean KL vs Stock T=1 |
|---|---:|---:|---:|
| Stock Base (T=1, bit-exact) | 0.4361 | 0.0000 | 0.0000 |
| 1-Pass Same-LoRA Control (T=1) | 0.4259 | −0.0102 | 0.0035 |
| Looped T=2 (ω=0.0) | 0.4300 | −0.0062 | 0.0150 |
| Looped T=3 (ω=0.0) | **0.4237** | **−0.0125** | 0.0101 |
| Looped T=3 + LoopCD (ω=0.3) | 0.4261 | −0.0100 | 0.0128 |

| Comparación | Victorias / Derrotas | p-valor exacto |
|---|---:|---:|
| T=3 vs Stock T=1 | 36 / 4 | < 1e-6 |
| T=3 vs 1-Pass Same-LoRA Control | 29 / 11 | 0.006427 |
| T=3 + LoopCD (ω=0.3) vs Stock T=1 | 33 / 7 | 0.000042 |
| T=3 + LoopCD (ω=0.3) vs 1-Pass Control | 14 / 26 | 0.080690 |

Resultado downstream (LoRA plegado en `IQ2_XXS-Engram-Q3_K`, 2,38 bpw, en `llama.cpp` sobre HumanEval+ 164/164): longitud mediana de completado 340,5 → 293,0 tokens (−13,95%); precisión 90,24% (148/164) frente al 91,46% (150/164) del modelo oficial a precisión completa (McNemar exacto p=0,727).

## Requisitos de hardware
- Adaptador: ~63 MB en BF16, ~126 MB en FP32. Cabe en cualquier Mac con chip de la serie M por su format MLX.
- Modelo base: el tamaño del base no se detalla en la información; las builds mencionadas indican despliegue en 1× DGX Spark (108,5 GiB) en cuantización EXL3 a 1,55 bpw y GGUF de 6 tiers (2,38 bpw en el tier más agresivo citado).
- GPUs recomendadas: no disponibles de forma explícita; los artefactos cubren Apple Silicon (MLX) y DGX Spark (EXL3). No hay datos de A100, H100 ni RTX 4090.
- Sí cabe en hardware consumer: el adaptador sí; el base, solo en cuantizaciones GGUF de 6 tiers que el autor publica aparte.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp para los GGUF cuantizados (`IQ2_XXS-Engram-Q3_K` citado), y el stack EXL3 para DGX Spark. vLLM, TGI y Ollama no aparecen mencionados.
- Latencia y throughput: no disponibles; la única métrica relacionada es la reducción de longitud de la respuesta (−13,95% en tokens medianos en HumanEval+), que afecta indirectamente al throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter | ~31,5 M (adaptador) | No disponible (hasta 1M en EXL3 del base) | MIT | Hugging Face (MLX) | Adaptador recurrent-depth + compresión |
| thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter | 126 MB (FP32) | No disponible | MIT | Hugging Face | Variante autocontenida sin abliteración |
| thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch | 4,4 GB | No disponible | No disponible | Hugging Face | Patch de abliteración (82 dense writers) |
| thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF | Tamaño no disponible | No disponible | No disponible | Hugging Face | GGUF listo para ejecutar (Swift-T1, DSpark, mmproj) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | Hugging Face | Modelo base oficial |

No se dispone de comparación con modelos de terceros (Llama, Qwen, Gemma, etc.) porque la información proporcionada solo cubre la familia del mismo autor.

## Limitaciones y advertencias
- El adaptador depende íntegramente del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`; no es un modelo autónomo.
- Está empaquetado en MLX, por lo que su uso directo está restringido a Apple Silicon salvo que se convierta o se pliegue en las builds GGUF/EXL3 publicadas aparte.
- El mecanismo `phase_latch` está ligado a IDs de control específicos del modelo base (por ejemplo `<think>=128821` y conjunto de salida `[128822, 128825, 128806, 128840, 1]`); cambios en el tokenizador o en el modelo base invalidarían el trigger.
- La evaluación principal del adaptador se hace sobre N=40 filas de validación y una única métrica downstream en HumanEval+ (164 problemas); no hay cobertura publicada en MMMU, GSM8K, MMLU ni en tareas de agente o visión.
- El resultado en HumanEval+ (90,24% vs 91,46%) es una caída de 2 problemas sobre 164 y el autor la reporta como no significativa (p=0,727), pero la muestra es pequeña.
- Los beneficios reportados en NLL y compresión se han medido sobre datos de validación del autor; no hay validación independiente.
- Las builds GGUF/EXL3 de la familia incluyen variantes "uncensored" con abliteración (coeficiente 1,20). Este adaptador en concreto declara 0,0 de abliteración, pero conviene revisar qué artefacto se despliega en cada caso.
- Riesgo de alucinación y sesgos: no hay estudio publicado. Aplica el comportamiento heredado del modelo base, cuya ficha de sesgos no se incluye aquí.
- El idioma no inglés tiene cobertura declarada (zh, ru, it, fr) pero sin métricas publicadas por idioma.
- Repositorio con 0 descargas en la fecha de consulta; madurez de producción no demostrada fuera del benchmark HumanEval+.

## Enlaces
- Repositorio Hugging Face del adaptador: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter
- Repositorio del adaptador autocontenido (126 MB): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche de abliteración (4,4 GB): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- GGUF limpio (6 tiers): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- GGUF uncensored (6 tiers): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- EXL3 para 1× DGX Spark (limpio): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- EXL3 para 1× DGX Spark (uncensored): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Papers citados en las tags: arXiv 2608.07935, arXiv 2610.02185 y arXiv 2611.11901 (los identificadores aparecen en las tags de la model card; no se dispone de títulos ni URLs completas en la información proporcionada)
