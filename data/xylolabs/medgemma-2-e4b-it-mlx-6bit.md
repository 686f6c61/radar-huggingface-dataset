# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

MedGemma 2 E4B-it es la variante multimodal compacta de la coleccion MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales de base. Se trata de un modelo denso de 4B parametros efectivos, orientado a despliegues en dispositivos locales, moviles y entornos con recursos limitados, con una ventana de contexto de hasta 128K tokens y capacidad de comprension de texto e imagen (pipeline `image-text-to-text`).

La ficha corresponde a la cuantizacion de 6 bits en formato MLX publicada por Xylolabs, derivada del checkpoint original `google/medgemma-2-E4B-it`. El proceso emplea cuantizacion OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, manteniendo los codificadores de vision y audio en BF16 sin cuantizar. El resultado ocupa 7,021 GB en disco y esta pensado para `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

Su relevancia actual radica en que permite ejecutar un modelo medico multimodal de razonamiento en equipos de consumo, con una perdida de fidelidad frente a BF16 medida en KL de 0,034923 sobre WikiText-2 y un 93,37 % de acuerdo Top-1, lo que lo situa como una opcion practica para prototipado clinico local sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso), multimodal con codificadores de vision y audio |
| Parametros totales | 4B efectivos (variante E4B); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion OBS); el repo ofrece tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (codificadores de vision y audio en BF16) |

## Arquitectura y entrenamiento

El modelo sigue el diseno denso Gemma 4 E4B, un transformer decoder-only sin cambios arquitectonicos respecto a la base Gemma 4. El componente de lenguaje fue post-entrenado a partir de Gemma 4 sobre un conjunto diverso de datos medicos desidentificados y con licencia, segun indica la model card original. El modelo incorpora codificadores multimodales de vision y audio que, en esta cuantizacion de Xylolabs, se conservan integramente en BF16 para no degradar la percepcion visual y auditiva.

La cuantizacion aplicada por Xylolabs utiliza OBS en dos pasadas con reajuste posterior de escalas y sesgos, y se evaluo en NVIDIA H200 (PyTorch) comparando frente a BF16 en WikiText-2, conversacion y texto reservado. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en el dominio medico, con modo de razonamiento orientado a flujos clinicos reales.
- Comprension de imagen (image-text-to-text): interpretacion de hallazgos de imagen medica, resumenes de estudios y respuesta a preguntas sobre imagenes.
- Entrada de audio mediante codificador dedicado, segun los tags del repositorio (`mlx-vlm`, codificadores de audio en BF16).
- Conversacion multi-turno con ventana de contexto de hasta 128K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo se presenta como "reasoning-capable", pero no se detallan mecanismos especificos de agentes.
- Etiquetas think: no se mencionan en la model card disponible.

## Casos de uso

- Asistencia en interpretacion de imagen medica en local: el modelo acepta imagen y texto y puede resumir hallazgos (por ejemplo, "Summarize key imaging findings for pneumonia") directamente en un portatil Apple Silicon con `mlx-vlm`, sin enviar datos a la nube.
- Prototipado clinico en entornos con recursos limitados: gracias a sus 4B parametros efectivos y 7,021 GB en 6 bits, cabe en un Mac con 16 GB de memoria unificada, lo que permite iterar sobre casos de uso medicos sin GPU dedicada.
- Documentacion clinica asistida: con 128K tokens de contexto puede procesar historiales extensos, informes y notas de evolucion en una sola pasada para generar resumenes estructurados.
- Triage y preguntas frecuentes sanitarias: conversacion multi-turno sobre sintomas o procedimientos, con la salvedad de que requiere supervision profesional y no sustituye diagnostico.
- Analisis multimodal de informes con imagenes adjuntas: combinacion de texto de historia clinica e imagenes de estudio para generar borradores de informe que un profesional revisa.
- Investigacion en IA medica: punto de partida cuantizado para experimentos de evaluacion de sesgos, calibracion o comparativas de cuantizacion (3/4/6/8 bits) en hardware de consumo.
- Despliegue en movilidad o edge: el diseno E4B esta orientado explicitamente a despliegues en moviles y dispositivos locales, util para aplicaciones de campo o entornos sin conectividad.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo Top-1), medidos en NVIDIA H200 con PyTorch:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 7,1 GB; con overhead de ejecucion en MLX se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon para contexto moderado, y mas si se usa la ventana completa de 128K tokens.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4) con memoria unificada suficiente, dado que el formato es MLX. No es ejecutable directamente en CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama media y alta; no en GPUs NVIDIA de consumo en su formato nativo MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (este, 6 bits MLX) | 4B efectivos | 128K | 6 bits MLX, 7,021 GB | HAI-DEF Terms of Use | Hugging Face (Xylolabs) |
| MedGemma 2 E4B-it (4 bits MLX) | 4B efectivos | 128K | 4 bits MLX, 5,139 GB | HAI-DEF Terms of Use | Hugging Face (Xylolabs) |
| MedGemma 2 E4B-it (8 bits MLX) | 4B efectivos | 128K | 8 bits MLX, 8,887 GB | HAI-DEF Terms of Use | Hugging Face (Xylolabs) |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | No disponible | HAI-DEF Terms of Use | Hugging Face / Google |

La comparativa con modelos de otras familias (por ejemplo, otros modelos medicos multimodales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al estar entrenado con datos medicos, cabe esperar sesgos de poblacion y de dominio clinico no cuantificados.
- Riesgo de alucinacion: presente como en cualquier LLM; en dominio medico el riesgo es critico y exige revision profesional.
- Limitaciones de contexto o idioma: el contexto maximo es de 128K tokens; los idiomas soportados no estan disponibles, por lo que no se garantiza cobertura multilingue.
- Restricciones de licencia: la licencia HAI-DEF Terms of Use impone condiciones especificas para uso en salud; es obligatorio revisar los terminos antes de cualquier uso comercial o clinico.
- Caveat de cuantizacion: la variante de 6 bits pierde fidelidad frente a BF16 (KL 0,034923 en WikiText-2, 93,37 % Top-1); para tareas sensibles puede ser preferible la variante de 8 bits.
- Compatibilidad: el formato MLX limita el despliegue a hardware Apple Silicon; no es un artefacto portable a CUDA sin conversion.
- Estado del recuento de parametros: el recuento indicado por Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Uso clinico: el modelo es una herramienta de apoyo para desarrolladores; no esta destinado a diagnostico autonomo ni a decision clinica sin supervision.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
