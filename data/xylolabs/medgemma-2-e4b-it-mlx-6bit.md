# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

medgemma-2-E4B-it-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo google/medgemma-2-E4B-it, un modelo multimodal de dominio medico desarrollado por Google sobre la arquitectura Gemma 4. El paquete lo publica Xylolabs y esta pensado para ejecutarse en Apple Silicon mediante las librerias mlx-lm y mlx-vlm, con pesos cuantizados a 6 bits y los codificadores de vision y audio conservados en BF16 sin cuantizar.

El modelo base es la variante E4B (4B parametros efectivos) de MedGemma 2, disenada para despliegues en el borde, moviles y entornos locales, con una ventana de contexto de hasta 128K tokens. MedGemma 2 se orienta a flujos de trabajo clinicos reales, pasando de la respuesta pasiva a preguntas multimodales a modelos con capacidad de razonamiento sobre texto medico, imagenes 2D y 3D de radiologia, histopatologia, oftalmologia y dermatologia.

La relevancia de esta ficha concreta radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo (Mac con Apple Silicon) de un modelo medico de referencia, con datos de fidelidad frente a BF16 medidos en WikiText-2, chat y texto reservado. El repositorio ocupa 7,1 GB y registra 513 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa) con codificadores de vision y audio |
| Parametros totales | 4B efectivos (variante E4B); recuento exacto no disponible |
| Parametros activos | No aplica (variante densa E4B) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 6 bits (MLX), con codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

MedGemma 2 se construye sobre Gemma 4 sin modificaciones en la arquitectura base. La variante E4B sigue el diseno denso de Gemma 4 E4B y combina un LLM decoder-only con codificadores multimodales de vision y audio. En esta cuantizacion concreta, los pesos del LLM se comprimen a 6 bits mediante un metodo de cuantizacion OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, mientras que los codificadores de vision y audio permanecen en BF16 para preservar la calidad multimodal.

El post-entrenamiento del LLM parte de Gemma 4 y utiliza un conjunto diverso de datos medicos desidentificados y con licencia: texto medico, pares de pregunta-respuesta medicos, datos de historia clinica electronica basados en FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto medico y respuesta a preguntas clinicas.
- Comprension de imagenes medicas: radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia.
- Procesamiento de audio (codificador de audio presente en el modelo base).
- Razonamiento multimodal orientado a flujos clinicos.
- Capacidad de instrucciones (variante -it).
- Ventana de contexto de hasta 128K tokens para historiales clinicos extensos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de lectura de imagenes radiologicas en local: el modelo puede recibir una radiografia o imagen 2D/3D y generar un resumen de hallazgos, ejecutandose en un Mac con Apple Silicon gracias a la cuantizacion MLX de 6 bits y a los codificadores de vision en BF16.
- Apoyo a la documentacion clinica: con 128K tokens de contexto, el modelo puede procesar historiales extensos y resumir notas de evolucion o informes de alta en un entorno privado sin salida a la nube.
- Analisis de histopatologia y dermatologia en investigacion: permite prototipar pipelines de clasificacion y descripcion de imagenes medicas en estaciones de trabajo locales para validacion preliminar.
- Triage y preguntas frecuentes en entornos sanitarios: la variante instruct permite gestionar conversaciones multi-turno sobre sintomas o procedimientos, siempre con supervision humana.
- Desarrollo de aplicaciones de salud en el borde: integracion via mlx-vlm en aplicaciones macOS o iOS para demostraciones y pruebas de concepto con datos sensibles que no deben salir del dispositivo.
- Formacion medica y simulacion: generacion de explicaciones sobre casos clinicos e imagenes de apoyo para estudiantes, aprovechando el razonamiento multimodal del modelo.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a fidelidad de la cuantizacion frente a BF16, medidos en NVIDIA H200 (PyTorch), no a benchmarks de tareas clinicas.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit | 7,021 GB | 0,034923 (93,37 %) | 0,013198 (96,60 %) | 0,023754 (94,56 %) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84 %) | 0,341373 (79,71 %) | 0,334280 (77,44 %) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03 %) | 0,122656 (88,15 %) | 0,160928 (84,60 %) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88 %) | 0,005897 (98,12 %) | 0,012237 (96,51 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 7,1 GB, por lo que se recomienda al menos 8 GB de memoria unificada libre para los pesos, con margen adicional para el contexto y las activaciones (estimacion orientativa; no confirmada en la informacion proporcionada).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el modelo esta empaquetado para MLX, por lo que no esta pensado para GPU NVIDIA en su formato actual.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-vlm y mlx-lm (libreria mlx). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-6bit | 4B efectivos (E4B) | 128K | 6 bits MLX | HAI-DEF | Hugging Face (MLX) |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | 4B efectivos (E4B) | 128K | 8 bits MLX | HAI-DEF | Hugging Face (MLX) |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | 4B efectivos (E4B) | 128K | 4 bits MLX | HAI-DEF | Hugging Face (MLX) |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos (E4B) | 128K | BF16 | HAI-DEF | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros modelos medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo medico entrenado con datos clinicos, es previsible que herede sesgos de las poblaciones representadas en esos datos.
- Riesgo de alucinacion: presente como en cualquier LLM; en dominio clinico requiere validacion por profesionales sanitarios antes de cualquier uso real.
- Limitaciones de contexto o idioma: contexto de hasta 128K tokens; los idiomas soportados no estan indicados, por lo que no se garantiza un rendimiento multilingue uniforme.
- Restricciones de licencia: la licencia health-ai-developer-foundations (HAI-DEF Terms of Use) impone condiciones especificas para uso comercial y clinico; es obligatorio revisar los terminos antes de desplegar.
- Caveat de cuantizacion: la cuantizacion a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,034923 en WikiText-2 y 93,37 % de acuerdo Top-1), por lo que en aplicaciones sensibles conviene evaluar la variante de 8 bits.
- Caveat de plataforma: el paquete esta empaquetado para MLX y Apple Silicon; no es directamente utilizable en entornos CUDA sin reconversion.
- Uso clinico: el modelo no sustituye el juicio de un profesional sanitario y no debe emplearse como dispositivo medico sin las certificaciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4 model card: https://gemma.ai/models/gemma-4/model-card/
- MedGemma 1.5 model card: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- MedGemma 1 model card: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
