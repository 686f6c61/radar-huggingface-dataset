# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

MedGemma 2 E4B-it es la variante compacta multimodal de la coleccion MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en el diseno base. El modelo esta disenado para comprension de texto e imagen de ambito medico, con un tamano efectivo de 4B parametros y una ventana de contexto de hasta 128K tokens, orientado a despliegues en edge, moviles y entornos locales de desarrollo.

Esta ficha corresponde a la cuantizacion MLX de 8 bits publicada por Xylolabs, que mantiene los codificadores de vision y audio en BF16 sin cuantizar y aplica un esquema de cuantizacion OBS de dos pasadas con reajuste de escalas y sesgos. El artefacto pesa 8.887 GB y se distribuye en formato safetensors para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

La relevancia actual radica en que MedGemma 2 traslada la familia MedGemma de responder preguntas de forma pasiva a modelos con capacidad de razonamiento para flujos clinicos reales, tanto en servidores como en dispositivos con recursos limitados. La cuantizacion de 8 bits permite ejecutar el modelo en equipos de consumo con una degradacion medida muy baja respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso), multimodal texto-imagen-audio |
| Parametros totales | 4B efectivos (variante E4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 8 bits (MLX, OBS de dos pasadas); codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), licencia "other" |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

MedGemma 2 E4B-it emplea la arquitectura decoder-only de Gemma 4 en su variante densa E4B, sin cambios estructurales respecto al modelo base. El componente LLM se post-entrena a partir de Gemma 4 usando un conjunto diverso de datos medicos desidentificados y con licencia. La model card upstream no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible.

La cuantizacion de Xylolabs aplica un metodo OBS (Optimal Brain Surrogate) en dos pasadas con reajuste de escalas y sesgos, preservando los codificadores de vision y audio en BF16 para no degradar la entrada multimodal. La evaluacion de precision se realizo en NVIDIA H200 con PyTorch comparando frente a BF16 sobre WikiText-2, chat y texto reservado.

## Capacidades

- Comprension de texto e imagen en ambito medico (pipeline `image-text-to-text`).
- Razonamiento clinico y respuesta a preguntas multimodales, con soporte de modo de razonamiento segun la model card upstream.
- Entrada de audio mediante codificador dedicado (mantenido en BF16 en esta cuantizacion).
- Conversacion multi-turno con ventana de hasta 128K tokens.
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clinicos.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen medica: el modelo puede recibir una radiografia o imagen clinica y generar un resumen estructurado de hallazgos, aprovechando su pipeline image-text-to-text y su contexto de 128K tokens para incluir historial clinico extenso en el prompt.
- Asistente de documentacion clinica: integrado en un flujo local en Apple Silicon, el modelo puede redactar notas clinicas o resumir informes a partir de texto e imagenes adjuntas, con la cuantizacion de 8 bits reduciendo el coste de memoria a 8.887 GB.
- Triage y orientacion en entornos con recursos limitados: su tamano E4B y su despliegue via MLX lo hacen adecuado para dispositivos edge o moviles donde no hay acceso a servidores en la nube.
- Apoyo a la formacion medica: generacion de explicaciones y preguntas de repaso a partir de casos con imagenes, usando el modo de razonamiento para justificar el diagnostico diferencial.
- Procesamiento de informes con contexto largo: la ventana de 128K tokens permite analizar historiales completos de paciente junto con imagenes asociadas en una sola pasada.
- Prototipado de aplicaciones de salud con `mlx-vlm`: el comando de generacion incluido en la model card permite ejecutar pruebas locales rapidas con `python -m mlx_vlm.generate` antes de escalar a produccion.

## Benchmarks y rendimiento

La model card de Xylolabs publica una comparativa de fidelidad frente a BF16 (medida en NVIDIA H200 con PyTorch) entre distintas cuantizaciones MLX del mismo modelo base:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8 bits | 8.887 GB | 0.015266 (95.88%) | 0.005897 (98.12%) | 0.012237 (96.51%) |
| Xylolabs MLX 6 bits | 7.021 GB | 0.034923 (93.37%) | 0.013198 (96.60%) | 0.023754 (94.56%) |
| Xylolabs MLX 4 bits | 5.139 GB | 0.161905 (84.03%) | 0.122656 (88.15%) | 0.160928 (84.60%) |
| Xylolabs MLX 3 bits | 4.568 GB | 0.342485 (76.84%) | 0.341373 (79.71%) | 0.334280 (77.44%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8.9 GB de memoria para los pesos en 8 bits, mas overhead de contexto y activaciones. El artefacto ocupa 8.887 GB en disco.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M-series con memoria unificada). La evaluacion de precision se realizo en NVIDIA H200 con PyTorch, pero la inferencia MLX no se ejecuta en GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada; con 32 GB o mas hay margen amplio para contexto largo (hasta 128K tokens).
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (inferencia); la model card incluye el comando `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-8bit`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 E4B-it (BF16, Google) | 4B efectivos | 128K | HAI-DEF | Hugging Face / Model Garden |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | HAI-DEF | Hugging Face / Model Garden |
| Xylolabs MLX 8 bits (esta ficha) | 4B efectivos, 8 bits | 128K | HAI-DEF | Hugging Face (8.887 GB) |
| Xylolabs MLX 4 bits | 4B efectivos, 4 bits | 128K | HAI-DEF | Hugging Face (5.139 GB) |

La variante 26B MoE ofrece el doble de contexto (256K) y mayor capacidad de razonamiento, pero esta pensada para servidores on-premise o nube privada. Las cuantizaciones MLX de Xylolabs compiten entre si en el eje fidelidad-tamano: la de 8 bits es la mas fiel a BF16 (98.12% Top-1 en chat) y la de 4 bits reduce el peso a 5.139 GB con una caida notable en fidelidad (88.15% Top-1 en chat). No se dispone de comparativas con otros modelos medicos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: propio de modelos generativos en dominio clinico; la model card no cuantifica tasas de alucinacion.
- Limitaciones de contexto o idioma: la ventana es de hasta 128K tokens; los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: HAI-DEF Terms of Use. No es una licencia permisiva estandar; el uso comercial esta sujeto a los terminos de Google para Health AI Developer Foundations, que deben revisarse antes de cualquier despliegue en produccion.
- Caveat de cuantizacion: los codificadores de vision y audio permanecen en BF16, por lo que el artefacto no es completamente de 8 bits y el ahorro de memoria es menor que en una cuantizacion total.
- Despliegue: el formato MLX solo es ejecutable en Apple Silicon; para GPU NVIDIA o entornos Linux sera necesario usar el modelo base en otro formato.
- Advertencia clinica: cualquier uso en contexto medico requiere validacion profesional y no debe emplearse como sustituto del criterio clinico.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Model Garden (Google Cloud): https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Cuantizacion MLX 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Cuantizacion MLX 4 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Cuantizacion MLX 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
