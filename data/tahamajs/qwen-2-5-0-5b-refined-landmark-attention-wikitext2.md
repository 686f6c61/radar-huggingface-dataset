# tahamajs/qwen-2.5-0.5b-refined-landmark-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-refined-landmark-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parámetros, 24 capas, dimensión oculta 896) en el que el autor, tahamajs, ha sustituido 18 de las 24 capas de atención del transformer original por el operador `refined_landmark_attention` de la librería NeuralOps. Se trata de una cirugía de atención ("attention surgery") que reemplaza la atención softmax estándar por una atención de landmarks con complejidad lineal o subcuadrática, manteniendo 6 capas ancla con la GQA original para preservar el enrutamiento contextual global.

Tras la sustitución, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validación) para recuperar la calidad de representaciones perdida por el transplante. El resultado es un modelo de 0,5B parámetros con topología híbrida 3:1, pensado como banco de pruebas para investigar mecanismos de atención eficiente en modelos de lenguaje pequeños.

Su relevancia es fundamentalmente metodológica: no pretende competir con modelos de producción, sino demostrar que es viable sustituir la atención de un transformer preentrenado por operadores lineales y recuperar parcialmente el rendimiento mediante destilación, con licencia MIT y pesos en FP16 de 929,69 MB más un adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido (Qwen2 con 18/24 capas `refined_landmark_attention` y 6/24 capas GQA softmax nativas) |
| Parámetros totales | 494 millones (modelo base `Qwen/Qwen2.5-0.5B`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32K tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (929,69 MB) más adaptador; librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión de cabeza 64, RoPE con theta=1.000.000). Sobre esa base se aplica una cirugía determinista con ratio `hybrid_3_1`: las capas con índices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `RefinedLandmarkAttention` (LEKAv3, atención de kernel lineal con landmarks puntuados por valor) envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la GQA softmax original. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 para evitar colapso de proyecciones no inicializadas. El operador soporta enmascaramiento causal, GQA y RoPE mediante adaptador, con despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilación de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 110 pasos) congela embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y una pérdida combinada de MSE por capas más 0.25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor, con pesos maestros FP32 y AMP FP16 con GradScaler. La etapa 2 no se detalla en la información disponible.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de atención causal con RoPE y GQA mediante adaptador.
- Despacho de kernel en CUDA, Triton y PyTorch.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: solo inglés declarado.
- Al ser un experimento de investigación, las capacidades heredadas de Qwen2.5-0.5B están degradadas por la destilación (PPL 296,01 frente a 15,38 del profesor).

## Casos de uso

- Investigación en atención eficiente: banco de pruebas para medir el impacto de sustituir atención softmax por operadores lineales en modelos de 0,5B, comparando curvas de perplejidad antes y después de la destilación.
- Reproducción de experimentos de attention surgery: validar la metodología `hybrid_3_1` y el protocolo de destilación en dos etapas sobre WikiText-2 con hardware consumer (una RTX 3090).
- Estudio de destilación de representaciones: analizar la recuperación de perplejidad (de 398.558,30 a 296,01, un 99,93% de reducción) como caso de estudio de alineación de subespacios ocultos.
- Benchmarking de kernels: comparar el rendimiento de los backends CUDA, Triton y PyTorch del operador `RefinedLandmarkAttention` en cargas de generación causal.
- Educación y divulgación: ejemplo didáctico de cómo se modifica un transformer preentrenado a nivel de capa y cómo se reentrena parcialmente.
- Prototipado de arquitecturas híbridas: punto de partida para experimentar con otras ratios de capas transplantadas o con modelos base mayores antes de escalar.
- No es adecuado para atención al cliente, generación de código en producción ni despliegues comerciales con requisitos de calidad, dado su nivel de perplejidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, RTX 3090 24 GB):

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante zero-shot tras la cirugía | 398.558,30 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 296,01 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | -398.262,29 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,93% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan 929,69 MB; con overhead de activaciones y KV cache para secuencias de 512 tokens, cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para experimentación; el autor entrenó la destilación en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM en FP16.
- Opciones de despliegue: la librería `neuralops` es el runtime nativo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (FP16 más adaptador) no es GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-refined-landmark-attention-wikitext2` | 494M | No disponible | 296,01 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | Hasta 32K (según Qwen) | 15,38 | Apache 2.0 (según Qwen) | Hugging Face, transformers |
| Otros modelos de 0,5B (p. ej. variantes de la familia Qwen2.5) | ~500M | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al profesor porque la información proporcionada no incluye datos de otros modelos de atención lineal o subcuadrática comparables.

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad de 296,01 es casi 20 veces superior a la del profesor (15,38); no es apto para uso en producción.
- Riesgo alto de alucinación y texto incoherente derivado de la sustitución de atención y de la destilación incompleta.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- La longitud de contexto efectiva no está documentada; el operador de landmarks puede degradar el rendimiento en secuencias largas respecto a la GQA original.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según Qwen) que conviene verificar en el uso combinado.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Requiere la librería `neuralops` para cargar el operador personalizado; no es compatible de forma directa con `transformers` estándar.
- El repositorio tiene 147 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- No se documenta la etapa 2 de destilación ni los hiperparámetros completos, lo que dificulta la reproducción exacta.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-refined-landmark-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/refined_landmark_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
