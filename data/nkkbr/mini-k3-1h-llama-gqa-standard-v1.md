# nkkbr/Mini-K3-1H-llama-gqa-standard-v1

## Resumen

Mini-K3-1H-llama-gqa-standard-v1 es un checkpoint de investigación de preentrenamiento creado por el usuario nkkbr (Hugging Face), concebido como el control de atención Llama dentro de un experimento de ablación de cuatro modelos que compara MHA frente a GQA y distintos mecanismos residuales. No es un modelo de propósito general ni un asistente: es una réplica a pequeña escala de la arquitectura de Kimi-K3 (proyecto al que alude la etiqueta kimi-k3) que conserva su Stable LatentMoE, su primera capa densa SiTU-GLU, su tokenizador y su mecanismo de Quantile Balancing en línea, pero sustituye los 13 mezcladores de secuencia por atención estándar GQA sin sesgo y RoPE de cabeza completa.

El modelo tiene 966.297.344 parámetros lógicos, de los cuales 303.073.024 se activan por token (arquitectura MoE con 64 expertos enrutados más 2 compartidos y top-k 4), una anchura oculta de 1024, 13 capas decodificadoras, 8 cabezas de consulta y 4 de clave/valor con anchura de cabeza 128, y un vocabulario de 163.840 tokens. Se ha entrenado exactamente con 16.000.000.000 de objetivos de pérdida válidos en secuencias de 8.192 tokens, en BF16, sin ninguna fase de post-entrenamiento.

Su relevancia es metodológica más que práctica: permite aislar el efecto de la elección de atención y del mecanismo residual sobre el mismo corpus, la misma semilla (20260914) y la misma inicialización canónica por nombre y forma, de modo que los parámetros compartidos entre variantes arrancan byte a byte idénticos. El autor advierte que es un proxy de investigación y que las conclusiones a esta escala no deben extrapolarse sin confirmación al Kimi-K3 completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con atención GQA estándar (Q/K/V/O sin sesgo), RoPE de cabeza completa y MoE tipo Stable LatentMoE |
| Parámetros totales | 966.297.344 (lógicos) |
| Parámetros activos | 303.073.024 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (solo se publican pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), con código propio modeling_mini_k3.py y configuration_mini_k3.py; también pytorch |

Otros datos técnicos relevantes: 13 capas decodificadoras, anchura oculta 1024, 8 cabezas Q / 4 cabezas KV / anchura de cabeza 128, RoPE theta 10000.0 reiniciado en cada frontera de documento empaquetado, 1 capa densa antes del bloque MoE, 64 expertos enrutados y 2 compartidos con top-k 4, anchura oculta de experto enrutado 512, vocabulario 163.840, BOS 163.584, EOS de generación 163.586, PAD 163.839, revisión final `checkpoint-tokens-016000000000-final`, 24.415 pasos de optimizador, tamaño del repositorio 15,8 GB.

## Arquitectura y entrenamiento

La arquitectura es un decoder de 13 capas con atención GQA estándar: proyecciones Q/K/V/O sin sesgo, sin compresión MLA y sin puerta de salida de atención, con RoPE de cabeza completa (theta 10000.0) que se reinicia a cero en cada frontera de documento. Los residuos son PreNorm estándar. Tras una única capa densa SiTU-GLU se sitúa el bloque Stable LatentMoE, con 64 expertos enrutados y 2 compartidos, top-k 4 y anchura de experto 512. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas, apoyándose en un Quantile Balancing en línea de histograma de 1.000 bins.

El entrenamiento consumió exactamente 16.000.000.000 de objetivos de pérdida válidos en 24.415 pasos, con secuencias de 8.192 tokens, BF16 en los parámetros y FP32 en el estado de normalización y control del router. La receta usa Per-Head Muon para las matrices Q/K/V, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza consciente de GQA, decaimiento coseno y un 1% de calentamiento lineal. Los documentos empaquetados se aíslan de forma dura mediante atención THD de longitud variable de Transformer Engine. La inicialización es canónica por clave de nombre y forma con semilla base 20260914, y las cuatro variantes del experimento consumen el mismo calendario de mezcla inmutable en el mismo orden. No se aplicó RLHF, DPO ni ningún otro post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva a nivel de siguiente token, propia de un checkpoint preentrenado sin ajuste instructivo.
- Razonamiento y código: no se han evaluado ni documentado capacidades específicas en estas áreas.
- Soporte de tool calling / function calling: no disponible; no se ha entrenado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no sigue instrucciones de forma fiable.
- Capacidades multilingües: no documentadas; el tokenizador es el de K3 (vocabulario de 163.840), pero no se declaran idiomas.
- Capacidad especial: modo de razonamiento o visión no disponible; es un modelo exclusivamente de texto.
- Valor como artefacto de investigación: permite estudiar el efecto de la atención GQA frente a MHA y del mecanismo residual sobre un mismo corpus y una misma inicialización.

## Casos de uso

- Ablación de arquitectura controlada: comparar este control GQA con las variantes MHA y de mecanismo residual del mismo experimento, manteniendo fijos corpus, semilla, calendario de mezcla e inicialización, para aislar la contribución de la atención.
- Estudio de MoE a pequeña escala: analizar el comportamiento del enrutado (64 expertos enrutados, 2 compartidos, top-k 4) y del Quantile Balancing en línea con 1.000 bins sobre un modelo de menos de 1.000 millones de parámetros lógicos.
- Investigación sobre eficiencia de activación: con 303 millones de parámetros activos por token frente a 966 millones totales, sirve para medir el compromiso entre capacidad y coste de cómputo en un entorno de laboratorio.
- Reproducción de recetas de entrenamiento: los manifiestos JSON del repositorio incluyen revisiones congeladas de las fuentes, cuotas de tokens, hashes de calendario, configuración del optimizador y hashes del split de validación, lo que facilita replicar el pipeline.
- Desarrollo de infraestructura de evaluación: al ser un checkpoint intermedio sin evaluar, es útil para probar arneses de evaluación de NLL y perplejidad en desarrollo fijo y para validar diagnósticos de arquitectura.
- Docencia y divulgación técnica: un modelo de este tamaño y con código de carga autónomo (modeling_mini_k3.py, configuration_mini_k3.py, initialize_model.py, smoke_test.py) permite ilustrar el funcionamiento interno de un MoE con atención GQA sin infraestructura pesada.
- Base para experimentos de continuación de preentrenamiento: al publicarse el checkpoint final con estado del optimizador deliberadamente omitido, puede servir como punto de partida para estudios de post-entrenamiento, asumiendo que habría que reconstruir el optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que es un checkpoint intermedio de preentrenamiento que aún no ha sido evaluado en tareas downstream; solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las métricas JSONL de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 1,93 GB (966.297.344 parámetros × 2 bytes), a los que se suman activaciones, caché KV y el estado de control del router en FP32. En la práctica, el repositorio completo ocupa 15,8 GB, aunque la inferencia solo necesita el checkpoint.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM debería poder cargar los pesos en BF16; para lotes grandes o secuencias de 8.192 tokens conviene una A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en tarjetas de 8 GB requeriría cuantización, que no está publicada.
- Opciones de despliegue: el repositorio incluye código propio de PyTorch (modeling_mini_k3.py, configuration_mini_k3.py, initialize_model.py, smoke_test.py); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al tratarse de una arquitectura personalizada (Stable LatentMoE, atención THD) la integración en esos motores requeriría trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de las otras tres variantes del experimento (MHA y mecanismos residuales alternativos) en la información proporcionada, por lo que no es posible una comparación cuantitativa. A nivel estructural, la comparación más directa es con las otras variantes del mismo estudio, que comparten vocabulario, corpus, semilla e inicialización y difieren solo en la atención o el mecanismo residual.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Mini-K3-1H-llama-gqa-standard-v1 | 966.297.344 | 303.073.024 | 8.192 | no disponible | Checkpoint de investigación |
| Otras variantes MHA/GQA del mismo experimento | no disponible | no disponible | 8.192 (previsible) | no disponible | No disponibles en la información |
| Kimi-K3 completo | no disponible | no disponible | no disponible | no disponible | Referencia arquitectónica citada |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento puro, sin post-entrenamiento: no debe tratarse como asistente que sigue instrucciones.
- El propio autor advierte que las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas.
- No se han realizado evaluaciones downstream, por lo que no hay evidencia de calidad en tareas concretas.
- Los rankings de arquitectura obtenidos a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse al Kimi-K3 completo.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Los datasets de origen conservan sus propias licencias y términos; el repositorio no redistribuye su texto.
- El estado del optimizador se ha omitido deliberadamente, lo que dificulta reanudar el entrenamiento exactamente.
- No se declaran idiomas soportados ni se han publicado cuantizaciones, lo que limita el despliegue en hardware modesto.
- No es un modelo oficial de Meta Llama pese a la etiqueta llama-style-attention; es un control de investigación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-llama-gqa-standard-v1
- Repositorio del experimento (referenciado en la model card como "experiment repository"): no disponible como URL concreta en la información proporcionada
- Documentación incluida en el repositorio: ARCHITECTURE.md, VARIANT.md, modeling_mini_k3.py, configuration_mini_k3.py, initialize_model.py, smoke_test.py, manifiestos JSON de entrenamiento
- Métricas de entrenamiento: registros W&B y JSONL de la ejecución (URL no disponible)
