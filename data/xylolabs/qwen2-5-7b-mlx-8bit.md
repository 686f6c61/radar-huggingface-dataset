# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Qwen2.5-7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs especificamente para el framework MLX de Apple. El modelo base Qwen2.5-7B es un transformer decoder-only denso de 7.615.616.512 parametros, entrenado por el equipo Qwen de Alibaba, disenado para generacion de texto, razonamiento, codigo y conversacion multilingue. Esta version cuantizada reduce el peso del modelo a 8,09 GB mediante cuantizacion afina de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B parametros en hardware Apple Silicon con memoria unificada, desde un MacBook Air de 16 GB (con contexto limitado a 8K) hasta un Mac Studio de 256 GB (con contexto completo de 32K). La cuantizacion en 8 bits preserva una fidelidad muy alta respecto al modelo original en BF16: una divergencia KL media de 0,001196 y un 97,73% de acuerdo top-1 en WikiText-2, lo que la hace adecuada para tareas donde la precision es critica.

Xylolabs publica esta version junto a una cuantizacion en 4 bits basada en OBS (Optimal Brain Surgeon) con calibracion Hessiana, ofreciendo al usuario un compromiso entre tamano (4,39 GB frente a 8,09 GB) y fidelidad (91,15% frente a 97,73% de acuerdo top-1). El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun model card; limitado a 8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits afina con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero no se detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 8,1 GB |
| Tamano del modelo cuantizado | 8,09 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen2.5-7B (revision d1497293) |
| Fecha de creacion | 2026-12-03 |
| Fecha de actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B es un transformer decoder-only denso con atencion causal estandar, desarrollado por el equipo Qwen de Alibaba. Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint original. La cuantizacion aplica precision de 8 bits con cuantizacion afina y tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El resultado es un modelo de 8,09 GB que se ejecuta sobre el framework MLX de Apple, optimizado para memoria unificada en chips de la serie M.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Xylolabs documenta el proceso de evaluacion de la cuantizacion mediante divergencia KL media y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada, pero no detalla el proceso de calibracion para la version de 8 bits (si bien menciona calibracion Hessiana OBS para la version de 4 bits). La innovacion tecnica destacable de esta publicacion es la evaluacion rigurosa de la fidelidad de la cuantizacion mediante metricas de divergencia, poco habituales en cuantizaciones de este tipo.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B.
- Razonamiento y matematicas: el modelo base Qwen2.5-7B esta entrenado para tareas de razonamiento aritmetico y logico.
- Generacion de codigo: el modelo base incluye capacidades de programacion en multiples lenguajes.
- Soporte multilingue: el modelo base Qwen2.5 soporta varios idiomas, aunque la lista exacta no se detalla en la informacion proporcionada.
- Tool calling y function calling: capacidad heredada del modelo base Qwen2.5, que incluye soporte para llamada a funciones.
- Razonamiento multi-paso y uso como agente: el modelo base Qwen2.5 esta disenado para tareas agenticas con contexto largo.
- Modo thinking: no disponible en la informacion proporcionada para esta version cuantizada.
- Vision y audio: no disponibles; el modelo base es exclusivamente de texto.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o superior para autocompletar codigo, explicar fragmentos y generar tests, aprovechando los 32K tokens de contexto para incluir varios ficheros del proyecto en el prompt.
- Procesamiento de documentos largos en escritorio: con 32K tokens de contexto en equipos de 24 GB o mas, el modelo puede resumir informes, contratos o articulos extensos sin necesidad de conexion a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Chatbot de atencion al cliente autoalojado: la licencia Apache 2.0 permite integrar el modelo en un servicio de atencion al cliente sin coste de licencia, ejecutandose en un Mac mini o Mac Studio como servidor ligero con contexto suficiente para conversaciones multi-turno.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse desde scripts para generar documentacion, mensajes de commit o parches menores, con la ventaja de que la cuantizacion en 8 bits mantiene un 97,73% de acuerdo top-1 con el modelo original, reduciendo el riesgo de degradacion en tareas sensibles a la precision.
- Prototipado de agentes con tool calling: al heredar el soporte de function calling de Qwen2.5, el modelo puede orquestar llamadas a APIs en un entorno local de desarrollo sobre Apple Silicon, util para pruebas de agentes antes de desplegar en produccion.
- Investigacion y evaluacion de cuantizaciones: el modelo sirve como referencia de fidelidad para comparar tecnicas de cuantizacion (8 bits frente a 4 bits OBS) en tareas de generacion, gracias a las metricas KL y top-1 publicadas por el autor.
- Educacion y experimentacion sin GPU: estudiantes e investigadores sin acceso a GPU dedicada pueden ejecutar un modelo de 7B en un MacBook Air de 16 GB con contexto de 8K, suficiente para ejercicios de prompting y evaluacion basica.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit (Xylolabs) | MLX 4-bit OBS (Xylolabs) |
|---|---|---|
| Tamano | 8,09 GB | 4,39 GB |
| WikiText-2 KL | 0,001196 | 0,03292937666701988 |
| WikiText-2 top-1 | 97,73% | 91,15196078431373% |
| Held-out KL | 0,000872 | 0,015313107529279018 |
| Held-out top-1 | 97,99% | 93,54901960784315% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,09 GB para los pesos en 8 bits, mas overhead de contexto y runtime.
- MacBook Air / Mac mini con 16 GB de memoria unificada: cabe el modelo con contexto de 8K.
- MacBook Pro / Mac mini con 24 GB: contexto completo de 32K.
- MacBook Pro con 36 GB, 48 GB y 64 GB: contexto completo de 32K.
- Mac Studio con 64 GB, 128 GB y 256 GB: contexto completo de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y esta pensado para Apple Silicon; para GPU NVIDIA habria que usar otra cuantizacion del modelo base (GGUF, AWQ, etc.).
- Opciones de despliegue: `mlx_lm.generate` (CLI) y la libreria MLX para Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano cuantizado | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7,6B | 32K | 8,09 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7,6B | 32K | 4,39 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen2.5-7B (BF16) | 7,6B | 32K | ~15 GB (estimado) | Apache 2.0 | safetensors |

La comparacion con otras cuantizaciones del mismo modelo base (GGUF de llama.cpp, AWQ, GPTQ) no esta disponible en la informacion proporcionada. El dato diferencial de esta version frente a la de 4 bits es la fidelidad: 97,73% frente a 91,15% de acuerdo top-1 en WikiText-2, a costa de duplicar el tamano en disco y memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento, no detallados aqui.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion en 8 bits lo preserva casi intacto (97,73% de acuerdo top-1), pero no lo elimina.
- Limitaciones de contexto: en equipos de 16 GB de memoria unificada el contexto se reduce a 8K tokens, la cuarta parte de los 32K del modelo base.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible en la informacion proporcionada; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Dependencia de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es portable a GPU NVIDIA o AMD sin conversion.
- Madurez: el repositorio tiene 62 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopcion amplia ni de validacion independiente de las metricas publicadas.
- Caveat de produccion: las metricas de fidelidad (KL, top-1) son del autor y no han sido replicadas de forma independiente en la informacion disponible; conviene realizar una evaluacion propia en el dominio de uso antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Version 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo (referenciado en la model card)
- Framework MLX: no se proporciona enlace en la informacion disponible
