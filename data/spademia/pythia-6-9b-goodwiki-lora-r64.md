# spadeMIA/pythia-6.9b-goodwiki-lora-r64

## Resumen

`spadeMIA/pythia-6.9b-goodwiki-lora-r64` es un adaptador LoRA de rango 64 entrenado sobre el modelo base `EleutherAI/pythia-6.9b`, un transformer decoder-only de 6.900 millones de parametros desarrollado por EleutherAI. El adaptador ha sido producido por el SPADE Lab de la Universidad Koç (Turquía) como artefacto de investigación para experimentos de inferencia de pertenencia (membership inference), es decir, para estudiar hasta qué punto es posible determinar si un texto concreto formó parte del conjunto de entrenamiento de un modelo.

No se trata de un modelo de propósito general ni de un lanzamiento de producto: es un checkpoint de investigación cuyo interés reside en su configuración de entrenamiento controlada y documentada (10.000 filas del split `train` del corpus GoodWiki, todas etiquetadas como positivas de pertenencia, secuencias de 1.024 a 2.039 tokens). Su relevancia actual es metodológica: proporciona un punto de partida reproducible para estudiar ataques de membership inference y calibrar detectores de fuga de datos sobre un modelo base abierto y ampliamente conocido.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo base completo. La model card está generada automáticamente por el script `run_lora.py` y no incluye información sobre licencia, idiomas ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: EleutherAI/pythia-6.9b) con adaptador LoRA |
| Parametros totales | 6.900 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento del adaptador); contexto nativo de Pythia-6.9b: 2.048 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16; el base admite cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `EleutherAI/pythia-6.9b`, un transformer decoder-only con atención causal de 2.048 tokens de contexto y 32 capas. La configuración LoRA emplea rango 64, alpha 128, dropout 0,05 y ataca cuatro módulos: `query_key_value`, `dense`, `dense_h_to_4h` y `dense_4h_to_h`, es decir, tanto las proyecciones de atención como las dos capas del bloque feed-forward. Esto cubre prácticamente toda la matriz de pesos del bloque transformer, lo que da al adaptador una capacidad de modificación superior a la de un LoRA restringido a atención.

El entrenamiento usa el dataset `spadeMIA/GoodWiki_Corpus_1024_2040`, split `train`, con 10.000 filas, todas marcadas como membership-positive y con longitudes de 1.024 a 2.039 tokens (media 1.840,7; mediana 1.926,0) más un token EOS añadido. Se realizaron 2 épocas con learning rate constante de 2e-4, warmup del 1 %, weight decay 0,0, clipping de gradiente a 1,0, batch efectivo de 32 (batch 1 × acumulación 32), precisión bf16, TF32 activado, gradient checkpointing y optimizador `adamw_torch` con semilla 42. El split `test` no se cargó ni se entrenó. No se guardaron checkpoints intermedios, solo el adaptador final. La pérdida de evaluación se registró sobre `train[:50]` únicamente con fines de monitorización, sin selección de checkpoint. No se documenta RLHF, DPO ni ninguna fase de alineación posterior.

## Capacidades

- Generación de texto autoregresiva en el estilo del corpus GoodWiki (texto enciclopédico), condicionada por el ajuste fino.
- Razonamiento y conocimiento general heredados del modelo base Pythia-6.9b.
- Generación de código y matemáticas básicas, en la medida en que el modelo base las soporta; no hay evaluación específica del adaptador.
- Soporte de tool calling / function calling: no documentado ni esperado en un adaptador de investigación sobre Pythia.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es GoodWiki, de composición lingüística no especificada.
- Capacidades especiales: ninguna (sin modo thinking, sin visión, sin audio).
- Uso previsto: servir como modelo «miembro» en experimentos de membership inference, no como asistente desplegable.

## Casos de uso

- Investigación en membership inference: el adaptador actúa como modelo con pertenencia conocida y controlada (10.000 muestras positivas), lo que permite medir la precisión de ataques basados en pérdida, en perplejidad o en señales de calibración frente a un modelo de referencia no entrenado con esos datos.
- Calibración de detectores de fuga de datos: al conocer exactamente qué filas se usaron, se puede construir la matriz de verdad fundamental (positivos y negativos) necesaria para calcular AUC y TPR a FPR fijo de un detector.
- Estudio de memorización vs. generalización: comparar la perplejidad del adaptador sobre el split `train` frente al split `test` no visto permite cuantificar el grado de sobreajuste inducido por 2 épocas con rango 64.
- Reproducción de experimentos: la configuración completa (hiperparámetros, semilla, dataset y script `run_lora.py`) permite replicar el entrenamiento y verificar la estabilidad de los resultados de ataque.
- Análisis de privacidad de adaptadores LoRA: evaluar si un adaptador de bajo rango filtra información sobre sus datos de entrenamiento más o menos que un ajuste fino completo, un tema relevante para el despliegue de adaptadores en producción.
- Docencia y divulgación: servir como ejemplo mínimo y documentado de pipeline PEFT con `transformers`/`peft` para cursos sobre privacidad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de pérdida finales; solo menciona que se registró eval-loss sobre `train[:50]` con fines de monitorización, sin reportar el valor.

## Requisitos de hardware

- El adaptador en sí ocupa del orden de 0,5 GB en safetensors; el coste real lo determina el modelo base de 6.900 millones de parámetros.
- Inferencia en bf16/fp16 del base: aproximadamente 14 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en la práctica, 16-24 GB.
- Cuantización a 8 bits: unos 7-8 GB de VRAM; a 4 bits (GPTQ/AWQ/GGUF Q4): unos 4-5 GB, lo que permite ejecución en GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación por lotes; RTX 4090 (24 GB) para inferencia en bf16; RTX 3090/4080 (16-24 GB) para inferencia cuantizada.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en tarjetas de 8-12 GB o superiores.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), vLLM y TGI para servir el base fusionado con el adaptador, llama.cpp/Ollama para versiones GGUF del base (el adaptador requeriría conversión y fusión previa).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spadeMIA/pythia-6.9b-goodwiki-lora-r64 | 6.900 M (base) + LoRA r64 | 2.048 | Adaptador LoRA de investigación | no disponible | Hugging Face (0 descargas) |
| EleutherAI/pythia-6.9b | 6.900 M | 2.048 | Modelo base completo | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Adaptadores LoRA de membership inference sobre otros bases (p. ej. GPT-2, Llama) | variable | variable | Adaptadores de investigación | variable | Repositorios de investigación dispersos |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas; la comparación relevante es metodológica (base abierto, configuración documentada, semilla fija) frente a otros artefactos de investigación similares.

## Limitaciones y advertencias

- No es un modelo para uso en producción: es un artefacto de investigación sin evaluación de calidad, seguridad ni alineación.
- Licencia no especificada en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del modelo base (Pythia se distribuye habitualmente bajo Apache 2.0) y aclararse la del adaptador con los autores.
- Riesgo de alucinación y de degeneración del texto: el ajuste se hizo con 2 épocas sobre 10.000 muestras de un dominio concreto (GoodWiki), lo que puede estrechar la distribución de salida hacia ese estilo.
- Contexto limitado a 2.048 tokens, insuficiente para muchas aplicaciones de contexto largo.
- Idiomas soportados no documentados; el comportamiento fuera del inglés (si el corpus es mayoritariamente anglófono) no está caracterizado.
- Sesgos: heredados del corpus GoodWiki y del modelo base Pythia, sin mitigación documentada.
- El adaptador refleja datos de entrenamiento concretos; su publicación puede facilitar ataques de extracción o de membership inference sobre el propio corpus, lo que debe tenerse en cuenta al redistribuirlo.
- Sin checkpoints intermedios ni curvas de entrenamiento publicadas, lo que limita el análisis de estabilidad del proceso.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spadeMIA/pythia-6.9b-goodwiki-lora-r64
- Dataset de entrenamiento: https://huggingface.co/datasets/spadeMIA/GoodWiki_Corpus_1024_2040
- Modelo base: https://huggingface.co/EleutherAI/pythia-6.9b
- Paper de Pythia (EleutherAI): https://arxiv.org/abs/2304.01373
- Repositorio Pythia: https://github.com/EleutherAI/pythia
- Librería PEFT: https://github.com/huggingface/peft
