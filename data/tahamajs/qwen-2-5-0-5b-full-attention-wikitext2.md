# tahamajs/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `FullAttention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps ("Attention Surgery Zoo"), una iniciativa de investigación sobre cirugía de mecanismos de atención y atención subcuadrática.

El modelo no busca ser un asistente de propósito general, sino servir como punto de referencia reproducible en un banco de pruebas de sustitución de operadores de atención: parte de los pesos preentrenados de Qwen2.5-0.5B (535.364.224 parámetros según los metadatos del Hub), mantiene 6 capas ancla con la GQA nativa de Qwen2 y reemplaza el resto por atención softmax multi-cabeza estándar con adaptador `QwenAttentionAdapter`. El resultado es un modelo denso de 0,5B con arquitectura Qwen2, contexto heredado del modelo base y licencia MIT.

Su relevancia es metodológica: documenta de forma explícita la caída de perplejidad tras la cirugía (de 15,38 del profesor a 460.802,45 en zero-shot) y la recuperación parcial hasta 215,59 tras la destilación, lo que lo convierte en un caso de estudio sobre el coste de reemplazar operadores de atención en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con cirugía de atención híbrida 3:1: 18/24 capas con `FullAttention` (softmax multi-cabeza estándar) y 6/24 capas con GQA nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible; el repo publica pesos completos en FP16 (1021,18 MB) más un adaptador |
| Idiomas soportados | Inglés (`en` según la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `neuralops`), FP16 completo + adaptador |
| Capas / dimensiones | 24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000 |
| Capas transplantadas | Índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] |
| Capas ancla GQA | Índices [3, 7, 11, 15, 19, 23] |
| Tamaño del repo | 1,3 GB |
| Descargas / likes | 174 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía" determinista de atención con ratio `hybrid_3_1`: 18 de las 24 capas del decoder (75 %) usan el operador `FullAttention` de NeuralOps, que implementa atención softmax multi-cabeza escalada estándar (Vaswani et al., 2017) con soporte causal autorregresivo, manejo de GQA y RoPE. Las 6 capas restantes (25 %) conservan la atención GQA preentrenada de Qwen2 como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador dispone de despacho de kernels en tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consiste en una destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM del profesor en GPU. La etapa 1 (30 % del presupuesto, 117 pasos) congela el backbone y entrena solo módulos de atención y layer norms, con pesos maestros FP32, AMP FP16 con `GradScaler`, AdamW (lr=2.0e-4, weight_decay=0.01, clipping de gradiente 1.0) y una pérdida de alineación por capa de MSE más 0,25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 269 pasos) realiza destilación de representaciones extremo a extremo con una pérdida de alineación por capa más estricta. La evaluación se hizo en el split de validación de WikiText-2 con longitud de secuencia 512, batch_size=8 y grad_accum=4.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Modo conversacional declarado en el pipeline (`text-generation`, `conversational`).
- Soporte de atención causal con RoPE (theta=1.000.000) y GQA en las capas ancla.
- Capacidad de inferencia con operadores NeuralOps (despacho CUDA/Triton/PyTorch).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de pensamiento en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de soporte multilingüe en la model card.

## Casos de uso

- Investigación en cirugía de atención: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir capas GQA por atención softmax estándar en un modelo de 0,5B, comparando la perplejidad post-cirugía (460.802,45) con la post-destilación (215,59).
- Banco de pruebas de operadores NeuralOps: permite validar el funcionamiento del adaptador `QwenAttentionAdapter`, la expansión de cabezas KV de 2 a 14 y el despacho de kernels CUDA/Triton/PyTorch en un modelo real.
- Estudio de destilación de representaciones: la telemetría de las dos etapas (117 y 269 pasos, pérdidas MSE + coseno) sirve para reproducir y comparar protocolos de destilación con caché offline de representaciones en GPUs de consumo.
- Evaluación de perplejidad en WikiText-2: útil como baseline experimental para comparar configuraciones de atención híbrida (ratios 3:1, 1:1, etc.) bajo el mismo protocolo de evaluación (secuencia 512, batch 8, grad_accum 4).
- Docencia y formación en eficiencia de transformers: el caso ilustra de forma cuantificada el coste de reemplazar operadores de atención sin reentrenamiento completo y el efecto de la destilación posterior.
- Prototipado de pipelines de generación de texto en inglés con modelos compactos: al ser un modelo denso de 0,5B en FP16 (1021,18 MB), puede ejecutarse en GPUs de consumo para pruebas de integración de la librería `neuralops`, siempre que se acepte su calidad degradada frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados, `verified: false`). Evaluación en WikiText-2 (`wikitext-2-raw-v1`), split de validación, secuencia 512, batch_size=8, grad_accum=4, en NVIDIA GeForce RTX 3090 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA Softmax causal exacta |
| Perplejidad zero-shot del estudiante pre-KD | 460.802,45 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 215,59 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −460.586,86 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación desde el pico post-cirugía |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en FP16 ocupan 1021,18 MB; el repo completo pesa 1,3 GB. Con overhead de activaciones y caché KV para secuencias de 512 tokens, la inferencia cabe holgadamente en GPUs de 8 GB o menos en FP16.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para FP16; el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para la destilación, con 0 MB de VRAM del profesor en GPU gracias a la caché offline de representaciones.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8-12 GB), RTX 4070/4080 y superiores; también en GPUs de 4-6 GB si se cuantiza (aunque no se documentan cuantizaciones publicadas).
- Opciones de despliegue: la librería declarada es `neuralops` (con despacho CUDA/Triton/PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 (PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` | 535.364.224 | No disponible (heredado de Qwen2.5-0.5B) | 215,59 (post-KD, validación, seq 512) | MIT | Hugging Face, 174 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | No disponible en la información proporcionada | 15,38 (referencia del autor) | No disponible en la información proporcionada | Hugging Face |
| Otros checkpoints del Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (según el repo NeuralOps) | No disponible |

La comparativa se limita al modelo base y a la referencia del propio autor; no hay datos de modelos alternativos de 0,5B en la información proporcionada.

## Limitaciones y advertencias

- Calidad muy degradada frente al modelo base: la perplejidad post-destilación (215,59) es más de 14 veces la del profesor (15,38), por lo que no es adecuado para producción sin un reentrenamiento adicional.
- El pico de perplejidad zero-shot tras la cirugía (460.802,45) evidencia que el transplante de capas rompe la inicialización del modelo hasta que se aplica destilación.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-0.5B, hereda los sesgos del corpus de entrenamiento del modelo base, no documentados aquí.
- Riesgo de alucinación: elevado en la práctica por la degradación de la perplejidad, aunque no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de idioma: solo inglés declarado; el campo de idiomas del Hub figura como no disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial según el texto de la licencia enlazado en el repositorio NeuralOps; conviene verificar la licencia del modelo base Qwen2.5-0.5B, no incluida en la información proporcionada.
- Dependencia de la librería `neuralops`: el checkpoint está empaquetado para esa librería y puede no cargarse directamente con transformers sin conversión.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- No se documentan cuantizaciones, plantillas de chat ni soporte de tool calling, lo que limita su uso como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-full-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `FullAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
