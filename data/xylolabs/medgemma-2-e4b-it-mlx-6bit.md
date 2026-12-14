# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google especializado en comprensión de texto e imagen de ambito medico, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. La variante E4B es un modelo denso de aproximadamente 4.000 millones de parametros efectivos, pensado para despliegues en el borde, moviles y entornos locales, con una ventana de contexto de hasta 128.000 tokens. Forma parte de la coleccion MedGemma 2, que tambien incluye una variante MoE de 26.000 millones de parametros con unos 4.000 millones activos por token (A4B) orientada a servidores hospitalarios y nube privada.

El modelo que documenta esta ficha es la cuantizacion MLX de 6 bits publicada por Xylolabs a partir de `google/medgemma-2-E4B-it`, empaquetada para las librerias `mlx-lm` y `mlx-vlm` de Apple Silicon. La cuantizacion emplea un metodo OBS de dos pasadas con reajuste de escalas y sesgos, y conserva los codificadores de vision y audio en BF16 sin cuantizar. El resultado ocupa 7,021 GB y mantiene una fidelidad alta respecto al modelo BF16 original segun las metricas de divergencia KL publicadas por el autor de la cuantizacion.

Es relevante ahora porque traslada un modelo medico multimodal con capacidad de razonamiento a hardware de consumo Apple, algo que hasta hace poco requeria GPU de centro de datos. El modelo base esta entrenado sobre datos medicos desidentificados y con licencia, incluyendo texto clinico, pares pregunta-respuesta, datos EHR basados en FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia, dermatologia y audio medico en el caso de la variante 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), denso en la variante E4B |
| Parametros totales | no disponible (el autor indica "effective 4B parameters" para el modelo base) |
| Parametros activos | no aplica (variante densa; la variante A4B es la MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 6 bits (esta publicacion); el autor ofrece tambien 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX), vision y audio en BF16 |

## Arquitectura y entrenamiento

El modelo base sigue el diseno Gemma 4 E4B: un transformer decoder-only denso sin modificaciones arquitectonicas respecto a la base. A diferencia de MedGemma 1 y 1.5, que usaban un codificador de vision derivado de MedSigLIP, MedGemma 2 emplea los codificadores de vision nativos de Gemma 4 sin preentrenamiento medico adicional del codificador. El postentrenamiento del componente LLM parte de Gemma 4 y utiliza un conjunto diverso de datos medicos desidentificados y con licencia: texto medico, pares de pregunta-respuesta clinicos, datos EHR en formato FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia, dermatologia, documentos medicos y, solo en la variante 4B, audio medico. La model card no detalla el numero de tokens de entrenamiento ni si se aplico RLHF o DPO de forma explicita.

La publicacion de Xylolabs anade una capa de cuantizacion sobre ese modelo: pesos de 6 bits obtenidos mediante un metodo OBS (Optimal Brain Surgeon) de dos pasadas con reajuste de escalas y sesgos, manteniendo los codificadores de vision y audio en BF16 sin cuantizar. El autor reporta que la fidelidad se midio en una H200 con PyTorch comparando contra el BF16 en WikiText-2, chat y texto reservado, con divergencias KL de 0,034923 en WikiText-2, 0,013198 en chat y 0,023754 en texto reservado, y precisiones top-1 de 93,37 %, 96,60 % y 94,56 % respectivamente.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, con modo de razonamiento segun la model card del modelo base.
- Comprension de imagen medica: radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia.
- Procesamiento de audio medico en la variante 4B (los pesos de audio se conservan en BF16 en esta cuantizacion).
- Entrada multimodal imagen-texto para tareas de pregunta-respuesta y resumen de hallazgos.
- Conversacion multi-turno con ventana de hasta 128.000 tokens.
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clinicos, segun la model card del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos radiologicos: el modelo recibe una imagen de radiologia junto con el informe textual y genera un resumen estructurado de los hallazgos, aprovechando el codificador de vision nativo de Gemma 4 conservado en BF16 para no degradar la representacion visual.
- Apoyo a la lectura de histopatologia en local: al caber en 7,021 GB, puede ejecutarse en un portatil Apple Silicon para preanalizar laminas digitalizadas y generar descripciones preliminares que el patologo revisa.
- Triaje de consultas clinicas con contexto largo: con 128.000 tokens de ventana puede procesar historiales EHR extensos en formato FHIR y responder preguntas sobre el caso sin truncar el contexto.
- Documentacion medica asistida: extraccion de entidades y resumen de documentos clinicos heterogeneos (informes, notas de evolucion) en un pipeline local sin enviar datos a la nube, lo que simplifica el cumplimiento de privacidad.
- Formacion y simulacion clinica: generacion de casos de estudio y preguntas de evaluacion a partir de imagenes y texto de referencia, con la ventaja de que el modelo es ejecutable en el dispositivo del estudiante.
- Prototipado rapido en macOS: uso de `mlx-vlm` para validar ideas de producto medico multimodal antes de escalar a la variante 26B MoE en servidores on-premise.
- Asistencia dermatologica de primera linea: analisis de imagenes dermatologicas con generacion de descripciones y recomendaciones de derivacion, siempre como herramienta de apoyo y no de diagnostico autonomo.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad respecto al BF16, no benchmarks de tareas clinicas:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Texto reservado KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6 bits | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| Xylolabs 3 bits | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs 4 bits | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| Xylolabs 8 bits | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 7,021 GB solo para los pesos; en la practica conviene reservar entre 9 y 12 GB para el contexto y los buffers de inferencia.
- Plataforma objetivo: Apple Silicon con memoria unificada, dado que el formato es MLX. No es compatible de forma nativa con CUDA.
- GPU recomendadas: chips Apple M-series con 16 GB o mas de memoria unificada; un M1/M2/M3/M4 Pro o Max ofrece margen comodo para contexto largo.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no esta pensado para GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` son las librerias soportadas segun la model card. vLLM, llama.cpp, Ollama y TGI no estan indicados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B IT (esta cuantizacion, 6 bits) | efectivo 4B | 128K | MLX safetensors | HAI-DEF | Hugging Face |
| MedGemma 2 E4B IT (BF16, Google) | efectivo 4B | 128K | safetensors | HAI-DEF | Hugging Face y Model Garden |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | safetensors | HAI-DEF | Hugging Face y Model Garden |
| MedGemma 1.5 (variantes previas) | no disponible | no disponible | safetensors | HAI-DEF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una herramienta de apoyo a desarrolladores y no un dispositivo medico; no debe usarse para diagnostico o decision clinica autonoma sin validacion y supervision profesional.
- La licencia HAI-DEF impone terminos especificos de uso; es necesario revisar las condiciones antes de cualquier despliegue comercial.
- La cuantizacion de 6 bits introduce una divergencia medible respecto al BF16 (KL de 0,034923 en WikiText-2), aceptable para prototipado pero a validar en cada caso de uso clinico.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en contexto medico.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card del modelo base no los detalla en el extracto.
- Idiomas soportados no especificados, lo que impide garantizar calidad fuera del ingles sin evaluacion previa.
- El formato MLX limita el despliegue a hardware Apple Silicon; para servidores NVIDIA hay que recurrir a los pesos originales en safetensors.
- No se han publicado benchmarks de tareas clinicas para esta cuantizacion, por lo que la calidad real en tareas medicas debe medirse de forma local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantizacion de 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Cuantizacion de 4 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Cuantizacion de 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
