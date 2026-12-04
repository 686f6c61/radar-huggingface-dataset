# tan0210/tanLM-176M

## Resumen

tanLM-176M es un modelo de lenguaje decoder-only de tipo transformer entrenado desde cero por el desarrollador independiente tan0210. Con 176,20 millones de parámetros declarados en la model card (201,37 millones según el recuento real de safetensors, probablemente por el recuento de embeddings atados), se posiciona en la categoría de modelos pequeños orientados a investigación y experimentación con recetas de entrenamiento. El modelo se entrenó sobre aproximadamente 17.000 millones de tokens con una ventana de contexto de 2048 tokens y un vocabulario de 32.768 entradas.

El interés principal del modelo no reside en su rendimiento absoluto, sino en la receta técnica que documenta: uso del optimizador Muon híbrido con AdamW, curriculo de datos Warmup-Stable-Decay (WSD), atención GQA con QK-RMSNorm y FlashAttention, y entrenamiento en 8 GPU NVIDIA L40S durante 6,8 horas con torch.compile y DDP. Esto lo convierte en una referencia útil para quienes quieren reproducir o estudiar pipelines de entrenamiento eficientes en hardware de gama profesional.

Está publicado bajo licencia Apache 2.0, solo soporta inglés y no dispone de pipeline declarado en Hugging Face. Su relevancia es fundamentalmente académica y de prototipado, no de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK-RMSNorm, RoPE y FlashAttention |
| Parametros totales | 176.201.472 (176,20 M) según model card; 201.367.296 según safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo safetensors en BF16/FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos: hidden size 768, intermediate size 2048 (SwiGLU), 24 capas, 12 cabezas de query y 4 de KV con head_dim 64, RoPE theta 500.000, RMSNorm epsilon 1e-06, vocabulario 32.768 con embeddings atados, tokenizer HappyLite1/HL-Code-Tokenizer-32K.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con atención de grupos de consultas (GQA) de 12 cabezas de query y 4 de KV, normalización RMSNorm aplicada tras la query y la key (QK-RMSNorm), RoPE con theta 500.000 y FlashAttention. Usa SwiGLU como capa feed-forward con tamaño intermedio 2048 y embeddings de entrada y salida atados. La ventana de contexto es de 2048 tokens.

El entrenamiento se realizó sobre un corpus de 20.000 millones de tokens sharded en uint16, del cual se consumieron aproximadamente 17.000 millones, con un currículo WSD: 85% de fase estable y 15% de fase de cooldown que sobrepondera matemáticas, código y razonamiento sintético. Las fuentes son fineweb-edu (28% estable, 15% cooldown), cosmopedia-v2 (28%, 30%), finemath-4plus (19%, 25%), tiny-codes (15%, 20%) y finephrase en sus subconjuntos tutorial y math. El optimizador es HybridMuonAdamW: Muon con Newton-Schulz tritonizado en 3D para las matrices 2D (151,0 M parámetros, lr 0.02, momentum 0.95 Nesterov, weight decay 0.01) y AdamW fusionado en FP32 para embeddings y normas (25,2 M parámetros, lr 3e-3). Se usó precisión híbrida BF16/FP32 con pesos maestros FP32, batch efectivo de 1.835.008 tokens por paso en 9.264 pasos, gradient clipping L2 global de 1.0 y 8 GPU L40S con DDP, torch.compile y ranks NUMA-pinned. El throughput medio fue de 743.735 tokens/s con un MFU estimado del 27,2% y un tiempo total de 6,80 horas.

## Capacidades

- Generación de texto en inglés con contexto de 2048 tokens.
- Razonamiento básico y resolución de problemas matemáticos simples, reforzado por el cooldown sobre finemath-4plus.
- Generación de código, apoyada por el subconjunto tiny-codes y el tokenizer orientado a código.
- Continuación de texto y respuesta a prompts instructivos simples, aunque no se documenta un ajuste específico de instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Experimentación académica con recetas de entrenamiento: sirve como referencia reproducible para estudiar el efecto de Muon frente a AdamW, el currículo WSD y la precisión híbrida BF16/FP32 en modelos pequeños.
- Prototipado rápido de pipelines de generación de texto: al ser un modelo de 176 M parámetros, se puede desplegar en una sola GPU consumer para validar integraciones antes de escalar a modelos mayores.
- Generación de código asistida en entornos de bajo recurso: el tokenizer orientado a código y el entrenamiento con tiny-codes permiten autocompletar fragmentos en editores o scripts internos.
- Filtrado y clasificación de texto en inglés: puede usarse para puntuar o etiquetar documentos en pipelines de curación de datos, aprovechando su bajo coste de inferencia.
- Educación e investigación en NLP: útil para demostrar conceptos de atención GQA, RoPE y normalización en cursos o laboratorios con hardware limitado.
- Generación de datos sintéticos a pequeña escala: puede producir pares pregunta-respuesta o continuaciones para aumentar datasets de entrenamiento de modelos mayores.
- Evaluación comparativa de tokenizers: permite medir el impacto del tokenizer HL-Code-Tokenizer-32K frente a alternativas en tareas de código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Loss final de entrenamiento | 1,6205 |
| Loss final de validación | 1,9006 |
| Mejor loss de validación | 1,8965 |
| Throughput medio | 743.735 tok/s |
| MFU estimado (8× L40S) | 27,2% |
| Tiempo de entrenamiento | 6,80 h |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,4 GB para los pesos (201 M parámetros × 2 bytes); en FP32, unos 0,8 GB. Con overhead de activaciones y KV cache para 2048 tokens, el consumo real ronda 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y L40S.
- Cabe holgadamente en GPU consumer, incluidas las de gama de entrada.
- Opciones de despliegue: PyTorch nativo, transformers, llama.cpp (previa conversión a GGUF), Ollama y vLLM. No se documenta compatibilidad explícita con TGI.
- Latencia y throughput: no se han publicado mediciones de inferencia. El throughput de entrenamiento de 743.735 tok/s en 8 L40S no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| tanLM-176M | 176,20 M (201,37 M safetensors) | 2048 | Apache 2.0 | Inglés | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Inglés | Hugging Face |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Inglés | Hugging Face |
| MobileLLM-125M | 125 M | 2048 | Apache 2.0 | Inglés | Hugging Face |

No se dispone de datos de benchmarks de tanLM-176M que permitan una comparación cuantitativa con estas alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Ventana de contexto de 2048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, habitual en modelos de este tamaño y volumen de entrenamiento.
- No se documenta ajuste por instrucciones (SFT/RLHF/DPO), por lo que su comportamiento en formato chat puede ser inconsistente.
- Sesgos no evaluados: al entrenarse sobre fineweb-edu y cosmopedia-v2, puede heredar sesgos de esos corpus.
- No se han publicado evaluaciones de seguridad ni de robustez.
- La discrepancia entre los parámetros declarados (176,20 M) y los reales en safetensors (201,37 M) conviene tenerla en cuenta al planificar memoria.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluación de calidad desaconseja su uso en producción sin validación previa.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tan0210/tanLM-176M
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finephrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset tiny-codes: https://huggingface.co/datasets/nampdn-ai/tiny-codes
- Tokenizer HL-Code-Tokenizer-32K: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
