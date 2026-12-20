# tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen

`qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` dentro del proyecto NeuralOps Attention Surgery Zoo. Se trata de una cirugía de atención sobre el modelo base `Qwen/Qwen2.5-0.5B`, en la que 18 de las 24 capas de atención del decoder (75 %, topología híbrida 3:1) se sustituyen por el operador `factorised_matrix_state` (`FactorisedMatrixState`), una atención lineal recurrente con estado matricial factorizado mediante SVD, y las 6 capas restantes conservan la atención GQA nativa de Qwen2.5 como anclas de recuperación global.

Tras la sustitución, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con el objetivo de recuperar la perplejidad perdida tras la cirugía. El interés de la ficha es fundamentalmente metodológico: documenta un experimento reproducible de sustitución de atención cuadrática por atención subcuadrática en un modelo causal de 0,5B, con telemetría completa de perplejidad antes y después de la destilación.

El modelo no es un lanzamiento de propósito general: es un artefacto de investigación con perplejidad final muy superior a la del profesor (343,56 frente a 15,38), por lo que su uso en producción no está justificado. Su valor está en servir de referencia para estudiar el coste de la cirugía de atención y la eficacia de la destilación de representaciones ocultas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con cirugía híbrida `hybrid_3_1`: 18/24 capas con `factorised_matrix_state` (atención lineal recurrente con estado matricial factorizado, familia SVD) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 536.396.668 (metadatos del Hub); el modelo base se declara con 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; la evaluación se realizó a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1023,15 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas de decoder, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza d_h=64, RoPE con theta=1.000.000). Sobre esa base se aplica una cirugía determinista: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] sustituyen su atención por `factorised_matrix_state` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la GQA softmax original. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador admite modo causal autorregresivo, gestión de GQA y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM del profesor en GPU. La etapa 1 (30 % del presupuesto, 66 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), minimizando MSE por capa más 0,25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 156 pasos) realiza destilación end-to-end de representaciones sobre los 24 flujos residuales con lr=6.0e-5 y una pérdida de alineación más estricta (MSE + 0,50·(1 − coseno)).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención lineal recurrente con estado matricial factorizado en 18 de las 24 capas, pensada para reducir la complejidad cuadrática del mecanismo de atención.
- Soporte de GQA en las capas transplantadas y en las capas ancla.
- Compatibilidad con RoPE mediante adaptador (theta=1.000.000).
- Despacho de kernels en tres niveles: CUDA, Triton y PyTorch.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite medir de forma reproducible el coste en perplejidad de sustituir atención softmax por atención lineal recurrente en un modelo causal pequeño, usando la comparación profesor (15,38) frente a estudiante (343,56) como referencia.
- Estudio de destilación de representaciones ocultas: sirve para evaluar protocolos de destilación en dos etapas (alineación de subespacio con backbone congelado y destilación end-to-end) sobre modelos de menos de 1B de parámetros.
- Reproducción de experimentos de cirugía de atención: el repositorio documenta índices exactos de capas transplantadas y anclas, lo que permite replicar la topología `hybrid_3_1` en otros modelos Qwen2.
- Benchmarking de operadores de la librería NeuralOps: el modelo actúa como banco de pruebas para validar el operador `factorised_matrix_state` y su adaptador `QwenAttentionAdapter` en condiciones reales de entrenamiento.
- Docencia y formación técnica: ejemplo completo de flujo de trabajo con sustitución de módulos, herencia de pesos del profesor y telemetría de perplejidad antes y después de la destilación.
- Línea base para experimentos de eficiencia: permite comparar el coste computacional de la atención lineal frente a la GQA nativa en el mismo backbone y con el mismo tokenizador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (WikiText-2, `wikitext-2-raw-v1`, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, NVIDIA GeForce RTX 3090 24GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras la cirugía (pre-KD) | 420.412,82 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 343,56 | Tras destilación en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | −420.069,27 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,92 % | Recuperación desde el pico zero-shot post-cirugía |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1,02 GB (1023,15 MB según la model card), más el adaptador y el overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: la destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB; para inferencia bastan GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, con margen amplio, incluso en tarjetas de gama de entrada con 4-6 GB.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible, y la dependencia del operador `factorised_matrix_state` y del adaptador `QwenAttentionAdapter` probablemente impide cargar el checkpoint en runtimes estándar de Qwen2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-factorised-matrix-state-wikitext2` | 536M (metadatos Hub) | No disponible (base: 32.768) | 343,56 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 | Apache 2.0 | Hugging Face, transformers |
| Otros modelos de ~0,5B (p. ej. variantes Qwen2.5 o SmolLM) | ~0,5B | Variable | No disponible | Variable | Hugging Face |

La comparación relevante es con el propio profesor: el estudiante destilado presenta una perplejidad 22 veces mayor (343,56 frente a 15,38), lo que cuantifica el coste de la cirugía de atención en este tamaño de modelo. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Perplejidad muy elevada: 343,56 en WikiText-2 frente a 15,38 del modelo base, lo que indica una degradación severa de la calidad del lenguaje; no es apto para producción.
- El modelo es un artefacto de investigación sobre un único conjunto de datos (WikiText-2) y una única longitud de secuencia (512); no hay evidencia de generalización a otras tareas o dominios.
- La perplejidad post-KD se declara con `verified: false` en el model-index: son cifras reportadas por el autor, no verificadas de forma independiente.
- Dependencia de la librería `neuralops` y del operador `factorised_matrix_state`: la carga en ecosistemas estándar (transformers, vLLM, llama.cpp) no está documentada y puede requerir código personalizado.
- Idiomas: solo inglés declarado; no hay evaluación multilingüe.
- La model card está truncada en la información disponible (la descripción de la etapa 2 de destilación se corta), por lo que pueden faltar detalles del protocolo de entrenamiento.
- Riesgo de alucinación elevado por la degradación de perplejidad; no usar en aplicaciones de atención al cliente, generación de código ni tareas que requieran fiabilidad.
- Licencia MIT: permite uso comercial, pero las limitaciones técnicas hacen que el uso comercial no sea recomendable en la práctica.
- El modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0); conviene revisar las condiciones de ambos artefactos antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
