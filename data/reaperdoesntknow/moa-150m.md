# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también denominado MoA-Metric-LM-150M Convergent) es un modelo de lenguaje causal compacto de aproximadamente 150 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow. Su propuesta diferencial es sustituir la atención por producto escalar convencional por una atención nativa de métricas (L2, coseno o Mahalanobis diagonal), combinada con una variante de codificación posicional denominada BlackHoleRoPE. El objetivo declarado es entrenar y ejecutar en hardware modesto, incluso en CPU con AVX2/AVX-512, manteniendo compatibilidad con la librería transformers.

La arquitectura incorpora bloques MoA (Mixture-of-Architectures) con un router por token que mezcla cuatro cabezas: convolución local, atención multi-cabeza de métricas, mezcla de canales tipo MLP y atención multi-query de métricas. El modelo se distribuye bajo licencia Apache-2.0, está orientado a inglés y su ventana de contexto de entrenamiento se sitúa principalmente entre 512 y 1024 tokens, con configuración que permite hasta 2048.

Es relevante como pieza de investigación sobre sesgos inductivos geométricos y atención basada en distancias, más que como modelo de producción. Los presupuestos de entrenamiento son reducidos (cientos de miles de tokens) y no se han publicado evaluaciones comparativas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures) y atención nativa de métricas |
| Parametros totales | ~150 M (recuento exacto depende del vocabulario; ver config.json) |
| Parametros activos | no disponible (no es MoE denso; el router mezcla cabezas, no expertos) |
| Longitud de contexto | Entrenamiento principal 512-1024 tokens; configuración permite hasta 2048 |
| Tipos de cuantizacion | no disponible (entrenamiento en FP32; inferencia FP32/BF16/FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 2,5 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea atención multi-cabeza de métricas donde las puntuaciones se calculan mediante distancia L2 (-||q-k||² / sqrt(d)), similitud coseno normalizada o Mahalanobis diagonal por cabeza, con escalado mediante un alfa aprendible y máscara opcional de poda por radio. Incorpora además MetricMQA, una variante multi-query con K y V compartidos y proyectados una sola vez, orientada a throughput y memoria. La codificación posicional BlackHoleRoPE aplica rotación unitaria solo a Q y K (preservando normas) y una amplificación de energía acotada sobre V, con parámetros sintetizados desde una base de Fourier pequeña para reducir caché y mejorar la generalización en longitud. El bloque MoA enruta cada token mediante softmax sobre cuatro cabezas (LocalConv, MetricMH, ChannelMix, MetricMQA) con compuertas multiplicativas por cabeza en (0, 2). La FFN combina SwiGLU, SepConv1d y una ruta de bajo rango, también mezcladas por router.

El entrenamiento se realizó en CPU con precisión FP32, optimizador AdamW/Adam y batches de 2 a 4 con secuencias de 512 a 1024. Los conjuntos de datos declarados incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens) y una fase SFT con prithivMLmods/Deepthink-Reasoning (loss final reportada de 0,3200 con 128.512 tokens). Se menciona un regularizador de desigualdad triangular (TI) que penaliza violaciones métricas sobre tripletas aleatorias. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con soporte de chat conversacional básico.
- Razonamiento matemático de estilo paso a paso, ejemplificado en la model card con ecuaciones lineales.
- Lectura y QA sobre contexto moderado (hasta 1024-2048 tokens según configuración).
- Escritura y generación de contenido largo, apoyada por el dataset LongWriter-6k.
- Razonamiento tipo "thinking" mediante SFT sobre Deepthink-Reasoning (etiquetas think en los datos de entrenamiento).
- Inferencia en CPU en FP32, BF16 y FP16 sin requisitos de GPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente compacto embebido: el modelo cabe en CPU y puede desplegarse en entornos sin GPU (edge, portátiles, contenedores ligeros) para respuestas conversacionales de baja latencia y contexto corto.
- Resolución de problemas matemáticos elementales: adecuado para tutoría o generación de ejercicios paso a paso, dado el entrenamiento sobre MATH-500 y Deepthink-Reasoning, aunque con verificación humana obligatoria.
- Lectura y QA de documentos breves: con 512-1024 tokens de contexto puede resumir o responder preguntas sobre artículos, correos o fragmentos técnicos.
- Generación de texto largo controlada: útil para borradores de artículos o informes en inglés, apoyándose en el dataset LongWriter-6k, siempre con revisión editorial.
- Investigación sobre atención geométrica: sirve como banco de pruebas reproducible en CPU para experimentar con atención basada en distancias, BlackHoleRoPE y enrutado MoA.
- Prototipado educativo y docencia: permite ilustrar arquitecturas transformer alternativas en cursos o talleres sin infraestructura GPU.
- Filtrado y clasificación generativa ligera: puede emplearse para reformular o etiquetar texto en pipelines de bajo coste, con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una pérdida final de SFT de 0,3200 sobre 128.512 tokens, sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en FP32 para 150 M de parámetros; ~0,3 GB en BF16/FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria (GTX 1650, RTX 3050 en adelante); A100/H100 no son necesarias.
- Cabe holgadamente en GPU de consumo y también en CPU con AVX2/AVX-512, que es el objetivo de diseño declarado.
- Opciones de despliegue: transformers con accelerate (soporte nativo), pipeline de text-generation; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-150M | ~150 M | 512-2048 | Apache-2.0 | Hugging Face | Atención de métricas y BlackHoleRoPE; entrenamiento mínimo |
| SmolLM2-135M | 135 M | 8192 | Apache-2.0 | Hugging Face | Transformer estándar, entrenado con billones de tokens |
| Qwen2.5-0.5B | 494 M | 32768 | Apache-2.0 | Hugging Face | Mayor tamaño y contexto; rendimiento superior esperado |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia histórica; sin atención de métricas |

Las cifras de rendimiento de los modelos comparados no se incluyen porque no se han proporcionado en la información disponible; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens), muy por debajo de modelos comparables; la calidad factual y la coherencia serán limitadas.
- Riesgo elevado de alucinación en QA factual y en dominios especializados.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto efectivo corto (512-1024 tokens de entrenamiento); la extrapolación a 2048 depende de BlackHoleRoPE y no está validada empíricamente.
- No apto para usos críticos de seguridad, QA factual a escala web ni dominios que exijan precisión garantizada, según el propio autor.
- El nombre del repositorio (MoA-150M) y la model card (MoA-Metric-LM-150M) presentan inconsistencias; el ejemplo de pipeline apunta a "MoA-400M", lo que puede confundir en el despliegue.
- No se documentan evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks hace recomendable una evaluación propia antes de producción.
- Posibles inestabilidades numéricas (NaN/Inf) durante el muestreo si las máscaras no son aditivas 0/-inf, según advierte el autor.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Dataset QingyiSi/Alpaca-CoT: https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
- Dataset HuggingFaceH4/MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Dataset m-a-p/DeepWriting-20K: https://huggingface.co/datasets/m-a-p/DeepWriting-20K
- Dataset prithivMLmods/Deepthink-Reasoning: https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
