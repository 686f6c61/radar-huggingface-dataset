# tvall43/Qwen4-35B-A3B-heretic-1

## Resumen

Qwen4-35B-A3B-heretic-1 es una variante "decensored" (abliterated) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tvall43 mediante la herramienta Heretic v2.2.0.dev0. El objetivo es eliminar los mecanismos de rechazo del modelo original sin reentrenar: se aplica una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 20 a 34, preservando el comportamiento util y suprimiendo el sesgo de negativa. El modelo base es un transformer causal con codificador de visión, arquitectura híbrida de atención lineal y atención dispersa, con 35B de parámetros totales y 3B activos por token (MoE), más 20B de embeddings n-gram y 2B de MTP.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B, con contexto nativo de 1.048.576 tokens y capacidades agénticas de largo horizonte; por otro, describe una modificación de seguridad que altera el comportamiento de rechazo del modelo original (de 80/100 rechazos a 0/100 en la evaluación del autor). El resultado es un modelo que responde a peticiones que el original rechazaría, con una divergencia KL de 0.0407 respecto al original.

Los pesos se distribuyen en safetensors y GGUF (incluido un LoRA en GGUF para usar sobre el modelo base en llama.cpp). El repositorio ocupa 112,1 GB y acumula 94 descargas y 3 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibridacion de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos; embeddings n-gram; MTP de 1 capa |
| Parametros totales | 55.964.637.040 (55,96B, incluyendo 35B del LM, 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (incluye LoRA en GGUF); safetensors en BF16/FP16; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas con un layout de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión 128; la atención dispersa usa 16 cabezas para Q y 2 para KV con dimensión 256, embedding rotatorio de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y se añaden 10 millones de embeddings n-gram (bigramas y trigramas) en la capa 2. El MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye un MTP de 1 capa entrenado con múltiples pasos. El contexto nativo es de 1.048.576 tokens.

El modelo base se entrenó en dos fases (preentrenamiento y postentrenamiento), aunque la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La variante heretic se genera aplicando Arbitrary-Rank Ablation sobre las capas 20 a 34 con los parámetros: start_layer_index 20, end_layer_index 34, preserve_good_behavior_weight 0.5233, steer_bad_behavior_weight 0.0002, overcorrect_relative_weight 0.9747 y neighbor_count 8. El autor indica que el detector de rechazos por palabra clave de Heretic es "generoso" y que el modelo no rechaza directamente pero "desvía" con más frecuencia de la deseada. El proceso es reproducible y se documenta en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con ventana de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión del modelo base.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card del base.
- Tool calling y function calling: el modelo base se sirve en Qwen Cloud con herramientas integradas; los pesos son compatibles con vLLM, SGLang, TokenSpeed y Transformers.
- Capacidades agénticas multi-paso y ejecución de tareas sostenidas de largo plazo.
- Modo de razonamiento con niveles de esfuerzo ("thinking") y eficiencia de tokens mejorada respecto a versiones anteriores de Qwen.
- Multilingüismo: no detallado en la información disponible.
- Comportamiento "decensored": responde a peticiones que el modelo original rechazaría (0/100 rechazos frente a 80/100 del original en la evaluación del autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el par de modelos (original y heretic) permite estudiar el efecto de la ablación sobre la distribución de respuestas, con una divergencia KL medible de 0.0407 y una tasa de rechazo de 0/100.
- Evaluación de robustez de filtros: desplegar el modelo en un entorno controlado para comprobar si los sistemas de moderación posteriores detectan contenido que el modelo base habría rechazado en origen.
- Generación de código en pipelines de CI/CD: los 1.048.576 tokens de contexto permiten incluir repositorios completos y documentación en una sola pasada, y el soporte de tool calling facilita la integración con herramientas de build y test.
- Análisis de documentos largos y multimodal: informes con imágenes, tablas y texto que superan el millón de tokens se pueden procesar sin fragmentación, gracias al codificador de visión y a la ventana nativa.
- Agentes autónomos de largo horizonte: tareas de productividad que requieren múltiples rondas de interacción y uso de herramientas, con menor coste por tarea según la model card del base.
- Desarrollo de videojuegos y contenido 3D: generación de código y activos descriptivos para herramientas profesionales, aprovechando las mejoras del base en codificación visual y creativa.
- Despliegue local en hardware modesto: con 3B parámetros activos y cuantización GGUF, el modelo puede ejecutarse en equipos de gama consumer; el autor lo prueba en su "ewaste inference rig" con llama.cpp y el LoRA en GGUF sobre el base.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de consultar herramientas internas mediante function calling.

## Benchmarks y rendimiento

La model card del base incluye una imagen de resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA) sin valores numéricos en el texto. La model card de la variante heretic solo publica métricas de ablación:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos | 0/100 | 80/100 |
| Divergencia KL | 0.0407 | 0 (por definición) |

No se han publicado resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 112,1 GB en safetensors (BF16); en cuantización de 8 bits se estiman unos 56 GB y en 4 bits unos 28-30 GB, aunque no se han publicado cifras oficiales.
- GPU recomendadas: para BF16, H100 80 GB (una o varias), A100 80 GB o GPU con 96 GB o más; para cuantizaciones de 4-8 bits, RTX 4090 24 GB, RTX 5090 o A6000 48 GB.
- Cabe en GPU consumer: sí, en cuantización GGUF de 4 bits, con 3B parámetros activos por token; el autor lo ejecuta en un equipo de gama baja con llama.cpp.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed (según la model card del base), llama.cpp con el LoRA en GGUF sobre el modelo base, y Ollama si se generan cuantizaciones compatibles.
- Latencia y throughput: no disponibles; la arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas, según la model card del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-1 | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Variante decensored; 0/100 rechazos |
| Qwen4-35B-A3B (original) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | 80/100 rechazos; referencia de seguridad |
| Qwen4-Max | No disponible | No disponible | No disponible | Flagship ultra-sparse de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina los rechazos: el modelo responde a peticiones dañinas que el original rechazaría, lo que lo hace inadecuado para despliegues públicos sin moderación externa.
- El autor reconoce que el modelo "desvía" en lugar de rechazar directamente en algunos casos, lo que puede producir respuestas evasivas o parciales.
- Riesgo elevado de alucinación y de contenido dañino; la divergencia KL de 0.0407 indica un cambio medible en la distribución de salida respecto al base.
- No se detallan los idiomas soportados ni la composición del dataset de entrenamiento del base, lo que limita la evaluación de sesgos lingüísticos.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo decensored puede incumplir políticas de plataformas y normativas locales; la responsabilidad recae en el desplegador.
- El proceso de ablación se aplicó solo a las capas 20-34; el comportamiento en capas no modificadas puede seguir mostrando sesgos del base.
- El repositorio tiene pocas descargas (94) y likes (3), por lo que la validación comunitaria es escasa.
- La model card no incluye resultados de benchmarks estándar ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/tvall43/Qwen4-35B-A3B-heretic-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Directorio de reproducción: `reproduce/README.md` dentro del repositorio de Hugging Face
