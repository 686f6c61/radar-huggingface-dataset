# nkkbr/Mini-K3-1H-attnres-full-sublayer-v1_D

## Resumen

Mini-K3-1H-attnres-full-sublayer-v1_D es un checkpoint de investigación de 1.016.780.524 parámetros lógicos (353.556.204 activos por token) publicado por el usuario nkkbr en Hugging Face. Forma parte de un estudio controlado de ablación arquitectónica sobre "Attention Residuals" (AttnRes), una variante del mecanismo residual en el que cada salida de atención y de FFN se combina mediante atención completa en lugar de sumas residuales convencionales. El modelo se presenta como un proxy a pequeña escala de la arquitectura Kimi-K3, con mezcla de capas KDA (Kimi Delta Attention, atención lineal con convolución causal y decaimiento por cabeza) y Gated MLA (Multi-head Latent Attention con modo posicional NoPE).

Se trata de un checkpoint de preentrenamiento puro, entrenado sobre exactamente 16.000.000.000 tokens objetivo con longitud de secuencia de 8.192 y sin ningún post-entrenamiento (ni SFT ni RLHF/DPO). No es un asistente: no sigue instrucciones y no ha sido evaluado en tareas downstream. Su relevancia es metodológica: permite comparar, bajo inicialización canónica idéntica (semilla base 20260914) y el mismo schedule de datos congelado, el efecto de distintas granularidades del mecanismo residual (PreNorm estándar, tres granularidades de bloque y AttnRes a nivel de subcapa completa) frente al baseline Block-4 publicado por separado como `nkkbr/Mini-K3-1H-v2`.

El interés práctico para desarrolladores e investigadores es acotado pero específico: sirve para estudiar el comportamiento de arquitecturas híbridas lineal/MLA con MoE de grano fino a escala de 1B parámetros lógicos, y para validar hipótesis de diseño antes de extrapolarlas a modelos Kimi-K3 completos. La model card advierte explícitamente de que los rankings arquitectónicos a esta escala y con 8K de longitud de entrenamiento necesitan confirmación antes de extrapolarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer híbrido: 13 capas (9 KDA + 4 Gated MLA), MoE con 64 expertos enrutados + 2 compartidos, top-k 4, mecanismo residual AttnRes a nivel de subcapa completa |
| Parámetros totales | 1.016.780.524 (lógicos) |
| Parámetros activos | 353.556.204 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (solo se publican pesos BF16 con estado de control en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con código propio `modeling_mini_k3.py` y `configuration_mini_k3.py` |

Detalles adicionales de arquitectura:

| Parámetro | Valor |
|---|---|
| Capas decoder | 13 (índices KDA: 1, 2, 3, 5, 6, 7, 9, 10, 11; índices Gated MLA: 4, 8, 12, 13) |
| Hidden width / cabezas de atención / ancho de cabeza KDA | 1024 / 12 / 128 |
| Kernel de convolución causal depthwise en KDA | 4 |
| Grupos de decaimiento por cabeza en KDA | 128 (contiguos) |
| Modo posicional MLA | NoPE; output gate activado |
| Capas densas antes de MoE | 1 |
| Expertos enrutados / compartidos / top-k | 64 / 2 / 4 |
| Ancho oculto de experto enrutado | 512 |
| Mecanismo residual | atención completa sobre salidas individuales de atención y FFN |
| Modo residual / capas por bloque | full_sublayer / None |
| Vocabulario / BOS / EOS de generación / PAD | 163840 / 163584 / 163586 / 163839 |
| Revisión del checkpoint | `checkpoint-tokens-016000000000-final` |
| Tokens consumidos | 16.000.000.000 |
| Pasos de optimizador | 24.415 |
| Estado del optimizador | no publicado deliberadamente |

## Arquitectura y entrenamiento

La arquitectura es un decoder de 13 capas que alterna dos tipos de atención: nueve capas KDA (atención lineal con estado recurrente, convolución causal depthwise de kernel 4 y 128 grupos de decaimiento contiguos por cabeza) y cuatro capas Gated MLA con modo posicional NoPE y puerta de salida. La primera capa es densa y las restantes usan mezcla de expertos con 64 expertos enrutados de ancho 512, 2 expertos compartidos y top-k 4. La innovación central de esta variante es el mecanismo residual: en lugar de sumas residuales convencionales por bloque, se aplica atención completa sobre las salidas individuales de cada subcapa de atención y de cada FFN (modo `full_sublayer`). El único cambio arquitectónico respecto al baseline Block-4 es precisamente ese mecanismo de residual en profundidad.

El entrenamiento usa Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1.000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia el estado recurrente y el historial de convolución corta Q/K/V en cada frontera de segmento. La inicialización es canónica por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos con el mismo nombre semántico y forma arrancan byte a byte idénticos entre ejecuciones. No se realizó post-entrenamiento de ningún tipo.

## Capacidades

- Generación de texto autoregresiva a nivel de token, en modo preentrenamiento puro (continuación de texto, no diálogo).
- Modelado de lenguaje con vocabulario de 163.840 entradas, incluyendo tokens especiales BOS, EOS de generación y PAD definidos.
- Razonamiento y conocimiento factual: no verificados; el modelo no ha sido evaluado en tareas downstream según la model card.
- Código y matemáticas: no evaluados ni documentados.
- Tool calling / function calling: no soportado (sin post-entrenamiento ni formato de instrucciones).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; la composición idiomática del dataset no se detalla en la información disponible.
- Capacidades especiales: atención lineal KDA con estado recurrente y contexto de 8K; no hay modo thinking, visión ni audio.
- No es un modelo instructivo: no debe tratarse como asistente.

## Casos de uso

- Investigación en ablación arquitectónica: comparar esta variante `full_sublayer` con el baseline Block-4 (`nkkbr/Mini-K3-1H-v2`) y con las otras granularidades de AttnRes bajo condiciones controladas de inicialización y schedule de datos, midiendo NLL y perplejidad en el split de desarrollo fijo.
- Estudio de mecanismos residuales en profundidad: analizar cómo la atención completa sobre salidas de subcapa afecta a la propagación de gradiente y a la estabilidad del entrenamiento en modelos híbridos lineal/MLA de 1B parámetros.
- Validación de recetas de entrenamiento MoE: el modelo incorpora Quantile Balancing en línea, router con puntuaciones sesgadas/no sesgadas y QK-Clip por cabeza, por lo que sirve para reproducir y depurar estas técnicas a escala pequeña antes de aplicarlas a modelos mayores.
- Prototipado de atención lineal KDA: las nueve capas KDA con estado recurrente y reinicio en fronteras de documento permiten estudiar el comportamiento de la memoria recurrente y el aislamiento de documentos en secuencias empaquetadas de 8K.
- Base para experimentos de continuación de preentrenamiento: al publicarse pesos BF16 con código standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`), se puede cargar localmente con `initialize_model.py` y `smoke_test.py` y continuar el entrenamiento con recetas propias.
- Referencia para reproducibilidad: los manifiestos JSON del repositorio incluyen revisiones exactas de las fuentes, cuotas de tokens, hashes de schedule, configuración del optimizador y hashes del split de validación, lo que permite auditar y replicar el experimento.
- Generación de texto libre con fines de diagnóstico: útil para inspeccionar cualitativamente la fluidez y los modos de fallo de un checkpoint intermedio, no para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento, en W&B y en las métricas JSONL de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 2,03 GB (1.016.780.524 parámetros × 2 bytes), más overhead de activaciones, estado KV y estado recurrente KDA; el repositorio completo ocupa 16,7 GB, por lo que conviene descargar solo `model.safetensors` y los ficheros de configuración.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería poder alojar los pesos en BF16 o FP16; para lotes mayores y secuencias de 8K se recomienda 24 GB o más (RTX 3090/4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090 y equivalentes, siempre que se use el código de modelado propio del repositorio.
- Opciones de despliegue: el modelo usa una implementación standalone (`modeling_mini_k3.py` + `configuration_mini_k3.py`) y no se declara compatible con vLLM, llama.cpp, Ollama ni TGI; no hay pesos GGUF publicados. La carga debe hacerse con PyTorch y los scripts `initialize_model.py` y `smoke_test.py` incluidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-attnres-full-sublayer-v1_D (este) | 1.016.780.524 / 353.556.204 | 8.192 | Híbrido KDA + Gated MLA, MoE 64+2, AttnRes full_sublayer | no disponible | Hugging Face, 30 descargas |
| nkkbr/Mini-K3-1H-v2 (baseline Block-4) | mismo orden de magnitud (no confirmado en la información disponible) | 8.192 (según receta del estudio) | Híbrido KDA + Gated MLA, MoE, residual Block-4 | no disponible | Hugging Face, publicado por el mismo autor |
| Otras variantes AttnRes del estudio (tres granularidades de bloque) | no disponible | 8.192 | Híbrido KDA + Gated MLA, MoE, AttnRes por bloque | no disponible | Referenciadas en la model card; identificadores no disponibles |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento intermedio: no ha recibido SFT, RLHF ni DPO; no sigue instrucciones y no debe desplegarse como asistente.
- Sin evaluación downstream: no hay resultados de MMLU, HumanEval, GSM8K ni similares; el rendimiento real en tareas es desconocido.
- Riesgo de alucinación y salidas inseguras: la model card advierte de que las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas.
- Sesgos: la composición del dataset de entrenamiento no se detalla y las fuentes conservan sus propias licencias y términos; no se redistribuye texto de los datasets.
- Extrapolación limitada: los rankings arquitectónicos obtenidos a escala de 1B parámetros y con 8K de longitud de entrenamiento necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas no documentados: no hay información sobre cobertura lingüística ni calidad por idioma.
- Compatibilidad de despliegue restringida: requiere el código de modelado propio del repositorio; no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI, ni pesos cuantizados GGUF.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde el checkpoint.
- Contexto efectivo de 8.192 tokens: no se documenta extensión de contexto más allá de la longitud de entrenamiento.
- Fecha de creación declarada en 2026-09-21: verificar la coherencia temporal de los artefactos antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attnres-full-sublayer-v1_D
- Baseline Block-4 del mismo autor: https://huggingface.co/nkkbr/Mini-K3-1H-v2
- Repositorio del experimento (referenciado en la model card como "experiment repository"): no disponible como URL concreta en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
