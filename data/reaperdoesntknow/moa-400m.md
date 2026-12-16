# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (también denominado MoA-Metric-LM-400M Convergent) es un modelo de lenguaje causal de aproximadamente 400 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su propuesta principal es sustituir la atención por producto escalar estándar por una atención nativa de métricas (L2, coseno o Mahalanobis diagonal) y complementarla con BlackHoleRoPE, una variante aprendible de RoPE, dentro de una arquitectura Mixture-of-Architectures (MoA) que enruta cada token entre cuatro cabezas: convolución local, atención multi-cabeza métrica, mezcla de canales (MLP) y atención multi-query métrica.

El modelo está diseñado para entrenar y ejecutarse en hardware modesto, con especial énfasis en CPU (FP32 sobre AVX2/AVX-512), manteniendo compatibilidad total con la librería Transformers. Se entrenó con presupuestos de tokens reducidos (cientos de miles) sobre los datasets Agentic-Long-Context-Understanding-QA y MATH-500, con longitudes de secuencia de 512 a 1024 tokens y configuración que permite hasta 2048.

Su relevancia actual es de carácter investigador: explora sesgos inductivos geométricos (atención basada en distancias, regularizador de desigualdad triangular, codificación posicional extrapolable) en un tamaño que puede reproducirse en equipos de consumo, lo que lo convierte en una plataforma útil para experimentación académica más que para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures); atención nativa de métricas (L2, coseno, Mahalanobis diagonal) + MetricMQA; BlackHoleRoPE; HyperFFN |
| Parametros totales | ~400 M (el recuento exacto depende del vocabulario; consultar config.json) |
| Parametros activos | No aplica (no es MoE; el enrutado es por token entre cabezas, no entre expertos) |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantizacion | No disponible (la model card solo menciona FP32 para entrenamiento e inferencia en FP32/BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | Pesos de Transformers (safetensors/PyTorch); el repositorio ocupa 3.4 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en 12–24 capas (según la variante) con tamaño oculto de al menos 1024 en la variante de 400 M. Cada bloque MoA aplica un router por token que mezcla suavemente cuatro cabezas: LocalConv (convolución depthwise local), MetricMHAttention (atención multi-cabeza métrica), ChannelMix (MLP) y MetricMQA (atención multi-query con K/V compartidas). La atención métrica puntúa con distancias L2 escaladas por sqrt(d), coseno normalizado o Mahalanobis diagonal por cabeza, con logits escalados por un alfa aprendible y enmascarado opcional por radio. BlackHoleRoPE rota Q/K con módulo unitario (estabilidad numérica) y aplica a V una amplificación de energía acotada entre energy_min y energy_max, con parámetros sintetizados desde una base de Fourier pequeña que reduce el tamaño de caché y favorece la generalización en longitud. El FFN es un HyperFFN que combina SwiGLU, SepConv1d y una ruta de bajo rango, mezclados por el router. Un regularizador de desigualdad triangular penaliza violaciones sobre tripletas aleatorias para evitar geometrías métricas degeneradas.

El entrenamiento se realizó en CPU en FP32 con optimizador AdamW o Adam (beta1=0.9, beta2 entre 0.95 y 0.999), batch de 2–4 y secuencias de 512–1024 tokens, con LR coseno o warmup lineal. Los datasets declarados son Agentic-Long-Context-Understanding-QA (preguntas de lectura y recuperación de largo alcance, ~256 000 tokens) y MATH-500 (problemas matemáticos para razonamiento paso a paso, ~256 000 tokens). No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto causal con decodificación autoregresiva estándar (sampling, top-p, temperatura).
- Razonamiento matemático paso a paso, orientado por el entrenamiento sobre MATH-500.
- Comprensión de contexto largo y preguntas de recuperación dentro del documento, orientada por Agentic-Long-Context-Understanding-QA.
- Conversación multi-turno básica (etiqueta conversational en la ficha de HF).
- Compatibilidad con la API de Transformers: `AutoModelForCausalLM`, `AutoTokenizer` y `pipeline("text-generation")`.
- Ejecución en CPU en FP32, además de inferencia en FP16/BF16.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo permite comparar empíricamente cabezas L2, coseno y Mahalanobis diagonal frente a atención por producto escalar en un tamaño reproducible en CPU.
- Experimentación con codificación posicional extrapolable: BlackHoleRoPE puede evaluarse en tareas de generalización en longitud más allá de los 1024 tokens de entrenamiento.
- Aprendizaje y docencia: el modelo se entrena y ejecuta en portátiles con AVX2/AVX-512 en FP32, lo que facilita demostraciones de arquitecturas MoA y routers por token.
- Asistentes compactos de dominio acotado: con 400 M de parámetros y contexto de 1024–2048 tokens, puede integrarse en aplicaciones locales de bajo consumo para respuestas breves y resúmenes de documentos cortos.
- Razonamiento matemático elemental: el ajuste sobre MATH-500 lo hace adecuado para prototipos de resolución de problemas aritméticos y algebraicos paso a paso, siempre con validación humana.
- QA sobre documentos largos en prototipos: su entrenamiento en preguntas de comprensión de contexto largo permite probar pipelines de lectura y recuperación sobre textos de hasta ~2 K tokens.
- Banco de pruebas de regularización geométrica: el regularizador de desigualdad triangular y las puertas de características por cabeza son puntos de experimentación para estudiar estabilidad de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los registros de entrenamiento mostraron un descenso saludable de la pérdida en longitudes de 512 y 1024 tokens en ejecuciones en CPU, sin cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB en FP32 (400 M de parámetros a 4 bytes), ~0,8 GB en FP16/BF16; el repositorio completo ocupa 3,4 GB por incluir pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente en FP16; en FP32 basta con 2–3 GB. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en CPU con AVX2/AVX-512.
- Opciones de despliegue: Transformers con `device_map="cpu"` o GPU, `pipeline("text-generation")` y `accelerate`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se mencionan pesos GGUF.
- Latencia y throughput estimados: no disponible. La model card solo indica que el modelo está implementado para comportarse bien en FP32 sobre CPU con AVX2/AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512–1024 entrenado, hasta 2048 en config | Atención métrica + BlackHoleRoPE + MoA | Apache-2.0 (según model card) | Hugging Face |
| GPT-2 (124M–1.5B) | 124 M–1.5 B | 1024 | Transformer estándar con atención por producto escalar | MIT | Hugging Face |
| SmolLM2-360M | 360 M | 8192 | Transformer estándar, entrenado a gran escala | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 0.5 B | 32 768 | Transformer estándar con GQA | Apache-2.0 | Hugging Face |

La comparación es cualitativa: no hay benchmarks publicados para MoA-400M que permitan contrastar rendimiento numérico con estas alternativas. Frente a GPT-2, SmolLM2-360M y Qwen2.5-0.5B, MoA-400M destaca por su propuesta arquitectónica experimental y su enfoque CPU-first, pero parte de un presupuesto de entrenamiento mucho menor (cientos de miles de tokens frente a billones en los modelos de referencia), por lo que su calidad de generación general será previsiblemente inferior.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens): el modelo no debe esperarse que iguale en conocimiento factual o fluidez a modelos del mismo tamaño entrenados a gran escala.
- Riesgo alto de alucinación en preguntas factuales abiertas; la model card desaconseja explícitamente su uso para QA factual a escala web.
- No apto para usos críticos de seguridad ni dominios que requieran precisión garantizada.
- Contexto efectivo limitado: entrenado a 512–1024 tokens; aunque BlackHoleRoPE es extrapolable, la calidad y el throughput más allá de esas longitudes dependen del hardware y los datos.
- Idiomas soportados no disponibles: no hay evidencia de capacidades multilingües.
- Licencia: la model card declara Apache-2.0, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Estabilidad numérica: la model card advierte de posibles NaN/Inf durante el sampling si las máscaras no son aditivas (0/-inf), si no se hace clamp de logits en filas totalmente enmascaradas o si no se fija `pad_token_id` en `.generate()`.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- El recuento exacto de parámetros depende del vocabulario y debe consultarse en `config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Dataset Agentic-Long-Context-Understanding-QA: https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
