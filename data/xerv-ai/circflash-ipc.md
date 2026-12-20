# Xerv-AI/CircFlash-iPC

## Resumen

Torus es un modelo de lenguaje causal de 128.607.232 parámetros desarrollado por Xerv-AI, entrenado con Incremental Predictive Coding (iPC), una alternativa biológicamente inspirada a la retropropagación global extremo a extremo. Combina recurrencia circular con pesos compartidos, FlashAttention con máscara causal, salida temprana controlada por confianza y aprendizaje continuo en línea mediante `ipc_step`.

La arquitectura consta de 6 bloques Transformer únicos que se ejecutan en dos bucles (12 capas efectivas), con dimensión oculta de 1024, 16 cabezas de atención y FFN SwiGLU de 2816. El vocabulario es de 50.304 tokens (tokenizador `tiktoken` gpt2 con padding para alineación de tensor cores) y la ventana de contexto es de 512 tokens. Todo el entrenamiento, las ablaciones y los benchmarks de energía se ejecutaron en una única AMD Instinct MI300X VF en `bfloat16` con ROCm.

Su relevancia radica en explorar reglas de aprendizaje locales que reducen el grafo de autograd entre capas y permiten aprendizaje continuo en tiempo de inferencia, además de ofrecer salida temprana para ahorrar cómputo cuando la confianza del modelo es alta. Es un modelo de investigación con licencia Apache 2.0, orientado a experimentación más que a producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos × 2 bucles, 12 capas efectivas), RMSNorm pre-norm, RoPE, Flash SDPA y SwiGLU |
| Parametros totales | 128.607.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea 6 bloques Transformer únicos que se recorren dos veces, dando lugar a 12 capas efectivas. Cada bloque incluye RMSNorm, RoPE (theta = 10000), atención con Flash SDPA causal y FFN SwiGLU con `d_ff = 2816`. La especialización circular se implementa mediante compuertas residuales aprendidas por bucle y por bloque (`loop_gates[n_loops, n_unique, d_model]`). La cabeza de lenguaje está atada a los embeddings y el vocabulario se rellena a 50.304 tokens para alineación con tensor cores.

El entrenamiento usa Incremental Predictive Coding (`ipc_step`): cada bloque recibe un estado de actividad desacoplado (`detach`) y no se retiene el grafo de autograd entre capas. La señal de error de la capa superior proviene de la entropía cruzada y se propaga hacia abajo de forma amortiguada con `gamma_x = 0.90`, actualizando cada bloque localmente. El autor documenta que con `gamma_x = 1.0` y `autograd.grad` en una sola pasada el método se reduce matemáticamente a retropropagación por bloques, por lo que mantiene `gamma_x ∈ [0.85, 0.90]` para preservar la amortiguación. Los datos de entrenamiento provienen de `HuggingFaceFW/fineweb-edu` (muestra `sample-10BT`) y `yahma/alpaca-cleaned` para el ajuste supervisado. El autor reporta una iteración de escalado a 1.050 millones de tokens más pulido SFT, y una comparativa controlada frente a un Transformer causal de clase 50M con 32,77 millones de tokens.

## Capacidades

- Generación de texto causal en inglés con ventana de 512 tokens.
- Razonamiento y generación de código y matemáticas dentro de los límites de un modelo de 128M de parámetros.
- Salida temprana controlada por confianza: si `max P(y|x) >= tau` tras el primer bucle, se emite la predicción con 6 capas efectivas en lugar de 12.
- Aprendizaje continuo en línea en tiempo de inferencia mediante `ipc_step`.
- Recurrencia circular con pesos compartidos y compuertas por bucle.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Experimentación en reglas de aprendizaje local: el modelo sirve como banco de pruebas para investigar iPC frente a retropropagación por bloques, comparando perplejidad y consumo de VRAM con registros JSON incluidos en el repositorio.
- Aprendizaje continuo en dominio: mediante `ipc_step` se puede adaptar el modelo en línea a un corpus específico sin reentrenamiento completo, útil para escenarios de deriva de datos.
- Inferencia con presupuesto de cómputo variable: la salida temprana por confianza permite servir respuestas rápidas en el primer bucle y recurrir al segundo solo cuando la confianza es baja, reduciendo energía por token.
- Prototipado de asistentes de texto en inglés de bajo coste: con 128M de parámetros y 0,5 GB de pesos, cabe en GPUs de consumo para demos y pruebas de concepto.
- Evaluación de eficiencia energética en aceleradores AMD: el autor publica mediciones de potencia con `amd-smi` en MI300X, útil para estudios de consumo en ROCm.
- Generación de texto acotada a contextos cortos (≤512 tokens) en tareas de completado, resumen breve o clasificación generativa.
- Investigación en arquitecturas con pesos compartidos y recurrencia: permite estudiar el efecto de las compuertas por bucle en la especialización de capas.

## Benchmarks y rendimiento

El autor publica resultados de perplejidad de validación sobre `HuggingFaceFW/fineweb-edu` (`sample-10BT`) para distintas iteraciones del método:

| Iteración | val_ppl | Notas |
|---|---|---|
| ipc_v1 | 2116,01 | MSE local puro; desajuste de escala 1/(B*T); 24,6 % menos VRAM (19,92 GB vs 26,41 GB) |
| ipc_v2 | 273,44 | Normalización de escala corregida; skip-error directo con `skip_alpha = 0.25` |
| ipc_v3 | 145,39 | Elimina la doble pasada; con `gamma_x = 1.0` iguala al Transformer (4,9794) |
| ipc_v4_true_local | 162,08 | iPC local con MSE real, `skip_alpha = 0.0`; 24,6 % menos VRAM (19,91 GB), 18 % más lento (2,19 kJ/1M tok) |
| alt_sparse_ipc | 1307,58 | Saltar la mitad de bloques inferiores por paso; falla |
| ipc_v4_nsettle2 | No disponible | `gamma_x = 0.7, n_settle = 2`; datos truncados en la información disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128,6M de parámetros en `bfloat16` los pesos ocupan aproximadamente 0,26 GB, y el repositorio completo pesa 0,5 GB.
- GPU recomendadas: el autor entrenó y evaluó en AMD Instinct MI300X VF (196,3 GB HBM3, 304 CUs, gfx942) con PyTorch 2.13.0+rocm7.1.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se documentan requisitos mínimos concretos ni pruebas en GPUs consumer.
- Opciones de despliegue: la model card menciona un quickstart para Colab e inferencia local con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta consumo energético de 2,19 kJ por millón de tokens para `ipc_v4_true_local` y una penalización de velocidad del 18 % frente a la variante sin doble pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Torus (Xerv-AI/CircFlash-iPC) | 128,6M | 512 | iPC, recurrencia circular, salida temprana | Apache 2.0 | Hugging Face |
| Transformer causal de clase 50M (referencia del autor) | ~50M | No disponible | Retropropagación estándar | No disponible | Solo como baseline en la model card |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar Torus con el baseline de 50M del propio autor (32,77M tokens de entrenamiento); no se proporcionan otros modelos comparables.

## Limitaciones y advertencias

- Ventana de contexto muy corta (512 tokens), insuficiente para tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe documentado.
- Tamaño reducido (128,6M de parámetros): capacidad limitada de razonamiento, código y matemáticas frente a modelos de mayor escala.
- Riesgo de alucinación propio de un modelo pequeño entrenado sobre `fineweb-edu` y `alpaca-cleaned`.
- El propio autor advierte que con `gamma_x = 1.0` el método se reduce a retropropagación por bloques, por lo que el beneficio atribuible a iPC depende de mantener la amortiguación.
- La variante `alt_sparse_ipc` falla con perplejidad de 1307,58; la variante local real es un 18 % más lenta y consume 2,19 kJ/1M tokens.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia populares.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es de investigación y no se documentan garantías de robustez en producción.
- El aprendizaje continuo en línea puede introducir deriva si se aplica sin control sobre datos ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/CircFlash-iPC
- Resultados y registros JSON: carpeta `results/` dentro del repositorio del modelo
- Quickstart (Colab e inferencia local): sección "Quickstart: Colab & Local Inference + Continual Learning" de la model card
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/yahma/alpaca-cleaned
