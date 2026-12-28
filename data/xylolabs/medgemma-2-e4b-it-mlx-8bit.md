# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

MedGemma 2 E4B IT MLX 8-bit es una cuantizacion de 8 bits en formato MLX de `google/medgemma-2-E4B-it`, el checkpoint multimodal de instrucciones de 4 000 millones de parametros de la coleccion MedGemma 2 de Google. El modelo original esta construido sobre la arquitectura Gemma 4 sin modificaciones en la base y esta especializado en comprension de texto e imagenes de ambito sanitario. Esta version concreta la publica Xylolabs (Jiyong Youn / hletrd) para su uso en `mlx-lm` y `mlx-vlm` sobre hardware Apple Silicon.

La cuantizacion emplea OBS en dos pasadas con reajuste posterior de escalas y sesgos, y mantiene los codificadores de vision y audio en BF16. Segun la model card del autor, el resultado presenta una divergencia KL de 0,0006 frente al modelo BF16 en respuestas propias (99,4 % de coincidencia top-1) y ocupa 8,89 GB en disco. La relevancia inmediata es practica: permite ejecutar localmente sobre un Mac un modelo clinico multimodal y de razonamiento que, en su forma original, esta pensado para despliegues de servidor.

El modelo base forma parte de Health AI Developer Foundations (HAI-DEF) y se distribuye bajo los terminos de uso de Google para dicha familia, con restricciones de uso recogidas en la seccion 3.2 y en la Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (texto, vision y audio); sin modificaciones sobre la base de Gemma 4 |
| Parametros totales | No disponible (el ID indica variante E4B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible (variante densa segun la nomenclatura E4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en MLX para el modelo de texto; codificadores de vision y audio en BF16. Existen variantes publicadas de 3, 4 y 6 bits |
| Idiomas soportados | No disponibles en la ficha; la evaluacion del autor usa preguntas en ingles y coreano |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 multimodal de instrucciones con capacidades de texto, vision y audio, entrenado por Google sobre datos medicos y ajustado para comprehension de texto e imagen en el ambito de la salud. La variante E4B corresponde al checkpoint denso de 4 000 millones de parametros, mientras que la otra variante de la coleccion, A4B, es un Mixture-of-Experts de 26 000 millones de parametros totales. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La parte diferencial de esta publicacion es la cuantizacion: Xylolabs aplica OBS en dos pasadas sobre el modelo de texto y reajusta despues escalas y sesgos, dejando los codificadores de vision y audio en BF16 para no degradar la entrada multimodal. El autor documenta una divergencia KL de 0,0006 y una coincidencia top-1 del 99,4 % en respuestas propias, del 98,6 % en WikiText-2 y del 98,8 % en texto reservado, medidas en una NVIDIA H200 frente al modelo BF16.

## Capacidades

- Generacion de texto conversacional con instrucciones en un checkpoint ajustado para el dominio medico.
- Comprension de imagenes de ambito sanitario (pipeline `image-text-to-text`), con el codificador de vision mantenido en BF16.
- Entrada de audio mediante el codificador correspondiente, tambien en BF16.
- Razonamiento multimodal orientado a flujos de trabajo clinicos, segun la model card del modelo base.
- Capacidad multilingue: la evaluacion del autor incluye preguntas en ingles y coreano; no se publica la lista completa de idiomas.
- Soporte de `mlx-lm` y `mlx-vlm` como librerias de inferencia en Apple Silicon.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento por etiquetas think.

## Casos de uso

- Resumen de hallazgos de imagen medica: la model card propone literalmente resumir hallazgos de imagen asociados a neumonia; el modelo recibe imagen y prompt en texto y devuelve un resumen estructurado.
- Prototipado clinico en local sobre Mac: al estar cuantizado en MLX, permite a un equipo de investigacion validar flujos multimodales sin enviar datos de pacientes a un servidor externo.
- Asistencia a la redaccion de informes radiologicos: generacion de borradores a partir de la imagen y de un prompt con el contexto del estudio, con revision humana posterior obligatoria.
- Investigacion academica en salud digital: evaluacion de modelos multimodales abiertos en conjuntos de preguntas medicas en varios idiomas, aprovechando la disponibilidad de variantes de 3, 4, 6 y 8 bits para comparar el compromiso precision/memoria.
- Sistemas de triaje o clasificacion de imagenes clinicas en entornos con hardware limitado: la variante de 3 bits (4,57 GB) permite desplegar en equipos con poca memoria a costa de una KL de 0,1411 y un 88,4 % de coincidencia top-1.
- Educacion y formacion medica: generacion de explicaciones sobre casos con imagen de apoyo, integradas en herramientas de estudio sobre portatil.
- Transcripcion y analisis de audio clinico: el codificador de audio permite procesar notas de voz o grabaciones de consulta en BF16 junto con el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Variante | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL texto reservado (top-1) |
|---|---:|---:|---:|---:|
| MLX 3 bits | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) |
| MLX 4 bits | 5,14 GB | 0,0358 (94,4 %) | 0,0313 (92,5 %) | 0,0314 (93,4 %) |
| MLX 6 bits | 7,02 GB | 0,0024 (98,4 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) |
| MLX 8 bits | 8,89 GB | 0,0006 (99,4 %) | 0,0011 (98,6 %) | 0,0009 (98,8 %) |

Las mediciones se realizaron en una NVIDIA H200 tomando como referencia las respuestas BF16 a 120 preguntas en ingles y coreano. No hay datos de rendimiento clinico ni de evaluaciones comparativas frente a otros modelos medicos.

## Requisitos de hardware

- Memoria para inferencia: el repositorio ocupa 8,9 GB y la model card indica 8,89 GB para la variante de 8 bits; la de 6 bits ocupa 7,02 GB, la de 4 bits 5,14 GB y la de 3 bits 4,57 GB. El recuento de parametros no esta verificado, por lo que no se infiere el uso de VRAM a partir del mismo.
- Entorno objetivo: MLX requiere Apple Silicon (macOS). No es ejecutable directamente sobre CUDA sin reconversion.
- GPU recomendadas: no disponibles para MLX; la model card cita una NVIDIA H200 solo para las mediciones de comparacion, no para la inferencia de estas cuantizaciones.
- Cabe en equipos Apple Silicon con memoria unificada suficiente para 8,9 GB de pesos mas el contexto y las activaciones; las variantes de 4 y 6 bits son las recomendadas implicitamente para configuraciones con menos memoria, segun el propio autor.
- Despliegue: `mlx-lm` y `mlx-vlm` (`python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-8bit`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 8-bit | variante E4B, cuantizada a 8 bits | no disponible | MLX safetensors | HAI-DEF Terms of Use | 8,89 GB, KL 0,0006 frente a BF16 |
| Xylolabs medgemma-2-E4B-it MLX 6-bit | variante E4B, 6 bits | no disponible | MLX safetensors | HAI-DEF Terms of Use | 7,02 GB, KL 0,0024 |
| Xylolabs medgemma-2-E4B-it MLX 4-bit | variante E4B, 4 bits | no disponible | MLX safetensors | HAI-DEF Terms of Use | 5,14 GB, KL 0,0358 |
| google/medgemma-2-E4B-it | variante E4B | no disponible | safetensors | HAI-DEF Terms of Use | modelos base BF16 del que derivan las cuantizaciones |
| MedGemma 2 A4B | 26B MoE, 4B activos | no disponible | no disponible | HAI-DEF Terms of Use | variante Mixture-of-Experts de la misma coleccion |

No se dispone en la informacion proporcionada de datos comparativos frente a otros modelos medicos multimodales de terceros.

## Limitaciones y advertencias

- Restricciones de licencia: los pesos se rigen por los Health AI Developer Foundations Terms of Use, con las limitaciones de uso del apartado 3.2 y la Prohibited Use Policy de Google. Cualquier uso o redistribucion debe cumplirlas.
- Uso clinico: se trata de un modelo para construccion de aplicaciones; no sustituye el juicio de un profesional sanitario y requiere validacion regulatoria en cualquier despliegue real.
- Sesgos: no se publica informacion sobre sesgos demograficos, de idioma ni de poblacion en la informacion disponible.
- Alucinacion: aunque la fidelidad de la cuantizacion a BF16 es muy alta (99,4 % top-1 en respuestas propias), no se documenta evaluacion de exactitud factual o clinica del modelo base en esta ficha.
- Idioma: no se publica lista de idiomas soportados; la cuantizacion se calibro con ingles y coreano, de modo que el comportamiento en castellano no esta verificado por el autor.
- Futuras ejecuciones: la model card indica que el 25 de diciembre de 2026 se reemplazaron los dos shards de pesos y que la top-1 en WikiText-2 empeoro ligeramente; conviene descargar la version actualizada.
- Entorno: la cuantizacion es especifica de MLX, por lo que no es portable a entornos CUDA sin reconvertir pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion HAI-DEF de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio medgemma en GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden de Google Cloud: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
