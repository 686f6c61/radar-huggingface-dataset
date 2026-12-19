# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones en el diseño base, entrenado especificamente para comprension de texto e imagen de ambito medico. Se distribuye como un Mixture-of-Experts (MoE) de 26B parametros totales con aproximadamente 4B parametros activos por token, orientado a despliegues en servidores hospitalarios on-premise y nubes privadas, con una ventana de contexto de hasta 256K tokens.

Esta ficha concreta corresponde a la cuantizacion MLX de 8 bits realizada por Xylolabs (`Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit`), derivada de `google/medgemma-2-26B-A4B-it`. La cuantizacion emplea el metodo OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, manteniendo los pesos del codificador de vision SigLIP en BF16 sin cuantizar. El resultado ocupa 27,957 GB y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

La relevancia actual reside en que MedGemma 2 traslada la coleccion MedGemma de un enfoque de respuesta a preguntas multimodal pasiva a modelos con capacidad de razonamiento, disenados para flujos de trabajo clinicos reales. La version 8-bit de Xylolabs ofrece una fidelidad muy alta respecto al modelo BF16 original (87,44% de acuerdo Top-1 en WikiText-2 y 92,26% en chat), lo que la convierte en una opcion practica para investigadores que necesitan evaluar el modelo en hardware Apple sin renunciar a precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts (A4B) |
| Parametros totales | 26B (variante A4B) |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 8 bits (MLX, metodo OBS en dos pasadas); codificador de vision SigLIP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | MLX safetensors (repo de 28,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con diseno Mixture-of-Experts en la variante de 26B, con aproximadamente 4B parametros activos por token. El componente de lenguaje se post-entrena a partir de Gemma 4 utilizando un conjunto diverso de datos medicos anonimizados y con licencia, que incluye texto medico, pares de pregunta-respuesta medicos, datos de historia clinica electronica basados en FHIR, imagenes radiologicas 2D y 3D e imagenes de histopatologia. La informacion sobre el numero exacto de tokens de entrenamiento y la composicion detallada del dataset no esta disponible en la documentacion proporcionada.

La cuantizacion de Xylolabs introduce dos innovaciones tecnicas destacables: la preservacion multimodal en BF16, que mantiene los codificadores de vision y audio sin cuantizar para no degradar la comprension visual, y un esquema de calibracion OBS de dos pasadas con reajuste de escalas y sesgos. Segun las mediciones realizadas en NVIDIA H200 (PyTorch) frente a BF16, la version 8-bit alcanza una divergencia KL de 0,113084 con 87,44% de acuerdo Top-1 en WikiText-2, 0,071283 con 92,26% en chat y 0,097301 con 89,24% en datos held-out.

## Capacidades

- Generacion de texto y razonamiento clinico en dominios medicos.
- Comprension de imagen medica: radiologia 2D y 3D, histopatologia y otras modalidades de imagen.
- Procesamiento de texto medico y datos de historia clinica electronica (FHIR).
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clinicos.
- Soporte multimodal image-text-to-text (pipeline declarado).
- Ventana de contexto extensa de hasta 256K tokens para documentos clinicos largos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos radiologicos: el modelo puede recibir imagenes de radiologia 2D o 3D junto con una indicacion textual y generar un resumen estructurado de los hallazgos clave, aprovechando su entrenamiento especifico en imagenes radiologicas y su ventana de 256K tokens para incorporar historial clinico completo.
- Analisis de histopatologia asistido: integracion en visores de patologia digital para generar descripciones preliminares de laminas y apoyar la priorizacion de casos por parte del patologo, gracias al codificador de vision SigLIP preservado en BF16.
- Asistente de documentacion clinica: procesamiento de notas de evolucion y registros FHIR para generar resumenes de alta, derivaciones o informes estructurados, con el contexto largo permitiendo manejar episodios completos de hospitalizacion.
- Soporte a la decision clinica en servidor hospitalario: despliegue on-premise en servidores privados con la variante MoE de 4B parametros activos, ofreciendo latencia reducida y cumplimiento de requisitos de privacidad al no enviar datos de pacientes a la nube.
- Evaluacion y prototipado en Apple Silicon: investigadores que necesitan probar el modelo en Mac con `mlx-vlm` pueden usar esta cuantizacion 8-bit con una perdida de fidelidad minima (92,26% de acuerdo Top-1 en chat) respecto al BF16 original.
- Educacion medica y simulacion de casos: generacion de preguntas y respuestas razonadas sobre casos clinicos multimodales para plataformas de formacion, aprovechando la capacidad de razonamiento multi-paso introducida en MedGemma 2.
- Procesamiento de literatura medica con imagenes: extraccion y sintesis de informacion de articulos que combinan texto e imagenes, con el contexto de 256K tokens permitiendo ingerir documentos extensos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles corresponden a las metricas de fidelidad de cuantizacion publicadas por Xylolabs, medidas en NVIDIA H200 (PyTorch) frente al modelo BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 27,957 GB en pesos 8-bit; para ejecucion en Apple Silicon se recomienda al menos 32 GB de memoria unificada, y 36-48 GB para margen de contexto largo y KV cache.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1 a M4, especialmente Max y Ultra). Para el modelo BF16 original en PyTorch se citan NVIDIA H200 para mediciones; el despliegue en servidor hospitalario apuntaria a GPUs de datacenter (A100, H100, H200).
- Cabe en consumer GPU: en el ecosistema Apple, si cabe en Mac con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer no aplica directamente por ser formato MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` para Apple Silicon. Para el modelo base en otros entornos, la model card remite a Gemma 4 y a la documentacion de HAI-DEF; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) 8-bit MLX (este) | 26B totales / ~4B activos | 256K | HAI-DEF | Hugging Face (MLX safetensors) |
| MedGemma 2 26B MoE (A4B) 6-bit MLX | 26B totales / ~4B activos | 256K | HAI-DEF | Hugging Face (MLX safetensors) |
| MedGemma 2 26B MoE (A4B) 4-bit MLX | 26B totales / ~4B activos | 256K | HAI-DEF | Hugging Face (MLX safetensors) |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | HAI-DEF | Hugging Face (variante densa para edge) |

La comparativa natural es con las otras cuantizaciones de la misma familia (6-bit, 4-bit y 3-bit), donde la version 8-bit ofrece la mayor fidelidad (92,26% Top-1 en chat) a cambio de un tamano mayor (27,957 GB frente a 15,346 GB en 4-bit). Frente a la variante 4B (E4B), este modelo ofrece contexto cuatro veces mayor (256K frente a 128K) y mayor capacidad de razonamiento, a costa de requisitos de memoria sensiblemente superiores. No se dispone de datos comparativos con modelos medicos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos clinicos, puede heredar sesgos de las poblaciones representadas en dichos datos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido clinicamente incorrecto; la model card enfatiza que esta orientado a desarrolladores y no sustituye el juicio clinico.
- Limitaciones de contexto o idioma: la ventana de 256K tokens es amplia, pero los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: la licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone condiciones especificas para uso comercial y sanitario; es obligatorio revisar los terminos antes de cualquier despliegue en produccion.
- Caveats para produccion: la cuantizacion 8-bit introduce una divergencia KL medible respecto a BF16 (0,113 en WikiText-2); aunque el acuerdo Top-1 es alto, en aplicaciones clinicas criticas conviene validar el comportamiento frente al modelo original. Ademas, el formato MLX limita el despliegue a hardware Apple Silicon, por lo que entornos hospitalarios con GPU NVIDIA requeririan el modelo base en otro formato.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
