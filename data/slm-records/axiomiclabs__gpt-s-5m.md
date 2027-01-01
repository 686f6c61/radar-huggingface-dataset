# SLM-Records/AxiomicLabs__GPT-S-5M

## Resumen
GPT-S-5M es un modelo de lenguaje de tipo base, de 5,16 millones de parámetros y desarrollado por Axiomic Labs, entrenado desde cero sobre 25.000 millones de tokens de texto educativo en inglés. Forma parte de la primera generación de la familia GPT-S, una línea de modelos muy pequeños orientados a experimentación en arquitectura y entrenamiento a escala reducida.

El modelo emplea una arquitectura transformer propia denominada T-X3, con 9 capas, atención grouped-query con 6 cabezas de consulta y 2 de clave/valor (XGQA), SwiGLU, RMSNorm, RoPE con theta de 2.500 y embeddings atados. Su ventana de contexto es de 512 tokens y utiliza un tokenizador propio de 4.096 entradas, por lo que requiere código personalizado y `trust_remote_code=True`.

Es relevante como referencia didáctica y de investigación para el entrenamiento de modelos de escala extrema en minutos u horas, y porque sus resultados, limitados pero medidos de forma consistente, permiten comparar con modelos similares de pythia y de otros desarrolladores en el rango de 2 a 31 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT, arquitectura propia T-X3 (RoPE, RMSNorm, SwiGLU, XGQA) |
| Parametros totales | 5.158.464 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (entrenado en bfloat16; soporta bfloat16 y otras cuantizaciones estándar en PyTorch, no se documentan artefactos GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo con `custom_code` en librería transformers) |

Detalles de configuración:

| Componente | Valor |
|---|---|
| `vocab_size` | 4.096 |
| `hidden_size` | 192 |
| `num_layers` | 9 |
| `num_heads` | 6 |
| `num_kv_heads` | 2 |
| `head_dim` | 32 |
| `intermediate` | 672 |
| `block_size` | 512 |
| `rope_theta` | 2.500 |
| Embeddings | Atados |
| Tokenizador | Propio, 4K tokens |

## Arquitectura y entrenamiento
Se trata de un transformer causal de 9 capas con normalización RMSNorm, función de activación SwiGLU en la capa feed-forward (dimensión intermedia de 672) y codificación posicional RoPE con theta 2.500. La atención es de tipo grouped-query con una variante denominada Exclusive Grouped-query Attention (XGQA) que usa 6 cabezas de consulta frente a 2 de clave/valor, con `head_dim` de 32. Los embeddings de entrada y la cabeza de salida comparten pesos y el vocabulario de 4.096 tokens se gestiona con un tokenizador propio.

El entrenamiento ha consumido 25.000 millones de tokens en bf16 con AdamW (betas 0,9/0,95, weight decay 0,01), tasa de aprendizaje máxima de 2,5e-3 con esquema warmup-stable-decay (1.500 pasos de warmup, decaimiento al 70 % del entrenamiento), tamaño de lote total de 262.144 tokens (microbatch de 128 secuencias de 512 tokens con 4 pasos de acumulación), recorte de gradiente 1,0. El corpus mezcla tres fuentes: 55 % FineWeb-Edu, 30 % Cosmopedia v2 (del paquete smollm-corpus) y 15 % FineWeb-HQ. No se mencionan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generación de texto auto-regresiva en inglés, con continuación de prompt y muestreo configurable (temperatura, top-p, penalización de repetición, restricción de n-gramas).
- Comprensión básica de tareas de tipo evaluación zero-shot como las que se miden en sus benchmarks (HellaSwag, ARC-easy, PIQA, BLiMP y tareas aritméticas simples).
- No tiene capacidades de razonamiento avanzado, código, matemáticas complejas ni visión demostradas.
- No es un modelo de instrucciones: no soporta chat, tool calling, function calling ni razonamiento multi-paso.
- Monolingüe en inglés.
- Sin capacidades de audio, visión, thinking mode ni etiquetas think.

## Casos de uso
- Pruebas de infraestructura y pipelines de entrenamiento: por su tamaño cabe en CPU y en cualquier GPU, por lo que sirve como smoke test para validar pipelines de transformers, safetensors y código personalizado antes de escalar a modelos mayores.
- Investigación en arquitecturas personalizadas: la T-X3 y el tokenizador propio hacen de este modelo un caso reproducible para estudiar el efecto de XGQA, SwiGLU y RoPE en contextos muy pequeños.
- Experimentos de tokenización y vocabulario reducido: un vocabulario de 4.096 entradas permite investigar compromisos entre tamaño de embedding, cobertura de idioma y velocidad de entrenamiento en modelos de juguete controlados.
- Generación de texto corto en aplicaciones embebidas o de muy baja capacidad: al ocupar unos pocos megabytes en bf16 o cuantizado, puede usarse en entornos con restricciones severas de memoria para autocompletado o generación de fragmentos de hasta 512 tokens.
- Evaluación comparativa de modelos pequeños: incluido en experimentos como baseline para comparar con pythia-14m o pythia-31m en tareas de percepción lingüística y sentido común.
- Educación y divulgación sobre LLM: su tamaño permite reproducir entrenamiento e inferencia en un portátil y analizar paso a paso cómo aprende un modelo de lenguaje.
- Generación de datos sintéticos de carácter rudimentario: con prompts muy guiados por el研究员 puede usarse para generar continuaciones textuales simple y filtrar las de mayor calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor, cero-shot, en bf16, con un harness interno inspirado en EleutherAI/lm-eval-harness:

| Compañía | Modelo | HellaSwag | ARC (easy) | PIQA | Arithmark | BLiMP | Promedio |
|---|---|---|---|---|---|---|---|
| Axiomic Labs | GPT-S-5M | 27,39 % | 33,16 % | 57,13 % | 31,50 % | 72,21 % | 44,28 % |
| EleutherAI | pythia-31m | 27,14 % | 33,88 % | 56,26 % | 29,44 % | 67,78 % | 42,90 % |
| EleutherAI | pythia-14m | 26,20 % | 32,28 % | 55,88 % | 28,06 % | 66,75 % | 41,83 % |
| LH-Tech-AI | Spark-5M-Base-v4 | 27,03 % | 33,21 % | 53,43 % | 32,70 % | 62,17 % | 41,71 % |
| SupraLabs | Supra-Mini-v5-8M | 26,38 % | 33,33 % | 54,03 % | 27,30 % | 63,83 % | 40,97 % |
| SupraLabs | Supra-Mini-v4-2M | 25,52 % | 30,98 % | 51,90 % | 29,72 % | 60,57 % | 39,74 % |

Los datos son los declarados por Axiomic Labs; no hay verificaciones independientes disponibles.

## Requisitos de hardware
- Inferencia en bf16: los pesos ocupan aproximadamente 10,3 MB (5.158.464 parámetros), más activaciones y caché KV para 512 tokens y contexto de 512.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM disponible es suficiente (RTX 3050, GTX 1650, RTX 4090, A100, H100); también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo; incluso cabe en portátiles sin GPU dedicada.
- Opciones de despliegue: biblioteca `transformers` con `trust_remote_code=True` es lo documentado. No se documentan artefactos GGUF, Ollama, vLLM ni TGI, aunque al ser un modelo pequeño puede exportarse a esos formatos si se adapta el código personalizado.
- Latencia y throughput: no se han publicado mediciones; por su tamaño se espera una inferencia dominada por el coste de carga y no por el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Promedio benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-S-5M (Axiomic Labs) | 5,16 M | 512 | 44,28 % | Apache 2.0 | Hugging Face |
| pythia-31m (EleutherAI) | 31 M aprox. (no verificado) | No especificado en la información | 42,90 % | Apache 2.0 (según la información) | Hugging Face |
| Spark-5M-Base-v4 (LH-Tech-AI) | 5 M aprox. | No disponible | 41,71 % | No disponible | No disponible |
| Supra-Mini-v5-8M (SupraLabs) | 8 M aprox. | No disponible | 40,97 % | No disponible | No disponible |
| Supra-Mini-v4-2M (SupraLabs) | 2 M aprox. | No disponible | 39,74 % | No disponible | No disponible |

Los promedios corresponden al benchmark interno citado en la model card; las cifras de los competidores provienen de la misma tabla.

## Limitaciones y advertencias
- Es un modelo base de escala muy reducida: no está ajustado a instrucciones y no debe usarse como asistente conversacional.
- Capacidad factual muy limitada; alta propensión a continuaciones incoherentes o inventadas.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos, conversaciones extensas o razonamiento multi-paso.
- Solo inglés; el tokenizador personalizado y el entrenamiento en fuentes en inglés no garantizan el comportamiento en otros idiomas.
- Arquitectura y tokenizador personalizados que requieren `trust_remote_code=True`; conviene revisar el código remoto antes de ejecutarlo en producción.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de datos de benchmarks independientes y de evaluaciones de sesgo impide asumir un comportamiento fiable en producción.
- No se reportan sesgos específicos aunque los corpus de web (FineWeb-Edu, FineWeb-HQ) arrastran sesgos conocidos de datos web; los riesgos de sesgo aumentan en un modelo pequeño con vocabulario reducido.
- No se proporcionan datos sobre rendimiento en tareas fuera de las tablas mostradas ni cuantizaciones oficiales.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S-5M
- Modelo de nueva versión referenciado: https://huggingface.co/AxiomicLabs/GPT-S3-3M
- Visor de arquitectura: https://hfviewer.com/AxiomicLabs/GPT-S-5M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Harness de evaluación de referencia: https://github.com/EleutherAI/lm-eval-harness
