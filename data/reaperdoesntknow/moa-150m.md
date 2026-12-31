# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también referido en la model card como MoA-Metric-LM-150M / Convergent) es un modelo de lenguaje causal compacto de aproximadamente 150 millones de parámetros desarrollado por el usuario `reaperdoesntknow`, etiquetado con el proyecto Convergent. Su propuesta diferencial es sustituir la atención por producto escalar habitual por una atención métrica (distancias L2, coseno o Mahalanobis diagonal) y un bloque híbrido de mezcla de arquitecturas (MoA) que enruta cada token entre cuatro subcabezas: convolución local, atención métrica multi-cabeza, mezcla de canales tipo MLP y atención multi-query con K/V compartidas.

El modelo incorpora además BlackHoleRoPE, una variante de RoPE aprendible y numéricamente estable, y un regularizador de desigualdad triangular para mantener la coherencia geométrica de las cabezas métricas. Está pensado para entrenarse e inferirse en hardware modesto, con soporte explícito para CPU en FP32 sobre AVX2/AVX-512, y es compatible con la librería `transformers`.

El contexto de entrenamiento se sitúa entre 512 y 1024 tokens, aunque la configuración admite hasta 2048. Se trata de un modelo experimental orientado a investigación sobre atención basada en distancias, con presupuestos de entrenamiento muy reducidos (cientos de miles de tokens), licencia Apache 2.0, únicamente inglés y un uso previsto limitado a asistentes compactos, lectura de contexto y razonamiento matemático de estilo paso a paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con bloque MoA (router por token sobre LocalConv, MetricMHAttention, ChannelMix y MetricMQA), atención métrica (L2, coseno, Mahalanobis diagonal) y BlackHoleRoPE |
| Parámetros totales | ~150 M (el recuento exacto depende del vocabulario; ver `config.json`) |
| Parámetros activos | No aplica como MoE sparse; el router mezcla cabezas por token dentro de cada bloque. Valor no disponible |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No se documentan cuantizaciones oficiales. Inferencia en FP32, BF16 y FP16; entrenamiento en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos `transformers`/PyTorch (formato no detallado en la model card) |

## Arquitectura y entrenamiento

El bloque MoA combina cuatro ramas que un router por token mezcla de forma suave mediante pesos en `{LocalConv, MetricMH, ChannelMix, MetricMQA}`, con un posible sesgo opcional antes del softmax. Las cabezas de atención puntúan mediante `-||q-k||²/sqrt(d)` (L2), producto escalar normalizado escalado (coseno) o escalado diagonal por dimensión (Mahalanobis), con logits escalados por un alfa aprendible y una máscara opcional de poda por radio. La ruta de valores incluye proyectores Up/Down con compuerta posterior a la atención. MetricMQA comparte proyecciones de K y V y difunde las consultas multi-cabeza, lo que reduce memoria y coste. El FFN, denominado HyperFFN, combina un MLP SwiGLU con SepConv1d y una ruta de bajo rango, mezclados por router. BlackHoleRoPE aplica rotaciones unitarias a Q/K y una amplificación acotada de energía en V con modulación opcional por discrepancia, con parámetros sintetizados desde una base de Fourier pequeña. Un regularizador de desigualdad triangular penaliza violaciones sobre tripletas aleatorias.

La model card reporta un número de capas variable según variante (12–24 bloques MoA) y una dimensión oculta no confirmada para la variante de 150 M; menciona 400 M como variante separada, sin ficha independiente en la información disponible. Los datos de entrenamiento provienen de cinco conjuntos: `WeMake/Intelligent-Content-Understanding` (~256k tokens, secuencias [8, 256] y [4, 512]), `QingyiSi/Alpaca-CoT` (~128K tokens, [2, 1024], [1, 2048], [4, 512]), `HuggingFaceH4/MATH-500` (~256k tokens, [8, 256], [4, 512]), `zai-org/LongWriter-6k` (~128k tokens, [2, 1024], [1, 2048]) y `m-a-p/DeepWriting-20K` (listado en metadatos). La fase SFT con `prithivMLmods/Deepthink-Reasoning` reportó una pérdida final de 0.3200 con 128 512 tokens totales. La receta usa AdamW/Adam (beta1=0.9, beta2=0.95–0.999), LR coseno o warmup lineal, FP32 y lotes [2–4, 512–1024] en CPU. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, con estilo conversacional según los tags del repositorio.
- Razonamiento matemático de estilo paso a paso, alineado con datos tipo MATH-500 y prompts de cadena de razonamiento.
- Lectura y respuesta sobre contenido de contexto corto, hasta 512–1024 tokens de entrenamiento y 2048 en configuración.
- Escritura y continuaciones de contenido largo derivadas de LongWriter-6k y DeepWriting-20K.
- Mezcla adaptativa por token de operaciones locales y globales gracias al router MoA.
- Compatible con `transformers` (`AutoModelForCausalLM`, `pipeline`) y `accelerate`.
- Métrica de evaluación propia `moa_metric` y etiquetas `trl`/`sft` en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Investigación sobre atención métrica: replicar experimentos con L2, coseno y Mahalanobis diagonal y comparar estabilidad y eficiencia muestral frente a atención por producto escalar.
- Prototipado en CPU: ejecutar un LM pequeño en portátiles o servidores sin GPU para validar prompts de QA y razonamiento matemático básico.
- Asistentes embebidos de dominio acotado en inglés: generar respuestas cortas a preguntas técnicas o de lectura de documentos pequeños, con contexto de hasta ~1024 tokens.
- Evaluación de BlackHoleRoPE: probar extrapolación de longitud más allá de 1024 tokens con la configuración que permite 2048, midiendo degradación de calidad.
- Generación de borradores de escritura breve: continuaciones y reescrituras a partir de los datos de LongWriter-6k y DeepWriting-20K, siempre con revisión humana.
- Experimentos de regularización geométrica: medir el efecto del regularizador de desigualdad triangular sobre la calidad de las representaciones y la convergencia.
- Docencia y benchmarking interno: modelo ligero como referencia base en pruebas de pipelines de `transformers`, SFT con TRL y métricas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una pérdida final de 0.3200 en SFT con 128 512 tokens y describe descensos saludables de pérdida en secuencias de 512 y 1024 en ejecuciones en CPU, sin cifras comparativas frente a MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: ~0.6 GB en FP32 solo para pesos de ~150 M; la memoria total de inferencia queda por debajo de 1 GB en FP32 y aproximadamente 0.3–0.4 GB en FP16/BF16, sin contar caché KV, que es pequeña a 512–1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre (GTX 1050 Ti, RTX 3060, A10, A100, H100); el modelo plantea como plataforma principal la CPU.
- Cabe en GPU de consumo: sí, ampliamente, en cualquier tarjeta con ≥2 GB.
- CPU: ejecución documentada en FP32 sobre AVX2/AVX-512; es el escenario de referencia.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM` y `pipeline`), `accelerate`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-150M | ~150 M | 512–1024 entrenado; config hasta 2048 | Sin benchmarks; pérdida SFT 0.3200 | Apache 2.0 | Hugging Face (`reaperdoesntknow/MoA-150M`) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de comparativas frente a otros modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento con presupuestos muy reducidos (cientos de miles de tokens): conocimientos factuales de internet muy limitados y alto riesgo de alucinación.
- Uso no previsto para dominios críticos de seguridad ni respuestas factuales exigentes a escala web, según el propio autor.
- Idiomas: solo inglés; no hay evidencia de capacidad multilingüe.
- Contexto: calidad potencialmente degradada más allá de 1024 tokens pese a la configuración de 2048, dado que el entrenamiento prioriza 512–1024.
- Errores numéricos: la model card advierte de posibles NaN/Inf durante el muestreo si las máscaras no son aditivas 0/-inf; conviene limitar logits cuando haya filas completamente enmascaradas.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y avisos; el autor recomienda evaluación previa al despliegue.
- Repositorio con 2.5 GB y tan solo 3 likes: señales de proyecto experimental y poco rodado; cifras de parámetros dependientes del vocabulario y variantes de capas no cerradas.
- No se documenta soporte de cuantización, tool calling ni agentes, lo que restringe su uso en pipelines de producción complejos.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Datasets citados: `WeMake/Intelligent-Content-Understanding`, `QingyiSi/Alpaca-CoT`, `HuggingFaceH4/MATH-500`, `zai-org/LongWriter-6k`, `m-a-p/DeepWriting-20K`, `prithivMLmods/Deepthink-Reasoning`
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
