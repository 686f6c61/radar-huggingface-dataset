# trannhiem/TranNhiem-DeepCompression-MedGemma-2-26B-A4B-it

## Resumen

TranNhiem-DeepCompression-MedGemma-2-26B-A4B-it es una versión comprimida del modelo médico multimodal MedGemma-2-26B-A4B-it de Google, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) especializado en razonamiento clínico y radiología. La compresión la ha realizado el autor trannhiem aplicando su metodología Collaborative Deep Compression (CDC), descrita en un artículo titulado "Collaborative Deep Compression for Foundation Models" cuyo enlace aún no está disponible.

La versión comprimida reduce el tamaño en disco de 48,1 GiB a 17,5 GiB (un 63,6 % menos, 2,75 veces más pequeña) cuantizando los 128 expertos enrutados de las 30 capas MoE a NVFP4 W4A4 (4 bits en pesos y activaciones) mediante NVIDIA ModelOpt, mientras mantiene en bf16 la atención, el MLP denso compartido, el enrutador, la torre de visión y los embeddings. Según la model card, conserva el 100,8 % del rendimiento en la suite médica clínica (+0,48 ± 0,38 puntos porcentuales sobre 2.785 ítems) y el 99,2 % de media en ocho benchmarks multimodales generales, con un 25 % más de throughput en texto por lotes y entre 1,27 y 1,28 veces más tokens por julio.

Es relevante porque muestra un enfoque de compresión específico de dominio para MoE médicos: deliberadamente no aplica poda de expertos para no eliminar expertos clínicos especializados de baja frecuencia, y depende de kernels nativos NVFP4 de vLLM sobre GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Gemma-4 / `Gemma4ForConditionalGeneration`), 30 capas decodificadoras, enrutamiento top-8, tamaño intermedio de experto 704 |
| Parametros totales | No disponible (el repo declara 26B en el nombre, pero el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (el nombre indica A4B, sin cifra verificada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits pesos y activaciones) en los 128 expertos enrutados de las 30 capas MoE, con `group_size=16` vía NVIDIA ModelOpt; bf16 en atención, MLP denso compartido, enrutador, torre de visión y embeddings; etiqueta de 8 bits en el repo |
| Idiomas soportados | No disponible |
| Licencia | `health-ai-developer-foundations` (license: other) |
| Formato de pesos | safetensors (librería transformers; servido con vLLM ≥ 0.30.1) |

## Arquitectura y entrenamiento

El modelo base es MedGemma-2-26B-A4B-it de Google, un modelo de visión-lenguaje con arquitectura MoE idéntica a Gemma-4-26B-A4B-it, con 30 capas decodificadoras, enrutamiento top-8 y 128 expertos enrutados por capa con tamaño intermedio de 704. Acepta entrada de imagen, vídeo y texto. El modelo ha recibido post-entrenamiento médico de Google, que según la model card redistribuye el tráfico de enrutamiento entre expertos: el índice Gini de frecuencia de enrutamiento baja de 0,545 en Gemma-4-26B base a 0,497 en MedGemma-2-26B.

Sobre esa base, trannhiem aplica Collaborative Deep Compression con una sola etapa activa: cuantización de los 128 expertos enrutados a NVFP4 W4A4 con NVIDIA ModelOpt (`group_size=16`). La poda de expertos se omite deliberadamente mediante una guarda de seguridad de dominio (Gini 0,497 < 0,51): según el autor, podar 8 expertos por capa (keep-120) parece inocuo en visión general (−0,19 pp en Img-6) pero destruye el rendimiento en MedQA clínico en −5,18 pp (81,70 % → 76,51 %). El clustering de pesos (Pillar B) no se aplica porque vLLM no incluye un kernel GEMM nativo de tablas de búsqueda para pesos clusterizados. El modelo se sirve con el kernel MoE NVFP4 `FLASHINFER_TRTLLM` de vLLM ≥ 0.30.1.

## Capacidades

- Generación de texto y razonamiento clínico médico.
- Comprensión de imagen médica y radiología (grounding visual).
- Entrada multimodal de imagen, vídeo y texto.
- Conversación multiturno (etiqueta conversational).
- Razonamiento clínico y respuesta a preguntas médicas (MedQA).
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Triage radiológico asistido: el modelo procesa imágenes médicas y genera descripciones estructuradas con grounding visual, adecuado para prelectura en entornos donde la GPU Blackwell esté disponible.
- Razonamiento clínico y respuesta a preguntas médicas: su rendimiento en MedQA (81,70 % según la model card) lo hace apto para sistemas de apoyo a la decisión con revisión humana.
- Despliegue en infraestructura con presupuesto de memoria limitado: con 18,1 GiB de pesos en memoria GPU frente a 48,5 GiB en bf16, permite servir un MoE médico de 26B en una sola GPU Blackwell.
- Evaluación y reproducción de investigación en compresión de modelos: el checkpoint sirve como referencia para estudiar cuantización NVFP4 de expertos en modelos médicos.
- Procesamiento por lotes de textos clínicos: el aumento del 25 % de throughput en texto por lotes y de 1,27–1,28 veces tokens por julio lo hace adecuado para pipelines de alto volumen.
- Educación médica asistida: generación de explicaciones sobre casos clínicos e imágenes, siempre con supervisión profesional y bajo los términos de licencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| Suite médica clínica (2.785 ítems, 3 semillas) | 100,8 % retenido (+0,48 ± 0,38 pp) | 3/3 semillas positivas |
| 8 benchmarks multimodales generales | 99,2 % de media retenido | Frente al modelo base bf16 |
| MedQA clínico (poda keep-120, referencia) | 81,70 % → 76,51 % (−5,18 pp) | Muestra la trampa de poda en MoE de dominio; la versión sin poda evita esta caída |
| Img-6 (poda keep-120, referencia) | −0,19 pp | Visión general apenas afectada por la poda |
| Throughput de texto por lotes | +25 % | Medido en 1× GB200 |
| Eficiencia energética | 1,27×–1,28× tokens por julio | Medido en 1× GB200 |

No se han publicado resultados individuales por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,1 GiB de pesos en memoria GPU (frente a 48,5 GiB en bf16); el tamaño en disco es de 17,5 GiB y el repo ocupa 18,8 GB.
- GPU recomendadas: GPUs NVIDIA Blackwell con núcleos tensoriales FP4: B200, GB200, B300 (centro de datos), RTX PRO 6000 Blackwell y DGX Spark (GB10) en estación de trabajo, y GeForce RTX 50-series en consumo. Todas las mediciones se realizaron en 1× GB200.
- GPUs pre-Blackwell (Hopper, Ada, Ampere) no tienen núcleos tensoriales FP4 y no pueden ejecutar el kernel W4A4 nativo.
- Despliegue: vLLM ≥ 0.30.1 con el kernel `FLASHINFER_TRTLLM` NVFP4 MoE para los expertos `gelu_tanh`; si no se usa, cae a una ruta weight-only más lenta. Compatible con endpoints de transformers. No se documentan opciones GGUF, llama.cpp ni Ollama.
- Latencia y throughput: +25 % de throughput en texto por lotes y 1,27–1,28× tokens por julio respecto al base bf16, medidos en GB200; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño en disco | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranNhiem-DeepCompression-MedGemma-2-26B-A4B-it | MoE, 30 capas, 128 expertos | 17,5 GiB | Expertos NVFP4 W4A4, resto bf16 | health-ai-developer-foundations | Hugging Face (0 descargas, 0 likes) |
| google/medgemma-2-26B-A4B-it | MoE, 30 capas, 128 expertos | 48,1 GiB | bf16 | health-ai-developer-foundations | Hugging Face (modelo base de Google) |
| Variante podada keep-120 (mencionada en la model card) | MoE, 120 expertos por capa | 16,75 GiB | Comprimida | No disponible | No disponible |
| Variante bf16b4 con guarda de frontera (mencionada) | MoE | 21,57 GiB | Mixta | No disponible | No disponible |

La versión comprimida ocupa 4,07 GiB menos y obtiene +0,48 pp en la suite clínica frente a la variante bf16b4, y evita la caída de −5,18 pp en MedQA de la variante podada.

## Limitaciones y advertencias

- Requiere GPUs Blackwell: las pre-Blackwell (Hopper, Ada, Ampere) no tienen núcleos FP4 y no pueden ejecutar el kernel W4A4 nativo.
- Depende de vLLM ≥ 0.30.1 para el kernel `FLASHINFER_TRTLLM`; con versiones anteriores o sin el kernel, el rendimiento cae por la ruta weight-only.
- Solo se han medido velocidad y soporte de kernel en 1× GB200; otras GPUs Blackwell no han sido probadas.
- Riesgo de alucinación inherente a modelos de lenguaje médico: cualquier uso clínico exige supervisión profesional y validación regulatoria, no documentadas en la model card.
- Licencia `health-ai-developer-foundations`: el uso comercial está sujeto a los términos de Google Health AI Developer Foundations; revisar antes de producción.
- Idiomas y longitud de contexto no disponibles: no se pueden evaluar restricciones lingüísticas ni de ventana.
- El modelo tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta: madurez y validación de la comunidad no demostradas.
- La cuantización de expertos es específica de dominio; el rendimiento fuera del ámbito médico no está verificado más allá de los ocho benchmarks generales citados.
- El modelo base no está incluido en la información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-MedGemma-2-26B-A4B-it
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección Collaborative Deep Compression Models: https://huggingface.co/collections/trannhiem/collaborative-deep-compression-models
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Paper "Collaborative Deep Compression for Foundation Models": enlace no disponible (anunciado como "coming soon")
