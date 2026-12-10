# nkkbr/Mini-K3-1H-decay-g64-v2_B

## Resumen

Mini-K3-1H-decay-g64-v2_B es un checkpoint de preentrenamiento de aproximadamente mil millones de parámetros lógicos publicado por el usuario nkkbr en Hugging Face. Forma parte de una comparación controlada de 20 arquitecturas que reproducen a pequeña escala los componentes del modelo Kimi-K3: operadores KDA (atención lineal con decaimiento) y Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. El objetivo es estudiar cómo variaciones arquitectónicas concretas afectan al entrenamiento antes de extrapolar conclusiones al modelo completo.

Esta variante concreta emplea 64 grupos de decaimiento contiguos por cabeza en las capas KDA, una granularidad distinta a la del baseline. El modelo se entrenó desde cero con 16.000 millones de tokens objetivo, secuencias de 8.192 tokens y sin post-entrenamiento, por lo que es un artefacto de investigación y no un asistente listo para uso. Su relevancia es metodológica: permite aislar el efecto de un hiperparámetro arquitectónico con inicialización, orden de datos y receta de optimizador idénticos al resto de la familia.

La arquitectura combina 13 capas decodificadoras (9 KDA y 4 Gated MLA) con 64 expertos enrutados más 2 compartidos, top-4 y 352 millones de parámetros activados por token. El checkpoint final corresponde a la etiqueta `checkpoint-tokens-016000000000-final` y se distribuye con código de modelado autónomo en safetensors BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador híbrido: 9 capas KDA (atención lineal) + 4 capas Gated MLA con NoPE, Attention Residuals por bloques de 4, MoE con 64 expertos enrutados y 2 compartidos |
| Parámetros totales | 1.015.888.876 |
| Parámetros activos | 352.664.556 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `modeling_mini_k3.py` y `configuration_mini_k3.py` |
| Ancho oculto / cabezas / ancho de cabeza KDA | 1024 / 12 / 128 |
| Kernel de convolución causal KDA | 4 |
| Grupos de decaimiento por cabeza | 64 (contiguos) |
| Expertos enrutados / compartidos / top-k | 64 / 2 / 4 |
| Ancho oculto de experto enrutado | 512 |
| Capas densas antes del MoE | 1 |
| Vocabulario / BOS / EOS de generación / PAD | 163840 / 163584 / 163586 / 163839 |
| Precisión | BF16 en pesos; estado de decaimiento KDA, convolución, normalización y router en FP32 |
| Tamaño del repositorio | 16,7 GB |

## Arquitectura y entrenamiento

El modelo es un decodificador de 13 capas que alterna dos mecanismos de atención: nueve capas KDA, una atención lineal con convolución causal depthwise de kernel 4 y 64 grupos de decaimiento contiguos por cabeza, y cuatro capas Gated MLA sin codificación posicional (NoPE) con puerta de salida. Las capas KDA mantienen estado recurrente, mientras que las MLA usan una máscara causal bloqueada por documento; en ambos casos el estado y el historial de convolución Q/K/V se reinician en cada frontera de segmento, de modo que los documentos empaquetados quedan aislados. Sobre esta columna vertebral se aplica un MoE con 64 expertos enrutados de ancho 512, 2 expertos compartidos y top-4, precedido por una única capa densa. Los bloques de Attention Residuals agrupan cuatro capas.

El entrenamiento consumió exactamente 16.000 millones de tokens objetivo válidos en 24.415 pasos de optimizador con secuencias de 8.192 tokens. La receta usa Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0,1, QK-Clip por cabeza, decaimiento coseno, 1 % de warmup lineal y Quantile Balancing en línea con histogramas de 1.000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. No hubo RLHF, DPO ni ninguna fase de post-entrenamiento. La inicialización es canónica por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre arquitecturas arrancan byte a byte idénticos; esta ejecución se reinició desde cero tras un fallo de serialización del `dt_bias` en el layout portátil, conservando orden de datos, semilla y receta.

## Capacidades

- Generación de texto autoregresiva a nivel de token; es un checkpoint de preentrenamiento sin ajuste instructivo.
- Modelado de lenguaje y estimación de verosimilitud (NLL, perplejidad) sobre texto plano.
- Razonamiento y conocimiento factual limitados por escala y por ausencia de post-entrenamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües no documentadas; el vocabulario de 163.840 entradas sugiere cobertura amplia, pero no se especifica qué idiomas.
- Sin visión, audio ni modo de razonamiento explícito (thinking mode).
- Utilidad principal como banco de pruebas de arquitectura: comparación de variantes KDA/MLA, granularidad de decaimiento y codificación posicional bajo condiciones controladas.

## Casos de uso

- Ablación arquitectónica controlada: comparar esta variante de 64 grupos de decaimiento contra las otras 19 ejecuciones de la familia usando las mismas semillas, orden de datos y optimizador, para medir el efecto aislado de la granularidad de decaimiento en la NLL de desarrollo.
- Investigación sobre atención lineal: analizar cómo el decaimiento por grupos contiguos afecta a la capacidad de retención de contexto en las capas KDA frente a las capas MLA con NoPE.
- Estudio de MoE a pequeña escala: examinar el comportamiento del router con Quantile Balancing y 64 expertos enrutados, incluida la distribución de carga y el colapso de expertos, en un modelo que cabe en una sola GPU.
- Reproducción de recetas de entrenamiento: el repositorio incluye manifiestos JSON con revisiones de datasets, cuotas de tokens, hashes de schedule y configuración del optimizador, lo que permite replicar el pipeline con las mismas condiciones.
- Evaluación de inicialización y serialización: sirve como caso documentado de recuperación tras un fallo de layout de checkpoint, útil para quien diseñe formatos portátiles de pesos.
- Generación de texto de dominio general para experimentos de perplejidad: calcular NLL sobre corpus de validación con la longitud de contexto nativa de 8.192 tokens.
- Base para post-entrenamiento experimental: al ser un checkpoint base de 1B con 352M parámetros activos, puede servir de punto de partida para SFT o DPO a bajo coste computacional en estudios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo durante el entrenamiento, en W&B y en las métricas JSONL de la ejecución. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,0 GB solo para pesos (1.015.888.876 parámetros × 2 bytes), más estado KV/lineal, activaciones y overhead del runtime; en la práctica, entre 3 y 5 GB según longitud de secuencia y batch.
- En FP32 los pesos ocuparían unos 4,1 GB; no se publican variantes cuantizadas, por lo que no hay cifras de VRAM para INT8 o INT4.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090; también en GPUs de datacenter como A100, H100, L40S o A10G.
- El repositorio pesa 16,7 GB, muy por encima de los pesos en BF16, lo que sugiere que incluye artefactos adicionales (manifiestos, código, posibles estados o checkpoints auxiliares); conviene revisar los archivos antes de descargar.
- Opciones de despliegue: el paquete incluye `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py` para uso con PyTorch estándar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura híbrida KDA/MLA probablemente requiera implementación propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g64-v2_B | 1.016 M | 353 M | 8.192 | no disponible | Hugging Face, 17 descargas |
| Otras variantes Mini-K3-1H v2 (misma familia, 20 ejecuciones) | ~1.016 M | ~353 M | 8.192 | no disponible | Repositorios del mismo autor |
| Kimi-K3 (modelo de referencia a gran escala) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Alternativas open source de ~1B densos (p. ej. familias Llama, Qwen o Gemma de tamaño similar) | ~1.000 M | densos | variable | licencias permisivas habituales | amplia disponibilidad |

La comparación cuantitativa con modelos de producción no es posible: no hay benchmarks publicados para este checkpoint y no se dispone de datos de Kimi-K3 en la información proporcionada. La comparación más significativa es interna, contra las otras 19 arquitecturas de la misma comparación controlada, que comparten inicialización, orden de datos y receta.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni similares.
- Riesgo alto de alucinación, repetición, sesgo y contenido inseguro, tal como advierte el propio autor.
- Los rankings arquitectónicos a esta escala y con longitud de entrenamiento de 8.192 tokens requieren confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede asumir permiso para uso comercial; hay que contactar con el autor o consultar los términos del repositorio.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto; cualquier reentrenamiento debe respetar esos términos.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde el checkpoint.
- La recuperación tras el fallo de `dt_bias` se resolvió cambiando solo la serialización portátil, pero conviene verificar los hashes de código y manifiesto incluidos antes de confiar en la comparabilidad.
- La arquitectura híbrida requiere código propio; no hay garantía de soporte en runtimes de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g64-v2_B
