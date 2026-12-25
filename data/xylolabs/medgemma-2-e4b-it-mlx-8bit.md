# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

medgemma-2-E4B-it-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo google/medgemma-2-E4B-it, la variante compacta multimodal de MedGemma 2, entrenada sobre la arquitectura Gemma 4 para comprehension de texto e imagen en el ambito sanitario. La publica el usuario Xylolabs a partir del checkpoint oficial de Google (`394ee9f08c07`) y esta pensada para ejecutarse en hardware de Apple (portatiles y Mac con GPU Apple Silicon) mediante `mlx-lm` y `mlx-vlm`.

El modelo base es un modelo instruido de ~4.000 millones de parametros efectivos, con codificadores de vision y audio, orientado a despliegues en borde y moviles. La cuantizacion aplica OBS en dos pasadas solo al modelo de texto, manteniendo los codificadores de vision y audio en BF16, con un tamano de pesos de 8,89 GB. Segun la model card, la divergencia KL frente al BF16 en respuestas propias es de 0,0006 y la concordancia top-1 del 99,4%.

Su relevancia ahora es doble: MedGemma 2 pasa de preguntas y respuestas multimodales pasivas a modelos con capacidad de razonamiento para flujos clinicos, y esta conversion permite ejecutar esa familia en equipos Apple sin servidor, algo relevante para prototipos clinicos, investigacion y pruebas localizadas con datos sensibles. La licencia, HAI-DEF Terms of Use, restringe usos y exige cumplimiento de la prohibited use policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, sin modificaciones de arquitectura base), con encoder de vision y encoder de audio |
| Parametros totales | No disponible (la model card indica "effective 4B parameters" para la variante E4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (la variante E4B no es MoE; la variante A4B de 26B si es Mixture-of-Experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX, cuantizado con OBS en dos pasadas y refit posterior de escalas y sesgos; encoders de vision y audio en BF16). Hereda tambien variantes MLX de 3, 4 y 6 bits publicadas por el mismo autor |
| Idiomas soportados | No disponibles (los datos de evaluacion del autor incluyen preguntas en ingles y coreano) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin cambios estructurales, segun la model card oficial. MedGemma 2 es una actualizacion de la coleccion MedGemma entrenada para comprehension medica de texto e imagen y se publica en dos checkpoints instruidos: E4B (4B efectivos, multimodal compacto pensado para borde y movil) y A4B (26B Mixture-of-Experts). Esta conversion corresponde a E4B.

La model card del autor de la conversion detalla que la cuantizacion se aplica con OBS en dos pasadas unicamente al modelo de texto, reajustando escalas y sesgos a continuacion, y deixando los codificadores de vision y audio en BF16. El 25 de diciembre de 2026 se publicaron pesos nuevos calibrados sobre un texto mas amplio, con mas codigo y conversaciones. Los detalles concretos sobre volumen de tokens, composicion del corpus, RLHF/DPO o innovaciones de atencion no aparecen en la informacion disponible y se marcan como no disponibles.

## Capacidades

- Generacion de texto y comprension de imagen en una unica entrada (pipeline `image-text-to-text`).
- Modelo instruido (`-it`) para seguir instrucciones conversacionales.
- Razonamiento orientado a flujos clinicos, segun la model card oficial de MedGemma 2.
- Entrada de audio, porque la conversion mantiene un codificador de audio en BF16 (no se detalla su desempeno).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la evaluacion del cuantizador usa ingles y coreano).
- Capacidades especiales: etiquetas think no mencionadas en la model card proporcionada.

## Casos de uso

- Resumen de hallazgos en imagen medica: el modelo recibe una imagen (por ejemplo, una radiografia o una imagen de torax) y un prompt y devuelve un resumen estructurado de hallazgos, como el ejemplo de la model card ("Summarize key imaging findings for pneumonia"); adecuado para prototipos y revision asistida.
- Triage en atencion primaria: consulta conversacional con imagen y texto para priorizar casos por gravedad; util en entornos con poca infraestructura gracias a la variante 4B efectiva.
- Asistente de documentacion clinica: transcripciones de audio y notas pasan por el modelo para generar borradores de informe; la presencia de encoder de audio en BF16 lo hace factible en una sola pasada.
- Educacion medica y simulaciones: generar explicaciones de imagenes y casos para estudiantes en iPad o Mac, ejecutando `mlx-vlm` localmente con `pip install -U mlx-vlm`.
- Investigacion con datos sensibles: ejecucion local en Apple Silicon (8,89 GB de pesos) para que imagenes y notas clinicas no salgan del equipo; sin dependencia de API externa.
- Evaluacion de calidad de cuantizacion: el repo incluye `BENCHMARKS.md` con comparativa 3/4/6/8 bits (KL frente a BF16 y concordancia top-1), util para decidir entre 4,57 GB y 8,89 GB segun el hardware disponible.
- Integracion en pipelines `mlx-lm`/`mlx-vlm`: uso como base de aplicaciones conversacionales multimodal en macOS, con la licencia HAI-DEF aplicando restricciones.

## Benchmarks y rendimiento

La model card publica los resultados de la evaluacion del propio cuantizador frente al modelo BF16, medida en NVIDIA H200 (KL divergence, mayor es peor; top-1 agreement, mayor es mejor):

| Cuantizacion | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL texto held-out (top-1) | Answer check |
|---|---:|---:|---:|---:|---:|
| MLX 3-bit | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) | 7/7 |
| MLX 4-bit | 5,14 GB | 0,0358 (94,4 %) | 0,0313 (92,5 %) | 0,0314 (93,4 %) | 7/7 |
| MLX 6-bit | 7,02 GB | 0,0024 (98,4 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) | 7/7 |
| **MLX 8-bit** | 8,89 GB | **0,0006 (99,4 %)** | **0,0011 (98,6 %)** | **0,0009 (98,8 %)** | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) del modelo base o de la cuantizacion en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 8,89 GB segun la model card del cuantizador (el repo ocupa 17,8 GB, presumiblemente por versiones y artefactos adicionales).
- VRAM/unified memory estimada: no disponible de forma oficial; por el tamano de pesos, se necesitan al menos ~9-12 GB de memoria unificada en Apple Silicon para cargar el modelo 8-bit, mas el overhead de MLX y del codificador de vision/audio en BF16.
- GPU recomendadas: el modelo esta en formato MLX, por lo que el objetivo son chips Apple Silicon (series M). En NVIDIA no aplica de forma nativa; los numeros de precision del autor se midieron en una H200 pero la inferencia del paquete es MLX.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada para la version 8-bit; para equipos mas ajustados el autor publica versiones 4-bit (5,14 GB) y 3-bit (4,57 GB).
- Opciones de despliegue: `mlx-vlm` (recomendado en la model card) y `mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-8bit (esta ficha) | ~4B efectivos | No disponible | KL 0,0006 vs BF16 (99,4 % top-1) | HAI-DEF Terms of Use | Hugging Face, MLX |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | ~4B efectivos | No disponible | KL 0,0358 vs BF16 (94,4 % top-1) | HAI-DEF Terms of Use | Hugging Face, MLX, 5,14 GB |
| google/medgemma-2-E4B-it (BF16) | ~4B efectivos | No disponible | Referencia de la evaluacion anterior | HAI-DEF Terms of Use | Hugging Face |
| MedGemma 2 A4B (26B MoE) | 26B totales, ~4B activos | No disponible | No disponible | HAI-DEF Terms of Use | Model Garden, Hugging Face |

No se dispone de datos de benchmarks publicos que permitan comparar MedGemma 2 E4B con modelos medicos de otros proveedores (por ejemplo, de la familia Llama o Qwen medical), por lo que esa comparativa se marca como no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: HAI-DEF Terms of Use; las restricciones de la seccion 3.2 y la Prohibited Use Policy aplican a cualquier uso o redistribucion. Revisar antes de uso comercial.
- Uso medico: la model card oficial no la presenta como dispositivo medico; no se documenta validacion regulatoria en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; tratandose de un modelo de 4B efectivos para contenido clinico, requiere supervision humana.
- Sesgos conocidos: no disponibles.
- Idiomas: la model card de Google no publica la lista de idiomas soportados; la evaluacion del cuantizador solo cubre ingles y coreano.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de historiales clinicos largos.
- Plataforma: pesos MLX solo ejecutables de forma nativa en Apple Silicon; no son compatibles con runtimes CUDA sin conversion.
- Estado de los artefactos: el repo se actualizo el 25 de diciembre de 2026 con nuevos pesos calibrados; versiones anteriores pueden comportarse de forma distinta.
- Dato del recuento de parametros no verificado: no se debe inferir el tamano del modelo a partir del recuento de parametros del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Run guide del autor: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-8bit/
- Fork de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Variantes alternativas: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit , https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit , https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
