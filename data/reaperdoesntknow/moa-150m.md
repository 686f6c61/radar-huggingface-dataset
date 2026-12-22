# reaperdoesntknow/MoA-150M

## Resumen

MoA-150M (también referido en la model card como MoA-Metric-LM-150M) es un modelo de lenguaje causal de aproximadamente 150 millones de parámetros desarrollado por el usuario de Hugging Face `reaperdoesntknow`, asociado a la etiqueta Convergent. Su principal singularidad es que sustituye la atención por producto escalar estándar por una atención "métrica nativa" que puntúa las cabezas mediante distancias L2, coseno o Mahalanobis diagonal, junto con una variante de RoPE denominada BlackHoleRoPE y un bloque Mixture-of-Architectures (MoA) que enruta cada token entre cuatro cabezas especializadas.

El modelo está diseñado explícitamente para entrenar e inferir en hardware modesto, con enfoque CPU-first (FP32 sobre AVX2/AVX-512), y se distribuye bajo licencia Apache-2.0. Está orientado a investigación sobre atención basada en distancias y sesgos inductivos geométricos, así como a asistentes compactos y razonamiento matemático de estilo paso a paso.

Su relevancia actual es acotada pero interesante para la comunidad de investigación: ofrece una implementación abierta y ligera de ideas poco comunes (atención métrica, regularizador de desigualdad triangular, RoPE con base de Fourier) que pueden reproducirse en equipos sin GPU. El presupuesto de entrenamiento es reducido (cientos de miles de tokens), por lo que debe considerarse un modelo de investigación más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques MoA (Mixture-of-Architectures) y atención métrica nativa |
| Parámetros totales | ~150 M (el recuento exacto depende del vocabulario; ver `config.json`) |
| Parámetros activos | No aplica (no es MoE; el router MoA mezcla cabezas, no expertos dispersos) |
| Longitud de contexto | Entrenado principalmente a 512–1024 tokens; la configuración permite hasta 2048 |
| Tipos de cuantización | No disponible (la model card solo menciona FP32 para entrenamiento y FP32/BF16/FP16 para inferencia) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos de Transformers (compatible con `AutoModelForCausalLM`); no se indica GGUF ni otros formatos |

Datos adicionales de la model card: 12–24 capas según variante, hidden size ≥ 1024 en la variante de 400 M, dimensión de cabeza divisible por el número de cabezas, y tamaño del repositorio de 2,5 GB.

## Arquitectura y entrenamiento

El bloque MoA enruta cada token, mediante un router soft, entre cuatro cabezas: LocalConv (convolución depthwise local), MetricMHAttention (atención multi-cabeza métrica), ChannelMix (MLP) y MetricMQA (atención multi-query con K/V compartidas). La atención métrica puntúa con L2 (`-||q-k||² / sqrt(d)`), coseno normalizado escalado o Mahalanobis diagonal por cabeza, con logits escalados por un α aprendible y una máscara opcional de poda por radio. La ruta de valores incorpora proyectores Up/Down con gating.

BlackHoleRoPE aplica rotación unitaria solo a Q/K (preserva normas), mientras que V recibe una amplificación de energía acotada (`energy_min..energy_max`) con modulación opcional por una señal de discrepancia. Los parámetros posicionales se sintetizan a partir de una base de Fourier pequeña, lo que reduce el tamaño de caché y favorece la generalización en longitud. El FFN es un HyperFFN compuesto por SwiGLU MLP, SepConv1d y una ruta de bajo rango, mezclados por el router. Se añade un regularizador de desigualdad triangular (TI) que penaliza violaciones sobre triples aleatorios para evitar geometrías métricas degeneradas.

El entrenamiento se realizó en CPU en FP32, con AdamW/Adam (β₁=0,9, β₂=0,95–0,999), LR coseno o warmup lineal, y lotes de `[2–4, 512–1024]`. Los datasets citados incluyen WeMake/Intelligent-Content-Understanding (~256k tokens), QingyiSi/Alpaca-CoT (~128k tokens), HuggingFaceH4/MATH-500 (~256k tokens), zai-org/LongWriter-6k (~128k tokens) y m-a-p/DeepWriting-20K, además de una fase SFT con prithivMLmods/Deepthink-Reasoning (loss final reportada de 0,3200 sobre 128.512 tokens). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y modo conversacional.
- Razonamiento matemático de estilo paso a paso (entrenado con MATH-500 y un dataset de razonamiento).
- Comprensión de contenido y tareas de lectura/QA de contexto medio (hasta ~1024 tokens en entrenamiento, 2048 en configuración).
- Escritura y generación de contenido largo (dataset LongWriter-6k).
- Instrucciones conversacionales vía SFT (Alpaca-CoT).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con la API estándar de `transformers`.
- Capacidad de ejecución en CPU en FP32, pensada para máquinas con AVX2/AVX-512.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación sobre atención basada en distancias: el modelo sirve como banco de pruebas reproducible para comparar atención L2, coseno y Mahalanobis diagonal frente a producto escalar en un presupuesto de cómputo mínimo.
- Experimentos de generalización en longitud: BlackHoleRoPE está diseñado para extrapolar más allá de la longitud de entrenamiento, por lo que es útil para estudiar el comportamiento posicional hasta 2048 tokens.
- Prototipado de asistentes compactos en CPU: permite desplegar un chatbot básico en servidores sin GPU usando `transformers` en FP32, adecuado para demos internas y validación de ideas.
- Educación y demostraciones de razonamiento matemático elemental: con prompts del tipo "Reasoning:", el modelo produce cadenas de pasos para problemas aritméticos y algebraicos sencillos.
- Generación de texto y resúmenes de documentos cortos: su ventana de 512–1024 tokens cubre artículos breves, correos y notas técnicas.
- Estudio de enrutamiento MoA: el router por token entre LocalConv, MetricMH, ChannelMix y MetricMQA permite analizar qué cabeza se activa según el tipo de token y la tarea.
- Evaluación de regularizadores geométricos: el regularizador TI puede activarse o desactivarse para medir su efecto sobre la estabilidad y la calidad de la atención métrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una loss final de SFT de 0,3200 sobre 128.512 tokens con el dataset prithivMLmods/Deepthink-Reasoning, sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB en FP32 para 150 M de parámetros; ~0,3 GB en FP16/BF16. El repositorio ocupa 2,5 GB, probablemente por incluir checkpoints u otros artefactos.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM es suficiente; el modelo está pensado para CPU, por lo que GPU no es requisito.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: `transformers` (con `accelerate`), `pipeline("text-generation")`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el diseño es CPU-first y que se comporta bien en FP32 sobre AVX2/AVX-512, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-150M | ~150 M | 512–1024 (hasta 2048 en config) | Atención métrica + MoA + BlackHoleRoPE | Apache-2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer estándar con atención por producto escalar | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Transformer denso, entrenado con billones de tokens | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer denso con GQA | Apache-2.0 | Hugging Face |

La comparación debe interpretarse con cautela: MoA-150M se entrena con cientos de miles de tokens, mientras que SmolLM-135M y Qwen2.5-0.5B se entrenan con billones. MoA-150M compite en interés arquitectónico, no en calidad de generación.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (cientos de miles de tokens), lo que implica conocimiento factual limitado y alta probabilidad de alucinación en preguntas abiertas.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto efectivo de 512–1024 tokens; aunque la configuración permite 2048, la calidad más allá de la longitud de entrenamiento no está garantizada.
- La model card desaconseja explícitamente su uso en aplicaciones críticas de seguridad, QA factual a escala web o dominios que exijan precisión garantizada.
- No se documentan evaluaciones de sesgos ni de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no está validado para producción.
- La model card advierte de posibles NaN/Inf durante el muestreo si las máscaras no son aditivas (0/-inf) o si las filas quedan completamente enmascaradas; conviene aplicar clamping de logits.
- El tamaño del repositorio (2,5 GB) es desproporcionado para 150 M de parámetros; verificar qué artefactos adicionales contiene antes de descargarlo.
- La model card mezcla referencias a una variante de 400 M (hidden size ≥ 1024, ejemplo con `MoA-400M` en el pipeline), lo que puede generar confusión sobre qué configuración corresponde exactamente al repositorio `MoA-150M`.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-150M
- Datasets citados:
  - https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
  - https://huggingface.co/datasets/QingyiSi/Alpaca-CoT
  - https://huggingface.co/datasets/HuggingFaceH4/MATH-500
  - https://huggingface.co/datasets/zai-org/LongWriter-6k
  - https://huggingface.co/datasets/m-a-p/DeepWriting-20K
  - https://huggingface.co/datasets/prithivMLmods/Deepthink-Reasoning
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
