# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal instruido desarrollado por Google sobre la arquitectura Gemma 4, entrenado específicamente para comprensión de texto médico e imágenes clínicas. Esta ficha concreta describe la cuantización MLX de 8 bits publicada por Xylolabs, que preserva los codificadores de visión (SigLIP) y audio (Conformer) en BF16 mientras cuantiza el modelo de lenguaje de 42 capas densas. El checkpoint base es la variante E4B, con 7.941.100.874 parámetros totales y una ventana de contexto de hasta 128K tokens.

El interés de esta publicación radica en su método de cuantización: un esquema afín de 8 bits calibrado con Optimal Brain Surgeon (OBS) de Hessiano completo en dos pasadas y refit Gauss-Seidel de `(scale, bias)`, en lugar del redondeo RTN convencional. Según la model card, esto reduce la divergencia KL frente al BF16 exacto en un 24,6% en WikiText-2 y un 41,2% en el conjunto held-out respecto a una build RTN del mismo tamaño (8,887 GB), manteniendo cero sobrecoste en tiempo de ejecución bajo `mlx-lm` / `mlx-vlm`.

Es relevante para desarrolladores que necesitan ejecutar un modelo médico multimodal con capacidades de razonamiento en hardware Apple Silicon, donde MLX es el stack nativo, sin renunciar a una fidelidad numérica cercana al BF16 original. La licencia HAI-DEF de Google impone restricciones específicas para uso comercial y clínico que se detallan más abajo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso, 42 capas, con PLE y KV-sharing) + visión SigLIP + audio Conformer |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no aplica (variante densa E4B) |
| Longitud de contexto | hasta 128K tokens |
| Tipos de cuantizacion | 8 bits afín MLX (esta build); existen builds MLX de 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX, `format="mlx"`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso de 42 capas con Per-Layer Embeddings (PLE) y compartición de claves/valores (KV-sharing), acompañado de un codificador visual SigLIP y un codificador de audio Conformer. La variante E4B está pensada para despliegue en edge, móvil y local, con 128K tokens de contexto. Google no detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset médico, más allá de indicar que está instruido para texto e imagen médica.

La contribución técnica de esta publicación de Xylolabs es la cuantización: los codificadores de visión y audio permanecen en BF16 sin cuantizar, y solo el LM se cuantiza a 8 bits. El proceso usa Hessianos de activación por prefijo cuantizado, calculados capa a capa sobre 128 x 2048 tokens de un corpus multilingüe, de código y técnico disjunto de los conjuntos de evaluación, con ordenación de saliencia por grupo y dentro de grupo, y un refit acoplado `(scale, bias)` Gauss-Seidel de 4 barridos con guarda monótona por fila frente a RTN. No se documenta en la información disponible si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica (radiología, dermatología y otras modalidades) mediante el codificador SigLIP.
- Comprensión de audio a través del codificador Conformer.
- Conversación multi-turno con instrucciones (variante IT).
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la model card del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografía o imagen clínica y generar un resumen de hallazgos en texto, aprovechando el codificador SigLIP preservado en BF16 para mantener fidelidad visual.
- Asistencia a la documentación clínica: generación de notas y resúmenes a partir de texto médico largo, beneficiándose de la ventana de 128K tokens para historiales completos.
- Triaje conversacional: gestión de diálogos multi-turno con pacientes o personal sanitario, con contexto suficiente para mantener el hilo de una consulta extensa.
- Análisis de audio clínico: transcripción y comprensión de grabaciones de consulta mediante el codificador Conformer, útil para documentación automática.
- Desarrollo local en Apple Silicon: prototipado de aplicaciones médicas en portátiles y estaciones Mac con MLX, sin necesidad de GPU dedicada, gracias al tamaño de 8,887 GB.
- Evaluación comparativa de cuantizaciones: uso de esta build como referencia de fidelidad (KL 0,015266 en WikiText-2) frente a builds de 3, 4 y 6 bits para decidir el compromiso tamaño-precisión en producción.
- Investigación en IA médica: experimentación con modelos multimodales médicos en entornos académicos bajo los términos HAI-DEF.

## Benchmarks y rendimiento

Los datos publicados por el autor son de fidelidad de cuantización (divergencia KL y top-1 frente al BF16 exacto en PyTorch FP32 log-softmax), no de tareas médicas estándar. Se evaluaron 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a contexto 512.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el payload de pesos es de 8,887 GB; con overhead de activaciones y caché KV para contexto largo, se recomienda al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX es el stack nativo); no está pensado para CUDA.
- Cabe en Mac con 16 GB o más de memoria unificada; en configuraciones de 8 GB queda muy justo o no cabe.
- Despliegue: `mlx-vlm` / `mlx-lm` (comando `python -m mlx_vlm.generate`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 8bit | 7,94B | 128K | 8 bits MLX (OBS) | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 6bit | 7,94B | 128K | 6 bits MLX | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 4bit | 7,94B | 128K | 4 bits MLX | HAI-DEF | Hugging Face |
| nativ-community medgemma-2-E4B-it-8bit | 7,94B | 128K | 8 bits RTN | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it (BF16) | 7,94B | 128K | sin cuantizar | HAI-DEF | Hugging Face |

La comparativa se limita a builds del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas frente a otros modelos médicos en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: impone condiciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de cualquier despliegue en producción.
- Modelo médico: no debe usarse como sustituto del criterio clínico profesional; requiere validación y supervisión humana.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto sanitario.
- Idiomas soportados no documentados; el rendimiento fuera del inglés puede degradarse.
- La cuantización de 8 bits introduce una divergencia medible frente al BF16 (KL 0,015266 en WikiText-2), aceptable pero no nula.
- Solo compatible con el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni safetensors estándar para otros runtimes.
- No se documentan capacidades de tool calling ni modo thinking en la información disponible.
- El modelo base es la variante E4B densa; no debe confundirse con la variante 26B MoE (A4B), con contexto de 256K.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Build MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Comparativa de benchmarks: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit/blob/main/BENCHMARKS.md
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
