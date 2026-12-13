# slimanerebouh83/rimal-500m-rust

## Resumen

Rimal-500M (رمال 500M) es un motor de modelos de lenguaje multilingüe de 502,8 millones de parámetros desarrollado por el usuario slimanerebouh83. Su rasgo diferencial es que se ha construido íntegramente desde cero en Rust, con kernels CUDA C propios y aceleración mediante cuBLAS, sin emplear PyTorch, TensorFlow ni pesos preentrenados de terceros. La arquitectura propietaria, denominada SAND-GQA, combina atención con consultas agrupadas (GQA), codificación posicional RoPE y un mecanismo de escalado residual aprendible por capa.

El modelo está pensado como plataforma de entrenamiento e inferencia de bajo consumo: según la model card, entrena todos sus pesos, gradientes, estado del optimizador y activaciones en 7,20 GB de VRAM sobre una única GPU gratuita de 16 GB, gracias a un optimizador propio de un solo estado (Rimal-Lion). El tokenizador BPE a nivel de byte, implementado en Rust puro, cubre árabe, inglés, francés, español, CJK y código sin tokens de desconocido.

Es relevante ahora como ejemplo de ingeniería de sistemas más que como modelo listo para producción: el repositorio pesa 0,0 GB, no registra descargas ni interacciones y la model card no documenta pesos publicados, resultados de evaluación de calidad ni datos de entrenamiento completos. Debe evaluarse con cautela antes de cualquier uso real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAND-GQA (transformer decoder-only con Grouped-Query Attention, RoPE y Sand-Gate Residual) |
| Parametros totales | 502.785.280 (502,79 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecución en FP32) |
| Idiomas soportados | ar, en, fr, es, multilingual (además CJK y código según el tokenizador) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,0 GB; no se documentan safetensors, GGUF ni otros) |

Otras especificaciones documentadas: 24 capas, `d_model = 1280`, `d_ff = 3520` con activación SwiGLU, 20 cabezas de consulta y 4 cabezas KV con `head_dim = 64`, y RoPE con `theta = 500.000`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención GQA (20 cabezas Q frente a 4 KV), lo que reduce el coste de memoria de la caché KV respecto a atención multi-cabeza completa. Incorpora RoPE con theta elevado (500.000) y una innovación propia denominada Sand-Gate Residual o α-Residual: un escalado residual aprendible por capa inicializado a 1/√(2L) para estabilizar el entrenamiento en profundidad. La alimentación usa SwiGLU con dimensión intermedia de 3520.

El entrenamiento se realiza con el optimizador Rimal-Lion, de un solo estado y basado en sign-momentum, que permite ajustar los 502,8 M de parámetros dentro de 7,20 GB de VRAM. La model card indica que los datos se transmiten en streaming desde FineWeb-2 y FineWeb-Edu mediante un script de Python, pero no especifica el número total de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multilingüe en árabe, inglés, francés y español, con soporte adicional declarado para CJK y código a través del tokenizador.
- Tokenización BPE a nivel de byte en Rust puro, sin tokens `<unk>`.
- Entrenamiento e inferencia en FP32 sobre GPU NVIDIA con kernels CUDA propios y cuBLAS.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think, visión ni audio.
- No se documentan capacidades específicas de matemáticas o generación de código más allá de la cobertura del tokenizador.

## Casos de uso

- Investigación en entrenamiento desde cero: el proyecto sirve como referencia reproducible para estudiar un pipeline completo de LLM en Rust y CUDA, con compilación en 4,80 s y un script de streaming de datos listo para usar.
- Experimentación con optimizadores de bajo consumo: Rimal-Lion permite reproducir ajustes de 500 M de parámetros en una GPU consumer de 16 GB, útil para laboratorios con hardware limitado.
- Desarrollo de kernels CUDA personalizados: los kernels de `kernels/rimal_kernels.cu` pueden reutilizarse como base para implementar operaciones propias (atención, SwiGLU, RoPE) fuera del ecosistema PyTorch.
- Procesamiento multilingüe ligero en árabe y lenguas europeas: el tokenizador byte-level sin tokens desconocidos facilita prototipos de análisis o generación en textos mixtos con código y caracteres CJK.
- Docencia y formación técnica: la base de código en Rust con dependencias mínimas es adecuada para explicar el funcionamiento interno de un transformer sin capas de abstracción de frameworks.
- Evaluación comparativa de arquitecturas: la variante Sand-Gate Residual y la GQA con 4 cabezas KV permiten medir empíricamente el efecto de estas decisiones de diseño en estabilidad y memoria.

## Benchmarks y rendimiento

La model card solo publica métricas de entrenamiento en vivo sobre Kaggle (FP32, GPU única), no resultados de evaluación de calidad:

| Metrica | Valor |
|---|---|
| VRAM utilizada | 7,20 GB / 14,56 GB |
| Pérdida (30 pasos, 30.720 tokens) | 11,5642 → 7,1479 (Δ = 4,4164) |
| Throughput medido | 725,96 tokens/s (FP32, batch=1, grad_accum=4) |
| Tiempo de compilación | 4,80 s (`cargo build --release`) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para entrenamiento: 7,20 GB en FP32 según la medición del autor; la inferencia en FP32 requeriría al menos unos 2 GB solo para pesos, más caché KV y activaciones.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA y al menos 16 GB para reproducir el entrenamiento (el autor usó una GPU gratuita de 16 GB en Kaggle); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer de 16 GB (por ejemplo, RTX 4060 Ti, RTX 4070 Ti Super o RTX 4080) para el escenario de entrenamiento documentado.
- Opciones de despliegue: binario Rust propio (`./target/release/rimal run-500m`) con `librimal_cuda.so` compilada mediante `nvcc`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 725,96 tokens/s en entrenamiento FP32 con batch=1 y acumulación de gradientes de 4; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Rimal-500M | 502,8 M | no disponible | MIT | no disponible (repo de 0,0 GB) |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF, amplia adopción |
| SmolLM2-360M | 362 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF |

La comparación es estructural: los tres modelos de referencia son transformers convencionales con pesos publicados, tokenizadores maduros y resultados de benchmarks verificables, mientras que Rimal-500M no ofrece datos de evaluación ni artefactos descargables en la información disponible.

## Limitaciones y advertencias

- No se han publicado pesos en el repositorio (0,0 GB), por lo que no es posible descargar ni ejecutar el modelo tal cual.
- Ausencia total de benchmarks de calidad: la única métrica es la pérdida de entrenamiento en 30 pasos, insuficiente para inferir capacidades reales.
- Sin datos sobre el volumen ni la composición del corpus de entrenamiento, no se puede evaluar cobertura lingüística efectiva ni sesgos.
- Riesgo elevado de alucinación y de texto incoherente en un modelo de 500 M entrenado desde cero con recursos limitados.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia en producción.
- El soporte multilingüe se declara a nivel de tokenizador, no se demuestra con evaluaciones por idioma.
- La licencia MIT permite uso comercial, pero la falta de pesos y de evaluación hace inviable un despliegue en producción responsable.
- Dependencia de toolchain específica (Rust, `nvcc`, cuBLAS) y de Linux con NVIDIA CUDA; no hay soporte documentado para otros backends.
- El identificador del autor y la fecha de creación (2026) sugieren un proyecto personal sin revisión por pares; conviene tratar las afirmaciones de la model card como no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/slimanerebouh83/rimal-500m-rust
- Repositorio de código: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
