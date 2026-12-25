# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google basado en la arquitectura Gemma 4, especializado en comprensión de texto e imagen de ambito medico. Se distribuye como checkpoint instruido con arquitectura Mixture-of-Experts: 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Esta pensado para despliegues en servidores hospitalarios locales y nubes privadas.

La ficha que nos ocupa, Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit, es una cuantizacion a 4 bits en formato MLX del checkpoint oficial google/medgemma-2-26B-A4B-it, generada mediante cuantizacion OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos. Los pesos del encoder de vision (SigLIP) se mantienen en BF16 sin cuantizar, de modo que la perdida de precision se concentra en el decodificador de lenguaje. El repositorio ocupa 15,4 GB.

Su relevancia practica es doble: por un lado, MedGemma 2 pasa de la respuesta multimodal pasiva a modelos con razonamiento para flujos de trabajo clinicos reales; por otro, la version MLX 4 bits permite ejecutar un modelo de 26B parametros totales en hardware Apple Silicon con un consumo de memoria muy contenido, algo impracticable con los pesos BF16 originales. La licencia es la Health AI Developer Foundations Terms of Use de Google, con restricciones de uso especificas que conviene revisar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts basado en Gemma 4, multimodal (texto + imagen) |
| Parametros totales | 26B (nominal); recuento no verificado por el publicador |
| Parametros activos | Aproximadamente 4B por token (A4B) |
| Longitud de contexto | Hasta 128K tokens en la variante E4B del lanzamiento; dato exacto para A4B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits MLX (OBS, dos pasadas); encoder de vision SigLIP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (other) |
| Formato de pesos | safetensors (MLX), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 sin modificaciones de base, segun indica la model card upstream de Google. El checkpoint A4B es un Mixture-of-Experts de 26B parametros totales con unos 4B activos por token, lo que permite mantener la capacidad de un modelo grande con un coste computacional por token propio de un modelo de 4B. Al ser multimodal image-text-to-text, incorpora un encoder de vision SigLIP; en esta cuantizacion concreta ese encoder se conserva en BF16 porque, como justifica Xylolabs, mantener intactos los encoders de vision y audio minimiza el dano en las capacidades de percepcion. La model card menciona tambien un encoder de audio dentro del metodo de preservacion multimodal, aunque la pipeline declarada del repositorio es image-text-to-text y no se detallan capacidades de audio en la informacion disponible.

El entrenamiento del modelo base lo realiza Google sobre datos medicos; la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. Si se indica que MedGemma 2 esta orientado a razonamiento clinico y que se apoya en feedback de desarrolladores y de investigacion clinica, lo que sugiere ajuste instruido especifico para dominios sanitarios. La cuantizacion de Xylolabs usa cuantizacion OBS en dos pasadas con reajuste posterior de escalas y sesgos; segun su propia medicion en NVIDIA H200 comparando contra BF16 sobre WikiText-2, chat y texto retenido, el 4 bits alcanza divergencia KL de 0,239 sobre WikiText-2 y una tasa de coincidencia top-1 del 80,50 % en ese mismo conjunto.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (image-text-to-text): resumen de hallazgos de imagen, respuesta a preguntas sobre imagenes medicas y descripcion de estudios.
- Razonamiento clinico en varios pasos: la model card upstream describe el paso de pregunta-respuesta multimodal pasiva a modelos con capacidad de razonamiento para flujos de trabajo clinicos.
- Conversacion multi-turno con rol de asistente instruido (pipeline conversational).
- Comprension de texto medico y terminologia especializada.
- Procesamiento con ventana de contexto amplia: la variante E4B del lanzamiento declara hasta 128K tokens.
- Ejecucion local en hardware Apple Silicon mediante MLX y la libreria mlx-vlm.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de thinking mode explicitas con etiquetas think: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Resumen de hallazgos radiologicos en entorno hospitalario: el modelo recibe una imagen de estudio y una peticion en texto y devuelve un resumen estructurado de hallazgos clave, util como borrador para revision profesional.
- Soporte a la documentacion clinica: transcripcion y notas estructuradas con contexto largo, aprovechando la ventana de hasta 128K tokens declarada para la familia, para consolidar historiales extensos.
- Preguntas y respuestas sobre casos clinicos en formacion medica: el modelo actua como asistente instruido que responde a preguntas sobre imagenes y texto de material docente.
- Despliegue en servidores on-premise hospitalarios: la variante MoE A4B reduce el coste por token a nivel de un modelo de 4B activos, lo que hace viable la inferencia en nube privada con requisitos de aislamiento de datos.
- Prototipado local en portatiles Apple Silicon: la cuantizacion MLX 4 bits de 15,4 GB permite probar el flujo completo con mlx-vlm en un Mac antes de escalar a produccion.
- Investigacion sobre cuantizacion multimodal: este repositorio sirve como punto de comparacion frente a las variantes 3, 6 y 8 bits de Xylolabs, con metricas KL publicadas sobre tres conjuntos de evaluacion.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por Xylolabs, medidas en NVIDIA H200 (PyTorch) frente a los pesos BF16 del modelo base:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4 bits | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs MLX 3 bits | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs MLX 6 bits | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs MLX 8 bits | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o similares) ni evaluaciones clinicas en la informacion disponible.

## Requisitos de hardware

- Repositorio de 15,4 GB en 4 bits; el espacio en disco debe contemplar al menos ese tamano mas margen para cache y tokenizer.
- El formato MLX esta pensado para ejecutarse en Apple Silicon (SoC M-series con memoria unificada). Una maquina con 32 GB de memoria unificada deja margen holgado; con 24 GB el margen es ajustado; con 16 GB es muy justo y no recomendado para contextos largos.
- La cuantizacion preserva el encoder de vision en BF16, por lo que el consumo real en inferencia multimodal supera ligeramente la suma de pesos cuantizados.
- En NVIDIA no se ejecuta directamente este repositorio: la variante MLX requiere el runtime de Apple. Para GPU NVIDIA habria que usar el checkpoint original google/medgemma-2-26B-A4B-it o cuantizaciones GGUF/otras.
- Despliegue: mlx-vlm para multimodal y mlx-lm para texto. vLLM, llama.cpp, Ollama y TGI no estan indicados para este formato MLX en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MedGemma 2 26B-A4B-it MLX 4 bits | 26B totales / ~4B activos | Hasta 128K en la familia (A4B sin dato) | MLX safetensors | HAI-DEF | 15,4 GB |
| Xylolabs MedGemma 2 26B-A4B-it MLX 6 bits | 26B totales / ~4B activos | Igual | MLX safetensors | HAI-DEF | 21,6 GB; top-1 86,24 % en WikiText-2 |
| Xylolabs MedGemma 2 26B-A4B-it MLX 8 bits | 26B totales / ~4B activos | Igual | MLX safetensors | HAI-DEF | 28,0 GB; top-1 87,44 % en WikiText-2 |
| google/medgemma-2-26B-A4B-it (BF16) | 26B totales / ~4B activos | Igual | safetensors | HAI-DEF | Modelo base de referencia |
| MedGemma 2 4B (E4B) | 4B efectivos | Hasta 128K declarado | no disponible | HAI-DEF | Variante densa para edge y movil |

No se dispone en la informacion proporcionada de comparativas frente a modelos medicos de terceros (Med-PaLM, BioMistral u otros).

## Limitaciones y advertencias

- Uso clinico: MedGemma es una coleccion de modelos para desarrollo de aplicaciones sanitarias; la model card no lo presenta como dispositivo medico ni como sustituto del criterio profesional.
- Restricciones de licencia: la Health AI Developer Foundations Terms of Use incluye una seccion 3.2 con usos prohibidos vinculante para cualquiera que use o redistribuya los pesos, incluida la politica de uso prohibido enlazada en el repositorio. Es una licencia "other", no una licencia open source permisiva; hay que revisar los terminos antes de cualquier uso comercial.
- La cuantizacion a 4 bits introduce degradacion medible: tasa de coincidencia top-1 del 80,50 % en WikiText-2 y divergencia KL de 0,287 en datos de chat. Para tareas medicas criticas conviene validar contra la variante de mayor precision (6 u 8 bits) o contra BF16.
- Riesgo de alucinacion: no hay evaluaciones clinicas publicadas en la informacion disponible que cuantifiquen la tasa de alucinacion en el dominio medico.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- El repositorio esta especializado en ejecucion MLX; no es portable a otros runtimes sin reconvertir los pesos.
- El recuento de parametros de 26B no ha sido verificado por el publicador, segun la propia plataforma.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue completa.
- La cuantizacion 4 bits MLX fue evaluada en NVIDIA H200 con PyTorch contra BF16 y no se reportan metricas de tarea ni de rendimiento en Apple Silicon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Run guide de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-4bit/
- Repositorio mlx-vlm usado: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Tabla completa de comparativas: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Coleccion de Google en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
