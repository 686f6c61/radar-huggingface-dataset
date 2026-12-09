# nkkbr/Mini-K3-1H-llama-gqa-block4-v1

## Resumen

Mini-K3-1H-llama-gqa-block4-v1 es un checkpoint de investigación de tipo pretraining-only publicado por el usuario nkkbr en Hugging Face. Forma parte de una ablación controlada de cuatro modelos que compara mecanismos de atención (MHA frente a GQA) y mecanismos residuales dentro del marco de un "Mini-K3", un proxy a pequeña escala inspirado en la arquitectura Kimi-K3. Este repositorio concreto es el control con atención Llama estándar: mantiene el mezclador de secuencias con Q/K/V/O sin sesgo y RoPE de cabeza completa, mientras conserva del diseño K3 el enrutador Stable LatentMoE, la primera capa densa SiTU-GLU, el tokenizador y el Quantile Balancing en línea.

El modelo es un transformer decoder de 13 capas con arquitectura mixture-of-experts: 966.352.640 parámetros lógicos totales y 303.128.320 parámetros activados por token. Usa 64 expertos enrutados más 2 compartidos con top-k 4, anchura oculta de 1024, 8 cabezas de consulta y 4 de clave/valor de 128 dimensiones cada una, y una longitud de secuencia de entrenamiento de 8.192 tokens. El checkpoint final corresponde a 16.000 millones de tokens objetivo de pérdida consumidos en 24.415 pasos de optimizador.

Su relevancia es metodológica, no de producto: sirve para aislar el efecto de decisiones arquitectónicas concretas (GQA frente a MHA, mecanismo residual Block-4) bajo inicialización determinista con semilla común y la misma secuencia de mezcla de datos. No es un modelo para uso en producción ni un asistente; el propio autor lo describe como un proxy pequeño de investigación sin post-entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 13 capas, atención GQA estándar sin sesgo, RoPE de cabeza completa, MoE con Stable LatentMoE |
| Parámetros totales | 966.352.640 |
| Parámetros activos | 303.128.320 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código de modelado propio (`modeling_mini_k3.py`, `configuration_mini_k3.py`) |

Otros datos técnicos relevantes: anchura oculta 1024; 8 cabezas Q / 4 cabezas KV / 128 de anchura de cabeza; 64 expertos enrutados y 2 compartidos con top-k 4; anchura oculta de experto enrutado 512; 1 capa densa antes del MoE; vocabulario 163.840 con BOS 163.584, EOS de generación 163.586 y PAD 163.839; theta de RoPE 10000.0; dtype BF16 con estado de normalización y control del enrutador en FP32; tamaño del repo 15,8 GB.

## Arquitectura y entrenamiento

El modelo es un decoder de 13 capas en el que los 13 mezcladores de secuencia usan atención Q/K/V/O ordinaria sin sesgo, sin compresión MLA y sin puerta de salida de atención, con RoPE de cabeza completa reiniciado en cada frontera de documento empaquetado. Sobre esa base se mantiene el Stable LatentMoE de K3: una primera capa densa SiTU-GLU seguida de capas MoE con 64 expertos enrutados y 2 compartidos, selección top-4 y anchura de experto enrutado de 512. El mecanismo residual es "Block-4 Attention Residuals", la variable que distingue esta variante dentro de la comparación. El enrutador selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas.

El entrenamiento consumió exactamente 16.000 millones de tokens objetivo de pérdida válidos en 24.415 pasos, con secuencias de 8.192 tokens. La receta incluye Per-Head Muon para las matrices Q/K/V, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza consciente de GQA, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1.000 bins. Los documentos empaquetados se aíslan de forma estricta mediante atención THD de longitud variable de Transformer Engine. No se realizó post-entrenamiento (ni RLHF ni DPO). Las cuatro ejecuciones de la comparación comparten inicialización determinista por nombre y forma con semilla base 20260914 y la misma secuencia inmutable de mezcla de datos, lo que permite comparaciones byte a byte de parámetros con nombre y forma idénticos.

## Capacidades

- Generación de texto autoregresiva a nivel de siguiente token, en modo pretraining puro.
- Modelado de lenguaje con contexto de hasta 8.192 tokens, con aislamiento estricto entre documentos empaquetados.
- Razonamiento de tipo MoE con 303 millones de parámetros activos por token sobre 966 millones lógicos.
- Capacidad multilingüe: no disponible (el tokenizador es el de K3, pero no se documentan idiomas).
- Tool calling / function calling: no soportado; no hay post-entrenamiento ni formato de instrucciones.
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Modo thinking, visión o audio: no disponible; el modelo es solo texto.
- Capacidad de servir como sujeto de ablación arquitectónica: es su función principal, permitiendo medir el efecto de GQA y del mecanismo residual Block-4 frente a las otras tres variantes del estudio.

## Casos de uso

- Ablación arquitectónica controlada: comparar este control GQA con las variantes MHA del mismo estudio usando la misma inicialización y mezcla de datos, para aislar el efecto de GQA en la pérdida de validación a 8K de contexto.
- Estudio del mecanismo residual Block-4: emparejar este checkpoint con la variante equivalente sin ese mecanismo para medir su contribución en un entorno de 16.000 millones de tokens.
- Investigación sobre enrutamiento MoE: analizar las estadísticas del enrutador (64 expertos, top-4, Quantile Balancing en línea) y su estabilidad durante el pretraining a pequeña escala.
- Reproducibilidad de recetas de entrenamiento: usar los manifiestos JSON del repositorio (revisiones de datasets, cuotas de tokens, hashes de schedule, configuración del optimizador) para replicar el pipeline con Muon y AdamW.
- Pruebas de infraestructura de entrenamiento: validar atención THD de longitud variable, QK-Clip por cabeza y Per-Head Muon en un modelo de menos de 1.000 millones de parámetros lógicos antes de escalar.
- Generación de texto de dominio general en experimentos: completar texto con el checkpoint para inspección cualitativa de salidas, asumiendo que no sigue instrucciones y que puede repetir o alucinar.
- Base para fine-tuning exploratorio: partir de los pesos BF16 para adaptaciones supervisadas en tareas concretas, dado que el checkpoint no incluye post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el checkpoint es intermedio, que no ha sido evaluado en tareas downstream y que la NLL y la perplejidad de desarrollo fijo se registran en W&B y en las métricas JSONL de la ejecución, sin cifras publicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,9 GB solo para pesos (966 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV para 8.192 tokens.
- VRAM estimada en FP32: aproximadamente 3,9 GB para pesos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090) en BF16, con margen amplio para contexto completo.
- GPU recomendadas para entrenamiento o experimentación a mayor escala: A100 40/80 GB, H100, o GPUs de consumo con suficiente memoria para lotes pequeños; el modelo usa Transformer Engine para atención THD.
- Opciones de despliegue: el repositorio incluye código propio de modelado (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) sobre PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF, la cuantización no está disponible de serie.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-llama-gqa-block4-v1 | 966 M | 303 M | 8.192 | no disponible | Hugging Face, 31 descargas |
| Variantes MHA del mismo estudio (Mini-K3-1H) | no disponible en detalle | no disponible | 8.192 | no disponible | mismo autor, comparación controlada |
| Kimi-K3 (modelo completo de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

La comparación más directa es con las otras tres ejecuciones del mismo estudio de ablación, que comparten tokenizador, mezcla de datos, inicialización y receta de optimizador. Frente a modelos de propósito general de tamaño similar, la diferencia clave es que este checkpoint no tiene post-entrenamiento ni evaluación downstream publicada, por lo que no es comparable en calidad de tarea.

## Limitaciones y advertencias

- Es un checkpoint intermedio de pretraining: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; no hay evidencia publicada de calidad más allá de NLL y perplejidad de desarrollo.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte el propio autor.
- Los rankings de arquitectura a esta escala y con 8K de longitud de entrenamiento necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del repositorio y de los datasets de origen, que conservan sus propias licencias.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Contexto limitado a 8.192 tokens.
- No se publica el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el checkpoint.
- El estado del enrutador y de normalización se conserva en FP32, lo que exige cargar el modelo con el código incluido y no solo con un loader genérico de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-llama-gqa-block4-v1
- Repositorio de la experimentación (referenciado en la model card como "experiment repository"): no disponible como URL concreta en la información proporcionada
- Manifiestos JSON de datasets, schedule y optimizador: incluidos en el repositorio de Hugging Face
- Documentación de arquitectura y variante: `ARCHITECTURE.md` y `VARIANT.md` dentro del repositorio
- Métricas de entrenamiento: W&B y ficheros JSONL de la ejecución, referenciados sin URL concreta
