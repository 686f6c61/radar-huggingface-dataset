# slimanerebouh83/rimal-500m-rust

## Resumen

Rimal-500M es un modelo de lenguaje multilingüe de 502,79 millones de parámetros desarrollado por el usuario slimanerebouh83. Su rasgo diferencial no es el rendimiento lingüístico, sino la implementación: el motor completo está escrito desde cero en Rust con kernels CUDA propios y aceleración mediante cuBLAS, sin emplear PyTorch, TensorFlow ni pesos preentrenados de terceros. La arquitectura, denominada SAND-GQA, combina Grouped-Query Attention, RoPE, activaciones SwiGLU y una conexión residual con escalado aprendible por capa.

El modelo se publica como prueba de concepto de ingeniería: el autor reconoce explícitamente que solo se han ejecutado 30 pasos de entrenamiento (30.720 tokens) y que la inteligencia lingüística se encuentra en línea base sin entrenar. Su relevancia actual reside en la eficiencia del motor, que alcanza el 95,7 % de la velocidad de entrenamiento en FP32 de PyTorch sobre una Tesla T4 y reduce el uso de VRAM un 22,8 % frente a Qwen2.5-0.5B gracias a un optimizador propio de un solo estado llamado Rimal-Lion.

La ficha debe leerse teniendo presente esta distinción: como motor y arquitectura es un proyecto técnicamente interesante y verificable; como modelo utilizable en producción no está todavía listo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SAND-GQA (Grouped-Query Attention + Sand-Gate Residual) |
| Parámetros totales | 502.785.280 (502,79 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento de prueba usa seq_len = 256) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar), inglés (en), francés (fr), español (es), multilingüe; el tokenizador BPE a nivel de byte cubre además CJK y código |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB; no se publican pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura SAND-GQA consta de 24 capas con dimensión oculta d_model = 1280 y dimensión de feed-forward d_ff = 3520 con activación SwiGLU. La atención usa Grouped-Query Attention con 20 cabezas de consulta y 4 cabezas de clave-valor (head_dim = 64) y RoPE con theta = 500.000. Incorpora una conexión residual con factor de escala aprendible por capa (Sand-Gate Residual, o alpha-Residual) inicializado a 1/sqrt(2L). El optimizador, Rimal-Lion, es un kernel CUDA de un solo estado basado en sign-momentum, que reduce la memoria de estados del optimizador frente a AdamW.

El tokenizador es un BPE a nivel de byte implementado en Rust puro (src/tokenizer.rs), con soporte UTF-8 y sin tokens de desconocido. El entrenamiento se ha limitado a 30 pasos sobre 30.720 tokens, con una pérdida que pasa de 11,5642 a 7,1479. No hay datos de RLHF, DPO ni ajuste por instrucciones. El motor compila con nvcc y cargo en 8,25 s y produce un binario independiente de 1,55 MB (rimal + librimal_cuda.so). No hay decodificación especulativa ni caché KV implementada en la versión v0.1.

## Capacidades

- Generación de texto autoregresiva a nivel de motor: funcional, pero con pesos sin entrenar.
- Tokenización multilingüe a nivel de byte para árabe, inglés, francés, español, CJK y código, sin tokens de desconocido.
- Entrenamiento desde cero en Rust + CUDA con optimizador propio de un estado.
- Inferencia sin caché KV (7,0 tok/s en Tesla T4), lo que limita el uso práctico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación sobre motores de entrenamiento en Rust: el proyecto sirve como referencia reproducible para implementar un entrenador completo (forward, backward, optimizador) sin frameworks de Python, con kernels CUDA y enlace a cuBLAS. Es adecuado porque el código y los scripts de compilación están documentados en la model card.
- Estudio de eficiencia de memoria en GPU: comparar el consumo de VRAM del optimizador Rimal-Lion (7,20 GB en FP32) frente a AdamW de PyTorch (9,33 GB) en la misma Tesla T4 permite evaluar alternativas de un solo estado para entrenamiento con presupuesto de memoria ajustado.
- Banco de pruebas de arquitecturas de atención: la combinación GQA con 20 cabezas Q y 4 KV, RoPE con theta = 500.000 y Sand-Gate Residual se puede replicar y medir en tareas sintéticas para estudiar estabilidad de entrenamiento.
- Tokenización multilingüe a nivel de byte: el tokenizador en Rust puro se puede reutilizar en pipelines de preprocesado para árabe, español, francés, inglés y código, al no generar tokens de desconocido.
- Docencia y divulgación: el proyecto ilustra de forma completa el ciclo de vida de un LLM (tokenizador, arquitectura, optimizador, kernels CUDA, benchmarking) con un binario de 1,55 MB, lo que facilita su uso en cursos de sistemas de aprendizaje automático.
- Integración como motor embebido: el binario standalone de 1,55 MB y la ausencia de dependencias de Python lo hacen candidato para entornos con restricciones de despliegue, una vez completado el preentrenamiento y añadida la caché KV.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA Tesla T4 (sm_75, 15.360 MiB) con ajustes idénticos de FP32 (seq_len = 256, grad_accum = 4, batch efectivo de 1.024 tokens por paso):

| Modelo / motor | Parámetros | Optimizador (FP32) | VRAM de entrenamiento (GB) | Velocidad de entrenamiento (tok/s) | Velocidad de inferencia (tok/s) | Tamaño del binario |
|---|---|---|---|---|---|---|
| Rimal-500M (Rust + CUDA v0.1) | 502,79 M | Rimal-Lion (1 estado) | 7,20 | 760,0 | 7,0 (sin KV-cache) | 1,55 MB |
| Qwen2.5-0.5B (PyTorch) | 494,03 M | AdamW (2 estados) | 9,33 | 793,8 | 28,3 (con KV-cache) | ~2.500 MB |
| SmolLM2-360M (PyTorch) | 361,82 M | AdamW (2 estados) | 6,88 | 1.028,4 | 26,3 (con KV-cache) | ~2.500 MB |

| Modelo | Tokens de preentrenamiento | BPB multilingüe held-out (Ar/En/Fr, menor es mejor) | ARC-Easy (20 preguntas, zero-shot) |
|---|---|---|---|
| Qwen2.5-0.5B | 18 billones | 0,866 | 65,0 % |
| SmolLM2-360M | 4 billones | 1,224 | 70,0 % |
| Rimal-500M (v0.1) | 30.720 tokens (30 pasos) | sin preentrenar (línea base) | 25,0 % (línea base aleatoria) |

## Requisitos de hardware

- VRAM de entrenamiento medida: 7,20 GB en FP32 con el optimizador Rimal-Lion sobre Tesla T4 (15.360 MiB).
- VRAM de inferencia estimada: no disponible; el autor no publica mediciones de inferencia por cuantización.
- GPU recomendadas: el benchmark se ejecutó en NVIDIA Tesla T4 (sm_75). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de sm_75 o superior y la compilación con nvcc + cuBLAS sugieren que funcionaría en tarjetas NVIDIA recientes, pero no hay mediciones publicadas.
- Despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI. El único método documentado es compilar los kernels con nvcc y el binario con cargo, y ejecutar ./target/release/rimal run-500m.
- Latencia y throughput: 760,0 tok/s en entrenamiento y 7,0 tok/s en inferencia (sin KV-cache) sobre Tesla T4. La ausencia de caché KV penaliza fuertemente la decodificación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento lingüístico | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Rimal-500M | 502,79 M | no disponible | sin preentrenar (ARC-Easy 25 %) | MIT | no disponible en el repo (0.0 GB) |
| Qwen2.5-0.5B | 494,03 M | no disponible en la información proporcionada | BPB 0,866; ARC-Easy 65,0 % | no disponible en la información proporcionada | disponible (referencia del benchmark) |
| SmolLM2-360M | 361,82 M | no disponible en la información proporcionada | BPB 1,224; ARC-Easy 70,0 % | no disponible en la información proporcionada | disponible (referencia del benchmark) |

La comparativa relevante no es de calidad lingüística, donde Rimal-500M queda muy por detrás por falta de preentrenamiento, sino de eficiencia de motor: menor VRAM de entrenamiento que Qwen2.5-0.5B y velocidad de entrenamiento cercana a PyTorch, con un binario tres órdenes de magnitud más pequeño.

## Limitaciones y advertencias

- El modelo no está preentrenado: solo 30 pasos y 30.720 tokens. Su salida es equivalente a una línea base aleatoria (ARC-Easy 25 %). No debe usarse para generación de texto real.
- No se publican pesos en el repositorio (tamaño 0.0 GB); no es posible cargar el modelo tal cual.
- La inferencia carece de caché KV, lo que reduce el rendimiento a 7,0 tok/s y hace inviable el uso interactivo.
- No hay datos sobre sesgos, alucinación o comportamiento multilingüe real, al no existir preentrenamiento.
- La licencia MIT permite uso comercial, pero el estado actual del proyecto no ofrece garantías de calidad ni de soporte.
- El proyecto depende de CUDA y de una GPU NVIDIA (sm_75 o superior según el benchmark); no hay soporte documentado para CPU ni para otras aceleradoras.
- La longitud de contexto no está especificada; el único valor conocido es seq_len = 256 durante el entrenamiento de prueba.
- El autor declara explícitamente que se trata de una prueba de concepto de motor y arquitectura, no de un modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slimanerebouh83/rimal-500m-rust
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
