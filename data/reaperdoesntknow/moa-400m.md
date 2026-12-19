# reaperdoesntknow/MoA-400M

## Resumen

MoA-400M (también referido en su model card como MoA-Metric-LM-400M) es un modelo de lenguaje causal de aproximadamente 400 millones de parámetros desarrollado por el usuario de Hugging Face `reaperdoesntknow`, con etiquetas que apuntan a Convergent Intelligence y a una arquitectura MoA (Mixture-of-Architectures). Su propuesta central es sustituir la atención por producto escalar estándar por una atención nativa de métricas (distancias L2, coseno o diag-Mahalanobis) y añadir una codificación posicional propia denominada BlackHoleRoPE, con el objetivo de mejorar la estabilidad y la eficiencia de muestras durante el entrenamiento.

El modelo está diseñado para entrenar y ejecutarse en hardware modesto, con especial énfasis en CPU (FP32 sobre AVX2/AVX-512), manteniéndose compatible con la librería Transformers. Se entrenó con presupuestos de tokens reducidos (cientos de miles) sobre dos conjuntos de datos orientados a razonamiento matemático y comprensión de contexto largo, y su ventana de contexto se sitúa en 512–1024 tokens durante el entrenamiento, con configuración que permite hasta 2048.

Su relevancia actual es principalmente de investigación: explora geometrías de atención alternativas, enrutado por token entre cuatro cabezas distintas y regularización basada en la desigualdad triangular, todo en un tamaño que cabe en equipos de consumo. No obstante, la información pública disponible es escasa y no incluye benchmarks ni resultados cuantitativos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures); atención nativa de métricas (L2, coseno, diag-Mahalanobis) y MetricMQA; codificación posicional BlackHoleRoPE |
| Parámetros totales | ~400 M (el recuento exacto depende del vocabulario; ver config.json) |
| Parámetros activos | No disponible (el enrutado es por token entre cuatro cabezas, pero no se publica el número de parámetros activos) |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No se documentan cuantizaciones oficiales; la inferencia soporta FP32, BF16 y FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según la model card; el campo de licencia del repositorio figura como no disponible) |
| Formato de pesos | Pesos para Transformers (safetensors/PyTorch); el repositorio ocupa 3,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre bloques MoA de 12 a 24 capas según la variante, con tamaño oculto de al menos 1024 en la variante de 400 M. Cada bloque incluye un enrutador por token (TokenRouter) que mezcla de forma suave cuatro cabezas: LocalConv (convolución depthwise local por token), MetricMHAttention (atención multi-cabeza con puntuaciones basadas en distancias L2, coseno o diag-Mahalanobis), ChannelMix (MLP) y MetricMQA (atención multi-query con K/V compartidas). La FFN se denomina HyperFFN y combina un MLP SwiGLU con SepConv1d y una ruta de bajo rango, también mezclada por el enrutador.

La innovación técnica principal es BlackHoleRoPE: una variante de RoPE aprendible en la que las rotaciones de Q/K tienen módulo unitario (unitaria, numéricamente estable) y la ruta de V recibe una amplificación de energía acotada (energy_min..energy_max) con modulación opcional por una señal de discrepancia. Los parámetros se sintetizan a partir de una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la generalización en longitud. Además, se aplica un regularizador de desigualdad triangular (TI) sobre tripletas aleatorias para evitar geometrías métricas degeneradas.

El entrenamiento se realizó en CPU en FP32 con Adam/AdamW, learning rate con warmup lineal o coseno, y lotes de [2–4, 512–1024]. Los conjuntos de datos citados son Agentic-Long-Context-Understanding-QA (preguntas de lectura y recuperación de largo alcance) y MATH-500 (problemas matemáticos para razonamiento paso a paso), con presupuestos de aproximadamente 256 000 tokens cada uno. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto causal en inglés (idiomas soportados no confirmados).
- Razonamiento matemático paso a paso, orientado por el entrenamiento en MATH-500.
- Comprensión de contexto largo y preguntas de recuperación sobre documentos extensos.
- Conversación multi-turno básica (etiqueta `conversational`).
- Enrutado por token entre cuatro operaciones internas (convolución local, atención métrica, MLP y MQA).
- Ejecución en CPU en FP32, además de inferencia en BF16/FP16.
- Compatibilidad con la API de Transformers (`AutoModelForCausalLM`, `pipeline`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente compacto en local: el modelo cabe en CPU y en GPUs de consumo, por lo que puede desplegarse como asistente de texto en entornos sin acelerador dedicado, usando FP32 o BF16 según el hardware.
- Razonamiento matemático guiado: con el formato "Reasoning:" del ejemplo de la model card, puede resolver problemas aritméticos y algebraicos sencillos paso a paso, útil como banco de pruebas para técnicas de razonamiento en modelos pequeños.
- Preguntas sobre documentos largos: su entrenamiento en Agentic-Long-Context-Understanding-QA lo hace adecuado para tareas de lectura y recuperación dentro de ventanas de 512–1024 tokens, por ejemplo resúmenes de informes o extracción de datos de contratos breves.
- Investigación en atención métrica: sirve como referencia reproducible para estudiar el efecto de distancias L2, coseno y diag-Mahalanobis frente a producto escalar, así como el regularizador de desigualdad triangular.
- Experimentos de generalización en longitud: BlackHoleRoPE está pensado para extrapolar más allá de la longitud de entrenamiento, por lo que puede emplearse en estudios de degradación de calidad al aumentar el contexto hasta 2048 tokens.
- Prototipado de arquitecturas MoA: el enrutado por token entre cuatro cabezas permite analizar qué operación se activa en cada token y comparar configuraciones de enrutador o de puertas de características.
- Generación de texto en pipelines educativos: al ser un modelo de 400 M con licencia Apache-2.0, es apto para demostraciones docentes de fine-tuning y despliegue con Transformers en aulas o laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente que los registros de entrenamiento mostraban un descenso saludable de la pérdida a longitudes de 512 y 1024 tokens en ejecuciones en CPU, sin cifras concretas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en FP16/BF16 y unos 3,2 GB en FP32 para los ~400 M de parámetros, sin contar la caché KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060 o superiores) es suficiente en FP16; en FP32 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más; también funciona en CPU con AVX2/AVX-512.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` y `pipeline`), con `accelerate` para gestión de dispositivo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput estimados: no disponibles; el autor indica que el modelo está implementado para comportarse bien en FP32 sobre CPU con AVX2/AVX-512, pero no publica medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-400M | ~400 M | 512–1024 (hasta 2048 en config) | Apache-2.0 (según model card) | Hugging Face, Transformers | Atención métrica y BlackHoleRoPE; sin benchmarks publicados |
| Qwen2.5-0.5B | 0,5 B | 32 768 tokens | Apache-2.0 | Hugging Face, Transformers, GGUF | Modelo generalista con evaluación publicada |
| SmolLM2-360M | 360 M | 8 192 tokens | Apache-2.0 | Hugging Face, Transformers, GGUF | Entrenado con presupuesto de tokens mucho mayor |
| GPT-2 (355M) | 355 M | 1024 tokens | MIT | Hugging Face, Transformers | Referencia clásica de atención por producto escalar |

La comparación con alternativas generalistas debe tomarse con cautela: MoA-400M prioriza la exploración arquitectónica sobre el rendimiento medido, y no hay datos de evaluación que permitan situarlo frente a Qwen2.5-0.5B o SmolLM2-360M en tareas estándar.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que el rendimiento real en tareas estándar es desconocido.
- El presupuesto de entrenamiento es reducido (cientos de miles de tokens por conjunto de datos), muy inferior al de modelos generalistas del mismo tamaño, lo que limita el conocimiento factual y la fluidez.
- Riesgo alto de alucinación en preguntas factuales de alcance amplio; el propio autor desaconseja su uso para QA factual a escala web.
- No apto para usos críticos de seguridad ni para dominios que exijan precisión garantizada.
- La ventana de contexto efectiva es de 512–1024 tokens; aunque la configuración permite 2048, la calidad más allá de la longitud de entrenamiento depende del hardware y de los datos.
- Los idiomas soportados no están documentados; la model card y los ejemplos están en inglés.
- La licencia figura como Apache-2.0 en la model card, pero el campo de licencia del repositorio de Hugging Face aparece como no disponible; conviene verificarlo antes de un uso comercial.
- El autor advierte de posibles NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf) o si no se define `pad_token_id` en `.generate()`.
- El repositorio tiene 1 like y 1607 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-400M
- Conjunto de datos MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Conjunto de datos LongForm: https://huggingface.co/datasets/akoksal/LongForm
- Conjunto de datos Agentic-Long-Context-Understanding-QA (citado en la model card): https://huggingface.co/datasets/yzhuang/Agentic-Long-Context-Understanding-QA
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
