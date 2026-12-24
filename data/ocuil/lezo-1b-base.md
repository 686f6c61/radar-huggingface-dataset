# ocuil/Lezo-1B-Base

## Resumen

Lezo-1B-Base es un modelo de lenguaje fundacional de ~1.000 millones de parámetros entrenado desde cero para español por el autor independiente ocuil (usuario de Hugging Face), publicado el 21 de diciembre de 2026. Se presenta como el primer modelo base de español de esa escala entrenado íntegramente en hardware de consumo (una RTX 4090 de 24 GB), sin pesos de terceros y con licencia Apache 2.0. Su objetivo es servir como base abierta para la comunidad y funcionar en local en portátiles, mini-PC y móviles de gama alta.

La arquitectura es de tipo Llama (20 capas, dimensión oculta 2.048, 16 cabezas de atención con GQA de 4 cabezas KV y SwiGLU de 5.632), con embeddings atados, vocabulario BPE byte-level propio de 48.000 tokens y ventana nominal de 4.096 tokens (aunque el pre-entrenamiento se realizó con ventanas de 1.024 y la extensión a 4.096 está prevista para una fase posterior de sobrentrenamiento). El modelo se entrenó con 20.000 millones de tokens procedentes de un corpus de 805,9 millones de documentos.

Es relevante porque demuestra que es viable entrenar un modelo base de español de 1B con recursos domésticos (~11.800 € de hardware, ~490 horas de GPU, ~170 kWh) y porque libera los pesos en BF16, safetensors y GGUF (Q4_K_M y Q5_K_M), con lo que puede ejecutarse en Apple Silicon a 235,9 tok/s en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama: 20 capas, hidden 2.048, 16 cabezas, GQA con 4 cabezas KV, SwiGLU 5.632, RMSNorm (ε=1e-5), RoPE (θ=10.000), embeddings atados |
| Parametros totales | 1.098.467.328 (~1.000 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens nominales; pre-entrenado con ventanas de 1.024; el SFT previsto sube a 2.048 |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M; pesos en BF16 |
| Idiomas soportados | Español (etiqueta `es` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M, Q5_K_M) |

## Arquitectura y entrenamiento

Lezo-1B-Base emplea una arquitectura transformer decoder-only de estilo Llama con 20 capas, dimensión oculta de 2.048, 16 cabezas de atención con Grouped-Query Attention de 4 cabezas KV, FFN SwiGLU de dimensión 5.632, RMSNorm con ε=1e-5 y embeddings atados. El vocabulario es un BPE byte-level entrenado específicamente para el proyecto con 48.000 tokens (3,92 caracteres por token, 1,47 tokens por palabra, round-trip sin pérdidas). Se distribuye en BF16 y en GGUF cuantizado Q4_K_M y Q5_K_M.

El pre-entrenamiento cubrió 20.000 millones de tokens (aproximadamente 20 épocas sobre el corpus v1) con AdamW (β 0,9/0,95, weight decay 0,1), tasa de aprendizaje 3e-4 a 3e-5 con decaimiento coseno, warmup de 2.000 pasos, gradient clipping de 1,0 y batch efectivo de 32.768 tokens por paso (8×1024×4). El entrenamiento se realizó en una RTX 4090 de 24 GB durante ~490 horas de GPU a ~11.000 tok/s y se completó en unos 23 días con checkpoints atómicos cada ~49 minutos. El corpus v2 se limpió y deduplicó en una DGX Spark (805,9 millones de documentos, 945 GB, 28,31 % de duplicados eliminados, >1.000 horas·core de CPU y 226,15 B tokens tokenizados), procesando en la fase de SFT 15.038 pares generados localmente con Qwen 3.5 35B-A3B vía Ollama. No se hace mención a RLHF, DPO o técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en español: modelo base (pre-entrenamiento) sin ajuste instructivo, por lo que completa texto en lugar de seguir instrucciones.
- Capacidad de continuación y modelado de contexto: ventana nominal de 4.096 tokens, con ventana efectiva de entrenamiento de 1.024 (a ampliar en el sobrentrenamiento y en la variante SFT).
- Vocabulario propio de 48.000 tokens optimizado para español (3,92 caracteres por token).
- Punto de partida para SFT: la familia prevé una variante Lezo-1B-Agente con conversación, multi-turno, tool-calling y MCP, y una variante de dominio Lezo-1B-StarCitizen.
- Capacidades multilingües: no disponibles (etiquetado como español).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en esta versión base.

## Casos de uso

- Generación de texto en local: al ser un modelo base de 1B con GGUF Q4_K_M, permite completar textos y redactar en español en un MacBook M1 Max a ~235,9 tok/s sin conexión ni API.
- Ajuste fino específico de dominio (fine-tuning): al liberarse como base con licencia Apache 2.0 y pesos safetensors, sirve de punto de partida para SFT en tareas concretas (clasificación, resúmenes, atención al cliente) sobre datos propios.
- Prototipado de pipelines de NLP en español: con ventana de 4.096 tokens y vocabulario BPE propio, es adecuado para experimentos de investigación sobre adaptación de LLM a un idioma concreto y evaluación de técnicas de entrenamiento.
- Aplicaciones embebidas y de bajo consumo: el modelo cabe en hardware modesto (mini-PC, móvil de gama alta o un portátil con GPU integrada usando GGUF Q4_K_M), lo que permite aplicaciones offline como asistentes de escritura o autocompletado local.
- Generación de datos sintéticos y aumentación: un modelo base de español entrenado desde cero puede utilizarse para generar corpus español adicionales o para evaluación de modelos mayores, sin dependencia de APIs externas.
- Educación e investigación sobre entrenamiento de LLM: la model card detalla todo el proceso (corpus, hiperparámetros, hardware, tiempos y consumo), lo que lo convierte en material reproducible para Estudios de caso en universidades o proyectos de código abierto.
- Extensión de contexto y sobrentrenamiento: al ser un peso base con repo y licencia abiertos, la comunidad puede continuar el pre-entrenamiento con más tokens (el autor menciona ~200 B en estudio) o ampliar el contexto a 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,2 GB en BF16 para pesos e inferencia básica (~2,2 GB solo pesos); alrededor de 0,6–0,7 GB en GGUF Q4_K_M; añadir aproximadamente 0,5–1 GB para la caché KV con ventana de 4.096 tokens.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM sirve para GGUF Q4/Q5; una RTX 4090 (24 GB) permite BF16 sin problemas; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier Nvidia con ≥4 GB (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en Apple Silicon (MacBook M1 Max probado en 235,9 tok/s con Q4_K_M).
- Opciones de despliegue: compatibilidad con `endpoints_compatible` en el Hub; llama.cpp y Ollama para GGUF; Hugging Face Transformers para safetensors BF16; también es posible pasar el peso a vLLM o TGI.
- Latencia y throughput estimados: 235,9 tok/s medidos en un MacBook M1 Max con GGUF Q4_K_M; el autor reportó ~11.000 tok/s en entrenamiento con RTX 4090, pero en inferencia no se han publicado mediciones adicionales.
- Consumo energético de referencia del entrenamiento: ~350 W durante ~490 h, ~170 kWh.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Lezo-1B-Base | ~1.000 M | 4.096 nominal (1.024 efectivo) | Apache 2.0 | Español | safetensors + GGUF (Hugging Face) | Sin benchmarks publicados |
| Llama 3.2 1B | 1.230 M | 128.000 | Licencia Llama 3.2 | Multilingüe (8 idiomas) | safetensors, GGUF | Benchmarks públicos (no se comparan aquí por falta de datos) |
| Qwen2.5-1.5B | 1.540 M | 32.768 | Apache 2.0 | Multilingüe | safetensors, GGUF | Benchmarks públicos |
| Gemma 2 2B | 2.610 M | 8.192 | Gemma Terms | Multilingüe | safetensors, GGUF | Benchmarks públicos |

Nota: no existe un benchmark directo publicado para Lezo-1B-Base que permita comparar calidad; los modelos citados se muestran como alternativas de la misma escala y categoría.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no está entrenado para seguir instrucciones, mantener conversaciones ni hacer tool-calling; para esas tareas hay que aplicar SFT (la variante Lezo-1B-Agente está prevista).
- Contexto efectivo limitado a 1.024 tokens en el pre-entrenamiento: la ventana nominal es de 4.096, pero el modelo puede degradarse más allá de 1.024 tokens hasta que se complete el sobrentrenamiento.
- Solo español: no se declaran capacidades en otros idiomas; el rendimiento en inglés u otras lenguas no está verificado.
- Riesgo de alucinación: como cualquier modelo de 1B pre-entrenado, puede generar texto plausible pero incorrecto; no hay evaluaciones publicadas de fiabilidad.
- Sesgos: no se han publicado estudios de sesgos del corpus (805,9 millones de documentos); el contenido y la procedencia de los datos no están totalmente detallados en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige mantener avisos de copyright y no ofrece garantías.
- Repo grande (8,1 GB), lo que conviene tener en cuenta para descarga y almacenamiento.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que su calidad frente a modelos similares es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/ocuil/Lezo-1B-Base
- Model card (README): https://huggingface.co/ocuil/Lezo-1B-Base#model-card
- Perfil del autor: https://huggingface.co/ocuil
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales.
