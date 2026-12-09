# nkkbr/Mini-K3-1H-llama-mha-block4-v1

## Resumen

Mini-K3-1H-llama-mha-block4-v1 es un checkpoint de investigación de tipo text-only desarrollado por el usuario nkkbr dentro de una ablación arquitectónica controlada de cuatro modelos sobre la arquitectura Kimi-K3. El objetivo del experimento es comparar mecanismos de atención (MHA frente a GQA) y mecanismos residuales, manteniendo constantes el resto de componentes de K3: el enrutador Stable LatentMoE, la primera capa densa SiTU-GLU, el tokenizador y el esquema de Quantile Balancing en línea. Este repositorio concreto es el control con atención Llama estándar (MHA sin sesgo) y residuales Block-4 Attention Residuals.

El modelo es un transformer decoder de 13 capas con mezcla de expertos, 979.984.128 parámetros lógicos y 316.759.808 parámetros activados por token. El checkpoint final ha consumido exactamente 16.000.000.000 tokens objetivo de pérdida válidos, con longitud de secuencia de 8.192 y 24.415 pasos de optimizador. Los pesos están en BF16, con estado de normalización y control del enrutador en FP32.

Su relevancia es metodológica más que de producto: se trata de un proxy pequeño y reproducible para estudiar cómo afectan las decisiones de atención y residuales al entrenamiento de un MoE al estilo Kimi-K3 antes de extrapolar conclusiones a escala completa. No ha recibido post-entrenamiento ni evaluación en tareas downstream, por lo que no debe emplearse como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con Mixture-of-Experts, atención MHA estándar sin sesgo y residuales Block-4 Attention Residuals |
| Parametros totales | 979.984.128 (lógicos) |
| Parametros activos | 316.759.808 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con código de modelado propio (`modeling_mini_k3.py`, `configuration_mini_k3.py`) |

Otros datos técnicos: 13 capas decoder, anchura oculta 1.024, 8 cabezas Q, 8 cabezas KV, anchura de cabeza 128, RoPE de cabeza completa con theta 10.000, 1 capa densa antes del MoE, 64 expertos enrutados, 2 expertos compartidos, top-k 4, anchura oculta de experto enrutado 512, vocabulario 163.840.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 13 capas en el que todos los mezcladores de secuencia usan atención Q/K/V/O ordinaria sin sesgo, con RoPE aplicado a cabeza completa y sin compresión MLA ni puerta de salida de atención. La posición se reinicia a cero en cada frontera de documento empaquetado, y los documentos se aíslan mediante atención de longitud variable THD de Transformer Engine. El bloque MoE conserva el Stable LatentMoE de K3 con 64 expertos enrutados, 2 compartidos y top-k 4, precedido por una única capa densa SiTU-GLU. El enrutador selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas, usando Quantile Balancing en línea con histograma de 1.000 bins.

El entrenamiento consumió 16.000.000.000 tokens objetivo válidos en 24.415 pasos, con secuencias de 8.192 y sin post-entrenamiento (ni RLHF ni DPO). Se usó Per-Head Muon para las matrices Q/K/V, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza consciente de GQA, decaimiento coseno y un 1% de warmup lineal. La inicialización está indexada por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre las cuatro variantes del estudio arrancan byte a byte idénticos y todos los runs consumen la misma secuencia de mezcla inmutable. Los manifiestos JSON del repositorio recogen revisiones de fuentes, cuotas de tokens, hashes de schedule y splits de validación.

## Capacidades

- Generación de texto autoregresiva a nivel de token, como checkpoint de preentrenamiento puro.
- Modelado de lenguaje con ventana de 8.192 tokens y empaquetado de documentos con aislamiento estricto.
- Razonamiento y conocimiento factual no verificados: al no haber evaluación downstream, no hay evidencia publicada de rendimiento en MMLU, GSM8K ni similares.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el tokenizador es el de K3 con vocabulario de 163.840 entradas, pero no se declaran idiomas.
- Sin visión, audio ni modo thinking.
- Uso previsto como control experimental para ablaciones de atención y residuales, no como asistente.

## Casos de uso

- Ablación arquitectónica controlada: sirve como rama MHA del estudio de cuatro modelos; comparando su NLL de desarrollo con las variantes GQA y con otros mecanismos residuales se aísla el efecto de la atención sobre la curva de pérdida a 16.000 millones de tokens.
- Estudio de mecanismos residuales: al mantener fijos tokenizador, MoE y schedule, permite medir el impacto de Block-4 Attention Residuals frente a alternativas con inicialización idéntica por nombre y forma.
- Reproducción de recetas de entrenamiento MoE: los manifiestos JSON y el código de modelado permiten reentrenar o auditar la configuración de Muon, QK-Clip y Quantile Balancing en un entorno de ~1.000 millones de parámetros.
- Investigación sobre enrutamiento de expertos: con 64 expertos enrutados y top-k 4, es un banco de pruebas económico para analizar equilibrio de carga y estabilidad del router con puntuaciones sigmoideas.
- Validación de infraestructura de entrenamiento: la atención THD de longitud variable y el reinicio de RoPE por documento son un caso de prueba para pipelines de datos empaquetados y kernels de atención.
- Docencia y experimentación académica: su tamaño permite ejecutar inferencia y ajustes finos en hardware de una sola GPU, algo inviable con Kimi-K3 completo.
- Pruebas de arranque en frío de tooling: `initialize_model.py` y `smoke_test.py` permiten verificar que un stack de carga (PyTorch, safetensors, Transformer Engine) funciona antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento, en W&B y en las métricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (979.984.128 parámetros × 2 bytes), más activaciones y caché KV; con 13 capas, 8 cabezas KV de 128 dimensiones y 8.192 tokens de contexto, la caché KV ronda 1,7 GB en BF16 para una secuencia completa.
- VRAM estimada en FP32: unos 3,9 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB para inferencia en BF16 con contexto moderado; A100, H100 o L40S para entrenamiento y para lotes grandes con contexto completo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs de 16 GB o más, siempre que se use el código de modelado incluido y no se requiera contexto máximo con lotes grandes.
- Opciones de despliegue: el repositorio está pensado para PyTorch con `modeling_mini_k3.py` y `configuration_mini_k3.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF la ruta de llama.cpp no está disponible sin conversión propia.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Mini-K3-1H-llama-mha-block4-v1 | 979.984.128 | 316.759.808 | 8.192 | no disponible | Checkpoint de investigación, sin evaluación downstream |
| Otras variantes del mismo estudio MHA/GQA por residuales (nkkbr) | no disponible | no disponible | 8.192 (misma receta) | no disponible | Comparables directas por inicialización y schedule compartidos |
| Kimi-K3 completo | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible | Modelo de referencia del que este es un proxy pequeño |

No se dispone de datos de benchmarks ni de especificaciones de las alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; no hay evidencia de calidad en razonamiento, código o matemáticas.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte el propio autor.
- Los rankings de arquitectura a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye sus textos; el uso derivado queda sujeto a esos términos.
- El estado del optimizador no se publica deliberadamente, lo que limita reanudar el entrenamiento exactamente desde el checkpoint.
- No se declaran idiomas soportados ni sesgos conocidos específicos.
- El repositorio ocupa 16,1 GB, muy por encima de los ~2 GB de pesos en BF16, por lo que la descarga incluye artefactos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-llama-mha-block4-v1
- Repositorio del experimento y diagnósticos planificados: no disponible en la información proporcionada
- Paper o blog del estudio de ablación: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
