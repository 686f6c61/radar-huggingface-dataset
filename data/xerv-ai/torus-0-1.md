# Xerv-AI/Torus-0.1

## Resumen

Torus-0.1 es un modelo de lenguaje causal de 128,6 millones de parámetros desarrollado por Xerv-AI, entrenado con una variante de *predictive coding* incremental (iPC) que sustituye la retropropagación global end-to-end por actualizaciones locales por bloque con propagación de error amortiguada. La arquitectura combina recurrencia circular con pesos compartidos (6 bloques únicos ejecutados dos veces, 12 capas efectivas), FlashAttention con máscara causal, salida temprana condicionada por confianza y aprendizaje continuo en línea mediante el paso `ipc_step`.

El modelo se presenta como una alternativa biológicamente inspirada a los transformers causales convencionales, con el objetivo declarado de reducir el consumo de memoria de entrenamiento (hasta un 24,6 % menos de VRAM según la model card) y habilitar ajuste en tiempo de inferencia sin reentrenamiento completo. Tiene una ventana de contexto de 512 tokens, vocabulario tiktoken de 50.304 entradas y está entrenado sobre fineweb-edu y alpaca-cleaned.

Es relevante ahora por su enfoque experimental: la model card documenta con detalle ablativo las iteraciones (v1 a v4), incluyendo fracasos explícitos como divergencias y configuraciones descartadas, algo poco habitual. No obstante, se trata de un modelo de investigación de escala pequeña, solo en inglés y con cero descargas en el momento de la consulta, por lo que su interés es fundamentalmente metodológico más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos × 2 pasadas = 12 capas efectivas), RMSNorm pre-norm, RoPE, SwiGLU, FlashAttention (`is_causal=True`) |
| Parametros totales | 128.607.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

Otros datos técnicos: dimensión oculta 1024, 16 cabezas de atención con `head_dim = 64`, `d_ff = 2816`, vocabulario tiktoken gpt2 de 50.257 tokens con padding a 50.304, LM head con pesos atados, `RMSNorm` con `eps = 1e-6`, RoPE con `theta = 10000`. Tamaño del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

El núcleo es un transformer causal de 6 bloques únicos que se ejecutan en dos bucles consecutivos, dando 12 capas efectivas con pesos compartidos. Cada bucle aplica puertas residuales aprendidas por bucle y por bloque (`loop_gates[n_loops, n_unique, d_model]`), lo que permite especializar la función de cada pasada pese a compartir parámetros. La generación incorpora salida temprana: si la probabilidad máxima del siguiente token supera un umbral tau tras el primer bucle, se emite la predicción sin ejecutar el segundo, reduciendo coste de inferencia.

El entrenamiento usa *Incremental Predictive Coding*: cada bloque recibe un estado de actividad desconectado (`detach`) y produce su salida sin grafo de autograd entre capas; la señal de error de la capa superior (entropía cruzada) se propaga hacia abajo amortiguada por `gamma_x = 0.90`, actualizando cada bloque localmente. La model card reconoce explícitamente que con `gamma_x = 1.0` el método se reduce matemáticamente a retropropagación por bloques, y que la variante de iPC puramente local (`ipc_v4_true_local`) alcanzó perplejidad de validación 162,08 frente a 145,39 de la variante v3. Los datos de entrenamiento son fineweb-edu (sample-10BT) y alpaca-cleaned para el ajuste supervisado, con un total declarado de 1.050 millones de tokens en la fase de escalado. Todo el entrenamiento y los benchmarks se ejecutaron en una AMD Instinct MI300X (196,3 GB HBM3, 304 CUs, gfx942) con PyTorch 2.13.0+rocm7.1 en bfloat16. También soporta aprendizaje continuo en línea mediante `ipc_step`.

## Capacidades

- Generación de texto causal en inglés con ventana de 512 tokens.
- Razonamiento de siguiente token y modelado de lenguaje general sobre dominio web educativo.
- Salida temprana condicionada por confianza (umbral tau) para reducir cómputo en inferencia.
- Aprendizaje continuo en línea mediante `ipc_step`, permitiendo adaptación a nuevos datos sin reentrenamiento global.
- Ajuste supervisado realizado sobre alpaca-cleaned (seguimiento de instrucciones básico).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No dispone de capacidades multimodales (visión, audio) ni modo thinking.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Investigación en reglas de aprendizaje local: el modelo sirve como banco de pruebas reproducible para comparar iPC frente a retropropagación estándar en tareas de modelado de lenguaje, con logs JSON incluidos en el repositorio.
- Experimentos de eficiencia de memoria en entrenamiento: su enfoque por bloques reduce la VRAM necesaria (hasta un 24,6 % según la model card), útil para estudiar entrenamiento en hardware con memoria limitada.
- Aprendizaje continuo en dominios acotados: mediante `ipc_step` se puede adaptar el modelo a un corpus nuevo (por ejemplo, documentación técnica interna) sin reentrenar desde cero, aprovechando su bajo número de parámetros.
- Prototipado de generación de texto en inglés sobre hardware modesto: con 128,6 M de parámetros y pesos safetensors de 0,5 GB, cabe en GPUs de consumo para pruebas de concepto.
- Estudio de salida temprana y computación adaptativa: permite medir el ahorro energético y de latencia de la salida temprana con umbral tau en cargas de generación reales.
- Docencia y divulgación sobre arquitecturas alternativas: su documentación detallada de iteraciones fallidas y exitosas lo hace útil como material didáctico sobre predictive coding y recurrencia con pesos compartidos.

## Benchmarks y rendimiento

La model card reporta perplejidad de validación sobre fineweb-edu (sample-10BT) para las distintas iteraciones del método, no benchmarks estándar como MMLU o HumanEval:

| Variante | Perplejidad de validación | Notas |
|---|---|---|
| ipc_v1 | 2116,01 | MSE local puro; desajuste de escala 1/(B*T) |
| ipc_v2 | 273,44 | Normalización de escala corregida; skip-error introduce ruido |
| ipc_v3 | 145,39 | `gamma_x = 1.0`; equivale a retropropagación por bloques |
| ipc_v4_true_local | 162,08 | MSE local puro; 24,6 % menos VRAM, 18 % más lento (2,19 kJ/1M tokens) |
| alt_sparse_ipc | 1307,58 | Fracaso: omite la mitad de bloques inferiores |
| ipc_v4_nsettle2 | 2147,12 (paso 250) | Divergencia con `gamma_x = 0.7, n_settle = 2` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128,6 M de parámetros en bfloat16 los pesos ocupan aproximadamente 0,26 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo moderna.
- VRAM de entrenamiento reportada: 19,91 GB en la variante iPC local frente a 26,41 GB de la línea base (ahorro del 24,6 %).
- GPU recomendadas: el entrenamiento documentado se realizó en una AMD Instinct MI300X (196,3 GB HBM3, gfx942) con ROCm 7.1; para inferencia basta una GPU de consumo (por ejemplo, RTX 3060 o superior), aunque no se especifican modelos concretos probados.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no hay validación publicada en esas GPUs.
- Opciones de despliegue: la model card menciona quickstart para Colab e inferencia local con PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta consumo energético de 2,19 kJ por millón de tokens en la variante iPC local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Torus-0.1 | 128,6 M (12 capas efectivas) | 512 | Apache 2.0 | Predictive coding incremental, recurrencia circular, salida temprana |
| GPT-2 small | 124 M | 1024 | MIT | Transformer causal estándar |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Transformer causal estándar con suite de investigación |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Transformer causal moderno para dispositivos |

La comparación se limita a parámetros, contexto y licencia: no hay datos de benchmarks comunes que permitan contrastar rendimiento entre Torus-0.1 y estas alternativas. Torus-0.1 destaca por su metodología de entrenamiento y su contexto reducido (512 tokens frente a 1024-2048 de los comparables).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Ventana de contexto muy corta (512 tokens), insuficiente para muchas aplicaciones de producción con documentos largos.
- Modelo de escala pequeña (128,6 M de parámetros) con conocimiento factual limitado y alta propensión a alucinaciones en dominios especializados.
- Entrenado sobre fineweb-edu y alpaca-cleaned: puede heredar sesgos de esos corpus y no se documenta ninguna mitigación.
- La model card reconoce que con `gamma_x = 1.0` el método se reduce a retropropagación por bloques, por lo que la ventaja atribuida al iPC puro es parcial y viene con peor perplejidad (162,08 frente a 145,39).
- El aprendizaje continuo `ipc_step` puede provocar olvido catastrófico si se aplica sin control; no se documentan salvaguardas.
- Sin descargas ni validación externa en el momento de la consulta; madurez de producción no demostrada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación no hay garantías ni soporte.
- No se documentan cuantizaciones oficiales ni integración con frameworks de despliegue habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.1
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste supervisado: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Logs de resultados: carpeta `results/` dentro del repositorio del modelo en Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
