# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

MedGemma 2 26B-A4B-it-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal medico MedGemma 2 26B MoE (A4B) desarrollado por Google sobre la arquitectura Gemma 4. El modelo base es un Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones de parametros activos por token, disenado para despliegue en servidores hospitalarios locales y nubes privadas, con una ventana de contexto de hasta 256.000 tokens. Esta version concreta, publicada por Xylolabs, reduce el peso a 12,953 GB manteniendo los codificadores de vision (SigLIP) en BF16 sin cuantizar.

La relevancia de esta ficha radica en que permite ejecutar un modelo medico multimodal de gran tamano en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`, algo inviable con los pesos originales en BF16. La cuantizacion se realiza con OBS (Optimal Brain Surgeries) en dos pasadas con reajuste de escalas y sesgos, y el autor publica metricas de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado.

El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada y genera texto, orientado a tareas clinicas como interpretacion de radiologia, histopatologia y razonamiento medico asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (Gemma 4 26B A4B) mas codificador de vision SigLIP |
| Parametros totales | 26B (segun nomenclatura del modelo base; recuento sin verificar en el repo) |
| Parametros activos | Aproximadamente 4B por token (MoE) |
| Longitud de contexto | Hasta 256.000 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX), con codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (repo de 13,0 GB) |

## Arquitectura y entrenamiento

El modelo base MedGemma 2 26B-A4B-it emplea la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con capas Mixture-of-Experts donde se activan aproximadamente 4.000 millones de parametros por token de un total de 26.000 millones. Incorpora un codificador de vision SigLIP para el procesamiento de imagenes medicas (radiologia 2D y 3D, histopatologia). El post-entrenamiento parte de Gemma 4 y utiliza datos medicos desidentificados y con licencia: texto medico, pares de pregunta-respuesta clinicos, datos EHR basados en FHIR, imagenes de radiologia 2D/3D e imagenes de histopatologia. No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion concretas.

La cuantizacion de Xylolabs aplica OBS en dos pasadas con reajuste de escalas y sesgos, preservando los codificadores de vision y audio en BF16 sin cuantizar. El resultado son pesos de 3 bits compatibles con `mlx-lm` y `mlx-vlm`, con un tamano de 12,953 GB frente a los 27,957 GB de la variante de 8 bits del mismo autor.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto, con pipeline `image-text-to-text`.
- Comprension de imagenes medicas: radiologia 2D y 3D e histopatologia, segun los datos de entrenamiento del modelo base.
- Razonamiento clinico: el modelo base esta disenado para flujos de trabajo clinicos con capacidad de razonamiento, segun la model card de Google.
- Conversacion multi-turno: etiqueta `conversational` y variante instruction-tuned (`-it`).
- Contexto largo: hasta 256.000 tokens en el modelo base, adecuado para historiales clinicos extensos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Interpretacion asistida de radiologia: el modelo recibe una imagen radiologica y un prompt textual para resumir hallazgos (por ejemplo, signos de neumonia), aprovechando el codificador SigLIP en BF16 y la ventana de 256K tokens para incluir historial clinico completo junto a la imagen.
- Analisis de histopatologia: clasificacion y descripcion de laminas histologicas en entornos de laboratorio, con despliegue local en Apple Silicon gracias a los 12,953 GB de pesos cuantizados.
- Resumen de historiales clinicos EHR: con hasta 256.000 tokens de contexto, el modelo puede procesar registros FHIR extensos y generar resumenes estructurados para revision medica.
- Asistente de preguntas y respuestas medicas: la variante instruction-tuned responde consultas clinicas multi-turno, util para formacion de personal sanitario o soporte a decisiones.
- Triage documental en hospitales: procesamiento de informes y notas clinicas en servidores on-premise o nube privada, sin salida de datos a terceros, alineado con el diseno del modelo base para despliegues privados.
- Prototipado en estaciones de trabajo Mac: desarrolladores que necesitan evaluar un modelo medico multimodal de 26B en un portatil o Mac Studio con MLX, sin GPU NVIDIA, usando `mlx-vlm` para inferencia local.
- Generacion de descripciones de imagen para indexacion: etiquetado automatico de estudios de imagen en bases de datos clinicas para busqueda posterior.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL y acuerdo Top-1 frente a BF16, medidas en NVIDIA H200 (PyTorch) sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit (este modelo) | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden fidelidad de la cuantizacion respecto a BF16, no rendimiento de tareas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 13 GB de pesos en disco; en memoria se requiere algo mas por el estado de ejecucion y el codificador de vision en BF16. El repo ocupa 13,0 GB.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). El autor midio las metricas de precision en NVIDIA H200 con PyTorch, pero los pesos publicados son MLX, no compatibles directamente con CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada de 16 GB o superior; con 32 GB o mas hay margen holgado para contexto largo. No es ejecutable en GPUs NVIDIA mediante MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-MLX-3bit | 26B MoE (~4B activos) | 256K (base) | HAI-DEF | MLX, 13,0 GB | Cuantizacion 3 bits con OBS; vision en BF16 |
| Xylolabs medgemma-2-26B-A4B-it-MLX-4bit | 26B MoE (~4B activos) | 256K (base) | HAI-DEF | MLX, 15,3 GB | Mayor fidelidad KL, 2,4 GB adicionales |
| Xylolabs medgemma-2-26B-A4B-it-MLX-8bit | 26B MoE (~4B activos) | 256K (base) | HAI-DEF | MLX, 28,0 GB | Mejor fidelidad, requiere mas memoria |
| google/medgemma-2-26B-A4B-it | 26B MoE (~4B activos) | 256K | HAI-DEF | Pesos originales | Modelo base sin cuantizar |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso esta sujeto a los terminos de Health AI Developer Foundations de Google; es necesario revisar las restricciones para uso comercial y despliegue clinico antes de produccion.
- Modelo medico: no sustituye el juicio clinico; cualquier salida debe ser validada por profesionales sanitarios.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas; la cuantizacion a 3 bits incrementa la divergencia respecto a BF16 (KL de 0,26 en WikiText-2 y acuerdo Top-1 de 79,31 %).
- Idiomas no declarados: no se especifica que idiomas soporta; no asumir cobertura multilingue.
- Cuantizacion agresiva: 3 bits es la variante de menor fidelidad del autor; para tareas sensibles conviene evaluar 4, 6 u 8 bits.
- Formato MLX: no es portable a GPUs NVIDIA sin conversion; el despliegue en servidores CUDA requiere los pesos originales.
- Recuento de parametros sin verificar en el repo: el tamano de 26B proviene de la nomenclatura del modelo base, no de una verificacion del recuento en estos pesos.
- Soporte de tool calling y agentes no confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Arquitectura Gemma 4: https://gemma.ai/models/gemma-4/
