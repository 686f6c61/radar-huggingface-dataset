# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también referido en la model card como MoA-Metric-LM-150M, de Convergent) es un modelo de lenguaje causal compacto de aproximadamente 150 millones de parámetros desarrollado por el usuario de Hugging Face `reaperdoesntknow`. Su propuesta principal es sustituir la atención por producto escalar estándar por una atención "métrica" basada en distancias (L2, coseno o Mahalanobis diagonal) y añadir una codificación posicional propia denominada BlackHoleRoPE, con el objetivo de mejorar la estabilidad numérica y la eficiencia de muestras en entrenamiento.

La arquitectura es un transformer de bloques MoA (Mixture-of-Architectures) en el que un router por token mezcla de forma suave cuatro cabezas: convolución local, atención multi-cabeza métrica, mezcla de canales (MLP) y atención multi-query métrica con K/V compartidas. Está diseñado para entrenar y ejecutar en CPU (FP32, AVX2/AVX-512), lo que lo convierte en una pieza interesante para investigación sobre sesgos geométricos en atención y para despliegues de muy bajo coste.

El modelo se publica bajo licencia Apache-2.0, soporta únicamente inglés y está entrenado con presupuestos de tokens modestos (cientos de miles), por lo que debe entenderse como un modelo de investigación y prototipado más que como un asistente de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures): LocalConv, MetricMHAttention, ChannelMix y MetricMQA, más HyperFFN (SwiGLU + SepConv1d + ruta low-rank) |
| Parámetros totales | ~150 M (el recuento exacto depende del vocabulario; ver `config.json`) |
| Parámetros activos | No aplica (no es MoE denso-sparse; el router mezcla cabezas, no expertos) |
| Longitud de contexto | Entrenado principalmente a 512-1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No disponible (la model card menciona soporte de inferencia en FP32, BF16 y FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos de `transformers` (safetensors/PyTorch); tamaño del repo 2,5 GB |

## Arquitectura y entrenamiento

La atención multi-cabeza métrica puntúa con distancias en lugar de productos escalares: L2 (`-||q-k||² / sqrt(d)`), coseno normalizado y escalado, o Mahalanobis diagonal con escala por cabeza y dimensión. Los logits se escalan con un α aprendible y se menciona una máscara opcional de poda por radio para eficiencia. La variante MetricMQA comparte proyecciones de K y V entre cabezas y las difunde, manteniendo las queries multi-cabeza, lo que reduce memoria y coste. BlackHoleRoPE aplica rotación de módulo unitario solo a Q y K (preservando normas) y una amplificación de energía acotada a V, con parámetros sintetizados a partir de una base de Fourier pequeña, lo que según el autor reduce el tamaño de caché y mejora la generalización en longitud. Un regularizador de desigualdad triangular penaliza violaciones de la métrica sobre tripletas aleatorias.

El router por token reparte pesos de forma suave entre las cuatro cabezas, con compuertas multiplicativas por cabeza en (0, 2) alrededor de 1,0 y un sesgo opcional antes del softmax. La FFN es un HyperFFN que combina un MLP SwiGLU, una SepConv1d y una ruta de bajo rango, también mezcladas por el router.

El entrenamiento se realizó en CPU en FP32 con AdamW/Adam (β₁=0,9, β₂ entre 0,95 y 0,999), LR coseno o warmup lineal y lotes de 2-4 secuencias de 512-1024 tokens. Los conjuntos de datos declarados incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens) y zai-org/LongWriter-6k (~128k tokens), además de una fase SFT con prithivMLmods/Deepthink-Reasoning (loss final 0,3200 sobre 128.512 tokens). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, con modo conversacional.
- Razonamiento matemático de estilo paso a paso (entrenado con MATH-500 y un dataset de razonamiento).
- Comprensión y respuesta sobre contenido largo (entrenado con LongWriter-6k).
- Escritura y generación de contenido (DeepWriting-20K).
- Ajuste por instrucciones mediante SFT (dataset Alpaca-CoT y Deepthink-Reasoning).
- Compatible con el pipeline `text-generation` de `transformers` y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre atención métrica: el modelo sirve como banco de pruebas para comparar atención basada en distancias frente a producto escalar en tareas pequeñas, gracias a su implementación autocontenida en `transformers`.
- Prototipado de asistentes compactos en CPU: con ~150 M de parámetros y FP32, se puede ejecutar en portátiles AVX2/AVX-512 para validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Experimentos de generalización en longitud: BlackHoleRoPE está pensado para extrapolar; el modelo permite estudiar calidad y throughput más allá de los 1024 tokens de entrenamiento hasta la ventana configurada de 2048.
- Evaluación de estabilidad numérica: la rotación unitaria en Q/K y la amplificación acotada en V permiten analizar NaN/Inf y degradación de atención frente a RoPE estándar.
- Educación y demostraciones: por su tamaño y licencia Apache-2.0, es adecuado para talleres donde se explique el funcionamiento interno de un transformer con atención modificada.
- Generación de texto corto en inglés: resúmenes, respuestas a preguntas simples y continuación de texto en aplicaciones de baja criticidad donde el coste de inferencia en CPU es el factor dominante.
- Fase de preentrenamiento/SFT reproducible: los conjuntos de datos y la receta están documentados, lo que facilita reproducir o extender el entrenamiento con presupuestos de cómputo reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~600 MB en FP32 para los pesos de 150 M (más overhead de activaciones y caché KV, del orden de cientos de MB según longitud de contexto); ~300 MB en FP16/BF16.
- GPU recomendadas: cualquier GPU consumer con ≥ 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090); también A100/H100 sin aprovechamiento real por el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Cabe en CPU: sí, es el escenario objetivo declarado (FP32 con AVX2/AVX-512).
- Opciones de despliegue: `transformers` (pipeline `text-generation`), `accelerate`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-150M | ~150 M | 512-1024 entrenado, 2048 configurado | Apache-2.0 | Hugging Face (`transformers`) | Atención métrica + BlackHoleRoPE, entrenamiento en CPU |
| GPT-2 (small) | 124 M | 1024 | MIT | Hugging Face | Referencia clásica de tamaño similar; atención estándar |
| SmolLM-135M | 135 M | 2048 | Apache-2.0 | Hugging Face | Entrenado con muchos más tokens; orientado a uso práctico |
| Qwen2.5-0.5B | ~494 M | 32.768 | Apache-2.0 | Hugging Face | Mayor tamaño y contexto; multilingüe |

No se dispone de comparativas de rendimiento publicadas para MoA-150M, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado con presupuestos de tokens muy reducidos (cientos de miles), muy por debajo de modelos de tamaño comparable; el conocimiento factual y la fluidez serán limitados.
- Solo inglés; no hay soporte multilingüe documentado.
- La ventana de contexto entrenada es de 512-1024 tokens; aunque la configuración permite 2048, la calidad más allá de la longitud de entrenamiento no está garantizada.
- Riesgo alto de alucinación en preguntas factuales; la model card lo desaconseja explícitamente para QA factual a escala web.
- No apto para usos críticos de seguridad ni dominios que requieran precisión garantizada.
- No se documenta soporte de tool calling ni de agentes; no asumir compatibilidad con frameworks de function calling.
- La model card advierte de posibles NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf) o si no se recortan logits en filas completamente enmascaradas.
- El repositorio ocupa 2,5 GB pese a los ~150 M de parámetros, lo que sugiere artefactos de entrenamiento o checkpoints adicionales; conviene revisar el contenido antes de descargar.
- La model card menciona variantes (por ejemplo MoA-400M en el ejemplo de pipeline) y un rango de 12-24 capas según variante; verificar `config.json` del repositorio concreto antes de asumir hiperparámetros.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones publicadas hace recomendable una validación propia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Datasets referenciados:
  - https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
  - https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
  - https://huggingface.co/datasets/HuggingFaceH4/MATH-500
  - https://huggingface.co/datasets/zai-org/LongWriter-6k
  - https://huggingface.co/datasets/m-a-p/DeepWriting-20K
  - https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
