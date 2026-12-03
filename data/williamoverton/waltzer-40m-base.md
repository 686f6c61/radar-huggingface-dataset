# williamoverton/waltzer-40m-base

## Resumen

Waltzer-40M-base es un modelo de lenguaje causal de tipo base (no instruido) desarrollado por williamoverton, publicado bajo licencia CC0-1.0. Con 40.385.536 parámetros, es un modelo de escala muy reducida entrenado desde cero en una única GPU GeForce RTX 2080, lo que lo convierte en un caso de estudio de entrenamiento de bajo presupuesto y de arquitecturas compactas con reutilización de capas. Su interés principal reside en la innovación arquitectónica: un núcleo compartido de bloques que se ejecuta dos veces por pasada directa, combinando convoluciones causales con atención local y global.

El modelo está pensado exclusivamente para predicción del siguiente token en inglés. No ha recibido ajuste por instrucciones ni entrenamiento para tool calling, por lo que debe emplearse como base para experimentación, fine-tuning o investigación sobre arquitecturas eficientes, no como asistente listo para producción. Su ventana de contexto es de solo 800 tokens y el tokenizador es un BPE a nivel de byte con 8.192 identificadores.

La relevancia actual del modelo es metodológica: demuestra qué rendimiento se puede alcanzar con 40 millones de parámetros, un solo dispositivo consumer y un diseño de capas recurrentes (looped), documentando de forma transparente la mezcla de datos, el esquema de entrenamiento y las limitaciones de la evaluación interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con núcleo compartido ejecutado dos veces (looped), convolución causal depthwise con compuertas y atención local/global |
| Parametros totales | 40.385.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 800 tokens |
| Tipos de cuantizacion | No disponible (la release pública contiene pesos FP32; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (FP32), ONNX, PyTorch |

Otros datos técnicos: anchura oculta de 512, 8 cabezas de atención de anchura 64 con compuertas aprendidas por token y por cabeza, convolución causal depthwise con compuertas de anchura 7, feed-forward SwiGLU con anchura intermedia de 1.024 y producto con compuertas limitado a ±2.048, embeddings posicionales absolutos aprendidos, tokenizador BPE a nivel de byte con 8.192 IDs (12 reservados, fin de documento en 8191) y pesos de salida no atados a los embeddings de entrada. Hay 12 bloques distintos y 20 aplicaciones de bloque por pasada directa.

## Arquitectura y entrenamiento

La arquitectura se organiza en tres tramos. Las pilas de entrada y salida ejecutan cada una un bloque de convolución seguido de un bloque de atención causal completa. Entre ambas, el núcleo compartido ejecuta dos veces la secuencia `Conv → Local-64 → Conv → Global → Conv → Local-128 → Conv → Global`, donde las ventanas locales incluyen el token actual. Antes de la segunda pasada, el modelo suma la entrada original del núcleo al estado más reciente y aplica LayerNorm. Cada bloque normaliza las entradas del mezclador y del feed-forward y actualiza con RMSNorm. Esta reutilización de parámetros reduce el recuento total manteniendo una profundidad efectiva de 20 aplicaciones de bloque.

El preentrenamiento consistió en predicción del siguiente token sobre texto empaquetado, con AdamW fusionado, precisión mixta FP16 y un tamaño de lote de seis secuencias de 800 tokens. La tasa de aprendizaje hizo warmup durante 4 millones de tokens objetivo nominales hasta 3e-4, decayó a 3e-5 a los 200 millones y se mantuvo ahí. La mezcla final de fuentes por actualización del optimizador fue: FineWeb `sample-10BT` 28,7%, Wikipedia en inglés (snapshot ZIM de febrero de 2026) 15,0%, FineWeb-Edu 15,0%, arXiv Papers 16,5%, YouTube Commons 14,6%, SwallowMath 6,1%, Stack Exchange Q&A 3,6% y PrimeIntellect Verifiable Math Problems 0,5%. FineWeb y FineWeb-Edu no se deduplicaron entre sí. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés mediante continuación de prefijo (next-token prediction).
- Razonamiento básico y matemáticas elementales, favorecido por la inclusión de SwallowMath y problemas de matemáticas verificables en el entrenamiento.
- Cierta familiaridad con texto científico y técnico por la cuota de arXiv Papers.
- Diálogo de tipo pregunta-respuesta heredado de Stack Exchange, aunque sin ajuste instructivo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Sin capacidades de visión, audio ni modo thinking.
- Multilingüe limitado: solo inglés.
- Capacidad de continuación con parada en fin de documento o al alcanzar 800 tokens entre prompt y completion.

## Casos de uso

- Investigación sobre arquitecturas eficientes: sirve como banco de pruebas para estudiar el efecto de la reutilización de capas (looped) y de las compuertas de atención por token en modelos de 40M de parámetros, con código de entrenamiento público.
- Fine-tuning para tareas de clasificación o etiquetado: al ser un modelo base pequeño, puede adaptarse con presupuesto reducido a tareas como análisis de sentimiento o detección de tópicos en inglés.
- Generación de texto de relleno y prototipado: útil para validar pipelines de inferencia (streaming, seeds, límites de tokens) antes de escalar a modelos mayores.
- Educación y docencia: permite ilustrar de forma práctica el preentrenamiento causal, la mezcla de datos y la evaluación por pérdida en ventanas retenidas sin requerir hardware caro.
- Experimentos de decodificación y muestreo: su generador admite semilla fija y límite de tokens nuevos, lo que facilita reproducir secuencias y comparar estrategias de sampling.
- Despliegue en entornos con recursos mínimos: con 40M de parámetros y pesos FP32 de unos 0,2 GB de repositorio, cabe en GPU consumer antiguas (el autor lo entrenó en una RTX 2080) para demos locales de continuación de texto.
- Aprendizaje de tokenizadores y análisis lingüístico: su BPE de 8.192 IDs a nivel de byte permite estudiar segmentación en corpus ingleses pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta evaluación interna de pérdida de validación sobre ventanas retenidas (60 ventanas por fuente, ponderadas por la cuota de muestreo), con la última validación en la actualización 1.369.700 y una pérdida ponderada cuyo valor queda truncado en la información proporcionada. El autor advierte que los cortes en la gráfica marcan cambios en la mezcla de validación y que las pérdidas a ambos lados no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (40,4M de parámetros, unos 162 MB en FP32); el consumo real depende del runtime y del tamaño de lote.
- GPU recomendadas: cualquier GPU CUDA con soporte para FP16; el autor entrenó e infirió en una GeForce RTX 2080. Para el ejemplo oficial con FlashAttention en Turing se requiere un fork específico.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media con al menos unos pocos GB de VRAM; también es viable en CPU para pruebas.
- Opciones de despliegue: el autor proporciona un script `generate.py` con PyTorch y safetensors que no usa Transformers. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI; la existencia de pesos ONNX en el repositorio sugiere posible exportación, pero no se detalla.
- Latencia y throughput: el script informa de tokens generados por segundo en la última línea de stderr, excluyendo carga del modelo y tokenización del prompt. No se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Waltzer-40M-base | 40,4M | 800 | CC0-1.0 | Hugging Face, pesos safetensors/ONNX | Base no instruido, núcleo looped, solo inglés |
| Modelos tipo GPT-2 small | 124M | 1.024 | MIT (según release) | Amplia | Referencia clásica de escala pequeña; comparación no disponible en benchmarks para este modelo |
| Modelos tipo Pythia-70M | 70M | 2.048 | Apache 2.0 | Amplia | Suite de investigación con checkpoints intermedios; comparación no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Riesgo alto de alucinación y de continuaciones incoherentes, propio de un modelo de 40M de parámetros.
- Contexto muy limitado (800 tokens en total entre prompt y completion), insuficiente para documentos largos o conversaciones multi-turno.
- Solo inglés; no hay soporte multilingüe documentado.
- Sesgos heredados de las fuentes de entrenamiento (Wikipedia, FineWeb, YouTube, Stack Exchange, arXiv), sin filtrado ni mitigación documentados.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no apto para pipelines de producción que requieran estas capacidades.
- La licencia CC0-1.0 permite uso comercial y modificación sin restricciones, pero el autor no ofrece garantías ni soporte.
- La evaluación se limita a pérdida interna de validación; no hay benchmarks estándar que permitan estimar calidad en tareas downstream.
- El ejemplo oficial depende de versiones concretas (Python 3.14, PyTorch 2.15, fork de FlashAttention para Turing), lo que puede complicar la reproducibilidad en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamoverton/waltzer-40m-base
- Código y documentación del proyecto: https://github.com/williamoverton/models-from-scratch
- Fork de FlashAttention para Turing: https://github.com/williamoverton/flash-attention-2080ti/tree/3b3e89957f702999a8d1759c36be9136066c1d59
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb/viewer/sample-10BT
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Dataset arXiv Papers: https://huggingface.co/datasets/common-pile/arxiv_papers/tree/963fe980c55b353980653f1a27c1dc0c8a2d7058
- Dataset YouTube Commons: https://huggingface.co/datasets/common-pile/youtube/tree/1c521ef383cf87402cb9a7b999d3032d8107c972
- Dataset Stack Exchange Q&A: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_best_voted_answer_jsonl/tree/88957a0e825f49aeb2a7bfd828cb46b79010b286
- Dataset PrimeIntellect Verifiable Math Problems: https://huggingface.co/datasets/PrimeIntellect/verifiable-math-problems/tree/2ad7c92aaa5efa5a4a8c74e43d57b432529f339b
- Dataset SwallowMath: https://huggingface.co/datasets/tokyotech-llm/swallow-math/tree/014870710de3c5c70e75a61f7c4946185799f958
