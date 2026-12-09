# nkkbr/Mini-K3-1H-decay-g1-v2_B

## Resumen

Mini-K3-1H-decay-g1-v2_B es un checkpoint de preentrenamiento de aproximadamente mil millones de parámetros lógicos desarrollado por el usuario nkkbr como parte de un estudio controlado de ablación de arquitecturas. El modelo reproduce a pequeña escala los componentes de la familia Kimi-K3: operadores KDA (atención lineal con decaimiento por grupos) y Gated MLA, bloques de Attention Residuals, enrutamiento Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. Su propósito no es el uso en producción, sino servir de proxy de investigación para comparar variantes arquitectónicas bajo condiciones de entrenamiento idénticas.

Este repositorio concreto corresponde a la variante con un solo grupo de decaimiento contiguo por cabeza en KDA ("decay-g1") y fue recuperado tras un fallo en el arranque original: la discrepancia entre el diseño de `dt_bias` del entrenamiento y el del checkpoint portátil obligó a reiniciar desde cero tokens manteniendo la misma ordenación de datos, semilla, arquitectura y receta de optimizador. Únicamente cambió la serialización portátil.

El checkpoint final acumula 16.000 millones de tokens objetivo válidos con longitud de secuencia de 8192, 24.415 pasos de optimizador y pesos en BF16 (con estado de decaimiento KDA, convolución, normalización y router en FP32). No ha recibido post-entrenamiento ni evaluación en tareas downstream, por lo que debe tratarse exclusivamente como material de investigación arquitectónica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 13 capas (9 KDA + 4 Gated MLA), MoE con expertos enrutados y compartidos, Attention Residuals |
| Parámetros totales | 1.015.011.160 |
| Parámetros activos | 351.786.840 por token |
| Longitud de contexto | 8192 (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (solo pesos BF16 publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) con código de modelado propio (`modeling_mini_k3.py`, `configuration_mini_k3.py`) |

## Arquitectura y entrenamiento

El modelo es un decoder de 13 capas que alterna dos tipos de atención: 9 capas KDA (Kimi Delta Attention, atención lineal con convolución depthwise causal de kernel 4 y decaimiento por grupos; en esta variante, un único grupo contiguo por cabeza) en los índices [1, 2, 3, 5, 6, 7, 9, 10, 11], y 4 capas Gated MLA en los índices [4, 8, 12, 13] con modo posicional NoPE y puerta de salida activada. La anchura oculta es 1024, con 12 cabezas de atención y anchura de cabeza KDA de 128. La primera capa es densa; a partir de ahí, el bloque MoE emplea 64 expertos enrutados, 2 compartidos y top-k 4, con anchura oculta de experto de 512. Los bloques de Attention Residuals operan con tamaño 4. El vocabulario es de 163.840 tokens (BOS 163.584, EOS de generación 163.586, PAD 163.839).

El entrenamiento consumió 16.000 millones de tokens válidos en 24.415 pasos con secuencias de 8192, usando Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia estado recurrente e historial de convolución corta Q/K/V en cada frontera de segmento. La inicialización es determinista por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre arquitecturas del estudio arrancan byte a byte idénticos. No se aplicó post-entrenamiento (ni RLHF ni DPO).

## Capacidades

- Generación de texto autoregresiva como modelo base preentrenado, sin ajuste instructivo.
- Razonamiento de siguiente token sobre contexto de hasta 8192 tokens.
- Procesamiento de documentos largos con aislamiento estricto entre documentos durante el entrenamiento.
- Capacidades multilingües: no disponibles (no se documenta la composición lingüística del corpus).
- Tool calling / function calling: no soportado de forma nativa (no hay post-entrenamiento).
- Uso como agente o razonamiento multi-paso: no soportado sin ajuste adicional.
- Modo thinking, visión o audio: no disponibles.
- Uso previsto como banco de pruebas de arquitectura: comparación controlada de operadores KDA/MLA, granularidad de decaimiento, longitud de convolución y codificación posicional.

## Casos de uso

- Investigación en arquitecturas híbridas de atención: el checkpoint permite reproducir y analizar el comportamiento de la mezcla KDA/MLA a escala de mil millones de parámetros, comparando la pérdida de validación con las otras 19 variantes del estudio bajo datos y semilla idénticos.
- Ablación de granularidad de decaimiento en atención lineal: al fijar un solo grupo de decaimiento contiguo por cabeza, sirve como referencia para medir el efecto de aumentar el número de grupos en KDA sobre la perplejidad y la estabilidad del entrenamiento.
- Estudio de enrutamiento MoE: con 64 expertos enrutados, 2 compartidos y top-k 4, permite instrumentar la distribución de carga entre expertos y validar el efecto de Quantile Balancing en un régimen de 16.000 millones de tokens.
- Validación de recetas de optimizador: la combinación de Muon por cabeza, AdamW de respaldo y QK-Clip puede reproducirse y compararse contra recetas alternativas usando los manifiestos JSON incluidos.
- Análisis de serialización y portabilidad de checkpoints: el incidente de `dt_bias` documentado en la model card convierte este repositorio en un caso de estudio sobre layouts de checkpoint portátiles y su verificación mediante hashes de código y manifiesto.
- Pruebas de infraestructura de entrenamiento a pequeña escala: con 8192 tokens de secuencia y aproximadamente 352 millones de parámetros activos por token, es adecuado para validar pipelines de datos empaquetados, máscaras bloqueadas por documento y reinicio de estado recurrente antes de escalar a Kimi-K3 completo.
- Generación de texto exploratoria: puede emplearse para inspeccionar cualitativamente la fluidez y coherencia del modelo base, siempre sin expectativas de seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las métricas JSONL de la ejecución. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (1,015 mil millones de parámetros × 2 bytes), más estado de caché KDA, historial de convolución corta y overhead del runtime; en la práctica, entre 3 y 6 GB según longitud de contexto y lote.
- Al no publicarse pesos cuantizados, no hay estimaciones oficiales para FP8, INT8 o INT4; una cuantización a 8 bits reduciría los pesos a aproximadamente 1 GB y a 4 bits a unos 0,5 GB, pero requeriría conversión propia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto corto; A100, H100 o RTX 4090 son holgadas para este tamaño. Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: el repositorio incluye código propio (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) pensado para PyTorch local; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida KDA/MLA probablemente requiera implementaciones personalizadas en esos motores.
- Latencia y throughput estimados: no disponibles. Los parámetros activos por token (351,8 millones) sugieren un coste computacional por token inferior al de un modelo denso de mil millones, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g1-v2_B | 1.015 M | 351,8 M | 8192 | no disponible | Hugging Face (25 descargas) |
| Kimi-K3 (referencia a escala completa) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| Otras variantes del estudio de 20 arquitecturas de nkkbr | ~1.000 M (por diseño) | no disponible | 8192 | no disponible | no verificadas en la información |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables externos en la información proporcionada; la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones, no tiene modo conversacional ni alineación; no debe tratarse como asistente.
- No evaluado en tareas downstream: no existen métricas de MMLU, HumanEval, GSM8K ni similares; cualquier afirmación de calidad es especulativa.
- Riesgo alto de alucinación, repetición, sesgo y contenido inseguro, tal como advierte la propia model card.
- Licencia no disponible: no se puede asumir permiso para uso comercial; los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- Idiomas soportados no documentados: se desconoce la cobertura lingüística real del corpus de entrenamiento.
- Contexto limitado a 8192 tokens de entrenamiento; no se garantiza extrapolación a ventanas mayores.
- Escala reducida: las conclusiones sobre rankings de arquitectura a mil millones de parámetros y 8K de longitud necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- El checkpoint es una recuperación tras un fallo de serialización de `dt_bias`; aunque se reinició con la misma semilla y orden de datos, conviene verificar los hashes de código y manifiesto incluidos antes de usarlo en comparaciones.
- No hay pesos cuantizados oficiales ni integración documentada con motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g1-v2_B
- Repositorio del experimento (referenciado en la model card como "experiment repository"): no disponible
- Paper de Kimi-K3: no disponible en la información proporcionada
- Documentación de arquitectura incluida en el repo: `ARCHITECTURE.md`, `ARCHITECTURE_PACKAGE_README.md`, `VARIANT.md` (cuando esté presente)
- Scripts de uso local incluidos: `initialize_model.py`, `smoke_test.py`
- Métricas de entrenamiento: registros W&B y JSONL de la ejecución (enlaces no disponibles)
