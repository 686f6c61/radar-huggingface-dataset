# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, perteneciente a la colección MedGemma 2, orientado a comprensión de texto e imagen de dominio médico. Está construido sobre la arquitectura Gemma 4 (transformer decoder-only) sin modificaciones estructurales de la base, y se distribuye como checkpoint instruction-tuned de 4B parámetros efectivos, pensado para despliegues en el borde, móviles y entornos locales con una ventana de contexto de hasta 128K tokens.

Esta ficha corresponde a una cuantización comunitaria de 4 bits realizada por Xylolabs en formato MLX (repo `Xylolabs/medgemma-2-E4B-it-MLX-4bit`), derivada de `google/medgemma-2-E4B-it`. La cuantización aplica OBS en dos pasadas con reajuste de escalas y sesgos, y mantiene los codificadores de visión y audio en BF16 sin cuantizar. El resultado ocupa 5,139 GB y está destinado a ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

Su relevancia actual radica en que permite ejecutar localmente un modelo médico multimodal con capacidad de razonamiento sobre hardware de consumo, manteniendo una fidelidad respecto al modelo BF16 superior al 84 % en Top-1 en las métricas publicadas, a cambio de una fracción del tamaño de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa) |
| Parámetros totales | 4B efectivos (variante E4B); recuento sin verificar en el repo |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantización | 4 bits (MLX), con codificadores de visión y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (repo de 5,2 GB) |

## Arquitectura y entrenamiento

MedGemma 2 se basa en Gemma 4 y conserva su arquitectura decoder-only sin cambios estructurales. La variante E4B sigue el diseño denso de Gemma 4 E4B y se post-entrena sobre Gemma 4 con un conjunto diverso de datos médicos deidentificados y con licencia. La model card upstream menciona que el modelo pasa de respuesta multimodal pasiva a modelos con capacidad de razonamiento, orientados a flujos clínicos reales. El detalle completo de datos de entrenamiento, número de tokens y si hubo RLHF o DPO no está disponible en la información proporcionada.

La cuantización de Xylolabs aplica una metodología específica: preservación multimodal en BF16 para los codificadores de visión y audio, y cuantización OBS en dos pasadas con reajuste de escalas y sesgos. Se ofrecen variantes de 3, 4, 6 y 8 bits, con métricas de divergencia KL y acuerdo Top-1 frente al modelo BF16 medidas en NVIDIA H200 (PyTorch) sobre WikiText-2, chat y texto reservado.

## Capacidades

- Comprensión y generación de texto en dominio médico.
- Comprensión de imagen médica (pipeline `image-text-to-text`), con codificador de visión.
- Soporte de audio, ya que la cuantización preserva un codificador de audio en BF16.
- Razonamiento clínico y respuesta a preguntas multimodales, según la descripción de MedGemma 2.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos.
- Instrucciones conversacionales (checkpoint `-it`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la lectura de imagen médica: el modelo recibe una imagen (radiografía, resonancia) junto con una pregunta en texto y devuelve un resumen de hallazgos, aprovechando el codificador de visión en BF16 y la ventana de 128K tokens para incluir contexto clínico extenso.
- Resumen de historiales clínicos largos: con 128K tokens de contexto, puede procesar informes, notas de evolución y analíticas en una sola pasada y generar un resumen estructurado para revisión humana.
- Triage y orientación clínica en entornos con recursos limitados: al ser un modelo de 4B efectivos ejecutable en local con MLX, puede desplegarse en portátiles Apple Silicon para asistir en consultas sin enviar datos de pacientes a la nube.
- Documentación médica asistida: generación de borradores de informes y notas clínicas a partir de texto e imágenes, con revisión posterior por personal sanitario.
- Educación médica y simulación de casos: generación de explicaciones y preguntas de razonamiento clínico sobre casos multimodales para formación.
- Investigación en salud digital: prototipado de pipelines de visión-lenguaje médico en local, con cuantización de 4 bits para iterar rápidamente en hardware de consumo.
- Procesamiento de audio clínico: el codificador de audio en BF16 permite experimentar con entradas de voz en flujos de documentación, aunque la información disponible no detalla las tareas de audio soportadas.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente al modelo BF16 (divergencia KL y acuerdo Top-1), medidas en NVIDIA H200 con PyTorch:

| Build | Tamaño | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

No se han publicado resultados de benchmarks de tareas médicas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,2 GB y los pesos cuantizados 5,139 GB; la memoria adicional para KV cache depende del contexto usado (hasta 128K tokens), por lo que conviene reservar margen por encima de los pesos.
- Hardware objetivo: Apple Silicon con MLX (`mlx-lm` y `mlx-vlm`); la cuantización está pensada para Mac con memoria unificada.
- GPU recomendadas: no disponible para MLX; las métricas de fidelidad se midieron en NVIDIA H200 con PyTorch, pero los pesos publicados son MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada para contextos cortos; contextos largos requieren más memoria.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 4bit | 4B efectivos | 128K | MLX safetensors, 4 bits | HAI-DEF | Hugging Face (684 descargas) |
| Xylolabs medgemma-2-E4B-it MLX 3bit | 4B efectivos | 128K | MLX safetensors, 3 bits | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 6bit | 4B efectivos | 128K | MLX safetensors, 6 bits | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 8bit | 4B efectivos | 128K | MLX safetensors, 8 bits | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos | 128K | Safetensors BF16 | HAI-DEF | Hugging Face |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | No disponible | HAI-DEF | Google / Hugging Face |

Las variantes de 3, 6 y 8 bits de Xylolabs son las alternativas directas en el mismo formato MLX; la versión BF16 de Google es la referencia de calidad, y el 26B MoE es la variante de mayor escala para servidores on-premise.

## Limitaciones y advertencias

- Uso clínico: es un modelo de asistencia para desarrolladores; no está destinado a diagnóstico o decisión clínica autónoma sin revisión profesional.
- Licencia HAI-DEF: el uso comercial y de producción está sujeto a los términos de Health AI Developer Foundations, que incluyen condiciones específicas y posible proceso de solicitud; conviene revisarlos antes de desplegar.
- Alucinación: como todo modelo generativo médico, puede producir afirmaciones plausibles pero incorrectas; requiere validación humana.
- Idiomas soportados: no disponibles en la información proporcionada, por lo que no se puede garantizar cobertura multilingüe.
- Cuantización de 4 bits: implica una pérdida de fidelidad respecto al BF16 (Top-1 de 84,03 % en WikiText-2 y 84,60 % en held-out); para tareas sensibles puede ser preferible la variante de 6 u 8 bits.
- Restricción de plataforma: los pesos MLX están orientados a Apple Silicon; no son directamente utilizables en CUDA sin conversión.
- Contexto largo: aunque soporta 128K tokens, el consumo de memoria del KV cache crece con el contexto y puede limitar el despliegue en equipos con poca memoria unificada.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte que el recuento no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
