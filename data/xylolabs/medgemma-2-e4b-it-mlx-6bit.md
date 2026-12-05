# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales, especializado en comprensión de texto e imagen de dominio médico. Esta ficha describe la variante cuantizada a 6 bits en formato MLX publicada por Xylolabs (`Xylolabs/medgemma-2-E4B-it-MLX-6bit`), pensada para ejecución local en hardware Apple Silicon mediante `mlx-vlm` y `mlx-lm`. El checkpoint original es `google/medgemma-2-E4B-it`, un modelo instruction-tuned de aproximadamente 4B parámetros efectivos con ventana de contexto de hasta 128K tokens, orientado a despliegues en edge, móvil y entornos locales.

El interés de esta publicación concreta no está en el modelo base, sino en el método de cuantización: Xylolabs aplica cuantización afín de 6 bits con calibración basada en Optimal Brain Surgeon (OBS) con Hessiano completo en dos pasadas y refit Gauss-Seidel de `(scale, bias)`, preservando visión (SigLIP) y audio (Conformer) en BF16. El resultado es un payload de 7,021 GB que, según la model card, reduce la divergencia KL frente al BF16 de referencia en un 59,8% (WikiText-2) y un 66,4% (held-out) respecto a una cuantización RTN de 6 bits del mismo tamaño.

Es relevante ahora porque permite ejecutar un modelo médico multimodal con capacidades de razonamiento y contexto largo en un portátil con Apple Silicon, sin renunciar a precisión de cuantización comparable a builds de mayor tamaño. La licencia es la HAI-DEF Terms of Use de Google, con restricciones específicas para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), 42 capas densas con PLE y KV-sharing; visión SigLIP y audio Conformer |
| Parametros totales | 7.941.100.874 (checkpoint cuantizado; el modelo base se describe como 4B efectivos) |
| Parametros activos | No aplica (variante densa; el MoE A4B es un checkpoint distinto) |
| Longitud de contexto | Hasta 128K tokens (modelo base) |
| Tipos de cuantizacion | Afín de 6 bits en pesos del LM; visión y audio en BF16; calibración OBS + Gauss-Seidel |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX, `format="mlx"`) |
| Tamano del repositorio | 7,1 GB (payload de safetensors: 7.020.894.428 bytes) |
| Modalidades | Texto, imagen, audio |
| Pipeline | image-text-to-text |
| Libreria | mlx / mlx-vlm |
| Revision del modelo base | 394ee9f08c07 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin cambios: un transformer decoder-only de 42 capas densas con embeddings posicionales aprendidos (PLE) y compartición de claves y valores (KV-sharing) entre capas, lo que reduce el coste de memoria del caché KV en contextos largos. Incorpora un codificador visual SigLIP y un codificador de audio Conformer, ambos multimodales. La variante E4B está diseñada para despliegues en edge con hasta 128K tokens de contexto; existe una variante hermana MoE de 26B con aproximadamente 4B activos y 256K de contexto para servidores on-premises.

Sobre el entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; la model card upstream solo indica que es un checkpoint instruction-tuned entrenado para rendimiento en texto e imagen médicos. La innovación técnica documentada en esta publicación es la cuantización: Xylolabs preserva los codificadores de visión y audio en BF16 y cuantiza solo el LM a 6 bits, usando Hessianos de activación por prefijo cuantizado (128 x 2048 tokens de un corpus multilingüe, código y técnico disjunto de las particiones de evaluación), ordenación de saliencia por grupo y dentro de grupo, y un refit acoplado de `(scale, bias)` con 4 barridos Gauss-Seidel y guarda monotónica por fila frente a RTN estándar. El formato es el estándar de MLX, sin sobrecoste en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento en dominio médico, con modo de razonamiento orientado a flujos clínicos.
- Comprensión de imagen médica (radiología, dermatología, histología y otras modalidades) mediante el codificador SigLIP.
- Comprensión de audio mediante el codificador Conformer.
- Respuesta a preguntas visuales (VQA) médicas y descripción de hallazgos en imágenes.
- Conversación multi-turno con contexto de hasta 128K tokens.
- Procesamiento de texto clínico: resúmenes, extracción de información y explicación de conceptos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base se describe como "reasoning-capable", sin más detalle.

## Casos de uso

- Asistente de documentación clínica: resumir notas de evolución y extraer entidades (diagnósticos, fármacos, dosis) de historiales largos aprovechando la ventana de 128K tokens.
- Triaje de imágenes radiológicas en local: describir hallazgos preliminares en radiografías o TC para priorizar revisiones, ejecutándose en un Mac con Apple Silicon sin enviar datos a la nube.
- Segunda opinión formativa para profesionales: responder preguntas sobre casos con imagen adjunta y texto de contexto, con el modelo actuando como apoyo y no como sustituto del criterio clínico.
- Formación médica interactiva: generar explicaciones y preguntas de repaso a partir de imágenes y textos de material docente.
- Investigación clínica: preprocesar y estructurar informes y figuras de estudios, extrayendo variables de forma semiautomática antes de la revisión humana.
- Prototipado en edge para salud: validar pipelines multimodales en portátiles antes de desplegar en servidores, gracias al formato MLX y al tamaño de 7 GB.
- Transcripción y análisis de audio clínico: procesar grabaciones de consulta junto con texto e imágenes en un mismo flujo multimodal.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente al BF16 de referencia en PyTorch, medidas como divergencia KL y top-1 sobre 80 chunks de WikiText-2, 39 de chat y 40 held-out a 512 tokens de contexto:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS 3bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs OBS 4bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| nativ-community RTN 4bit | 5,155 GB | 0,860323 (65,21%) | 0,409720 (78,72%) | 0,751016 (68,86%) |
| nativ-community RTN 6bit | 7,021 GB | 0,086856 (88,24%) | 0,033124 (93,87%) | 0,070765 (90,00%) |
| Xylolabs OBS 6bit (este repo) | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| nativ-community RTN 8bit | 8,887 GB | 0,020256 (94,78%) | 0,007510 (97,51%) | 0,020826 (95,17%) |
| Xylolabs OBS 8bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el payload de pesos es de 7,021 GB; para inferencia hay que sumar el caché KV y las activaciones. Con 128K de contexto el caché KV crece de forma notable, aunque el KV-sharing del modelo base lo reduce.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. Un Mac con 16 GB de memoria unificada puede cargar el modelo; 24 GB o más deja margen para contextos largos y trabajo multimodal.
- GPU NVIDIA: el formato MLX no está pensado para CUDA; para A100, H100 o RTX 4090 habría que usar el checkpoint original de Google en PyTorch o una cuantización GGUF/AWQ equivalente.
- Despliegue: `mlx-vlm` y `mlx-lm` son las vías documentadas. Para otros entornos, vLLM, TGI o llama.cpp no están soportados directamente con estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 6bit (este repo) | 7,94B en checkpoint (4B efectivos) | 128K | 6 bits afín, OBS + Gauss-Seidel | HAI-DEF | Hugging Face, MLX |
| nativ-community medgemma-2-E4B-it 6bit | Mismo base | 128K | 6 bits RTN | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it | 4B efectivos | 128K | BF16 | HAI-DEF | Hugging Face, Model Garden |
| google/medgemma-2-26B-A4B-it | 26B MoE (~4B activos) | 256K | BF16 | HAI-DEF | Hugging Face, Model Garden |

La diferencia medible entre las dos cuantizaciones de 6 bits del mismo tamaño es la fidelidad: KL de 0,034923 frente a 0,086856 en WikiText-2 y de 0,023754 frente a 0,070765 en held-out, a favor de la build de Xylolabs.

## Limitaciones y advertencias

- No es un dispositivo médico: la licencia HAI-DEF y la documentación de Google restringen el uso clínico; requiere validación regulatoria y supervisión profesional antes de cualquier aplicación diagnóstica.
- Riesgo de alucinación: como todo LLM, puede generar hallazgos o referencias inexistentes; en dominio médico el coste de un error es alto.
- La cuantización introduce degradación: incluso a 6 bits, la top-1 cae al 93,37% en WikiText-2 frente al BF16 de referencia, según las métricas del autor.
- Idiomas soportados no documentados en la información disponible; no se puede asumir un rendimiento uniforme en castellano.
- Tool calling y comportamiento agéntico no documentados; no conviene asumirlos en producción sin evaluación propia.
- Restricciones de licencia para uso comercial: sujetas a los HAI-DEF Terms of Use de Google, que hay que revisar caso por caso.
- Formato MLX exclusivo de Apple Silicon; no es portable a CUDA sin reconvertir pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria de esta build concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Gemma 4: https://gemma.ai/models/gemma-4/
- Build RTN comparable: https://huggingface.co/nativ-community/medgemma-2-E4B-it-6bit
