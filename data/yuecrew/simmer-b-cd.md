# YueCrew/simmer-b-cd

## Resumen

Simmer-B (variante `cd`, "cooldown") es un codificador multimodal video-texto desarrollado por YueCrew y presentado en el articulo *Simmer: A Scalable Pretraining Recipe for Video-Text Encoders* (NeurIPS 2026). El modelo proyecta videos (16 fotogramas a 256x256) y textos a un espacio latente comun para tareas de recuperacion cruzada (*video-text retrieval*) y similitud semantica.

Su arquitectura combina un codificador de imagen congelado, SigLIP2-B/16-256 (no incluido en el repositorio, se descarga desde su publicacion oficial), con un codificador de texto derivado de Gemma 3 270M y un total de 350.048.770 parametros. Se preentrena con leyendas sinteticas de videos de InternVid y se remata con una fase de *cooldown* sobre leyendas de Molmo2-Cap.

Es relevante porque propone una receta de preentrenamiento escalable para codificadores video-texto (el articulo los presenta como una receta reproducible con pesos en JAX) y porque el modelo alcanza un promedio de 57,1 R@1 en recuperacion zero-shot sobre siete conjuntos de datos. Su licencia es mixta: Apache 2.0 para la mayor parte de los pesos y condiciones de Gemma para el codificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador video-texto dual: codificador de imagen congelado SigLIP2-B/16-256 + codificador de texto basado en Gemma 3 270M modificado |
| Parametros totales | 350.048.770 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto parte de Gemma 3 270M) |
| Licencia | Apache 2.0, salvo los tensores `text.encoder.*`, sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (JAX) |

Entrada de video segun el ejemplo de uso: 16 fotogramas a 256x256.

## Arquitectura y entrenamiento

El modelo es un codificador dual para recuperacion video-texto. La rama de vision reutiliza SigLIP2-B/16-256 congelado y la rama de texto parte de Gemma 3 270M, que fue entrenada y modificada para tareas de recuperacion. Ambos flujos se proyectan a un espacio compartido mediante `similarity`, que calcula la puntuacion entre videos y leyendas.

El preentrenamiento usa leyendas sinteticas de videos de `OpenGVLab/InternVid` y termina con una fase de *cooldown* sobre leyendas de `allenai/Molmo2-Cap`. No se indica en la informacion disponible el numero total de tokens, la composicion completa del dataset ni si hubo RLHF o DPO. El articulo de referencia detalla la receta, pero su contenido completo no esta recogido aqui.

## Capacidades

- Recuperacion texto-video y video-texto en zero-shot: el ejemplo de uso calcula puntuaciones de similitud entre un video y varias leyendas.
- Generacion de embeddings de video a partir de 16 fotogramas redimensionados a 256x256.
- Generacion de embeddings de texto para consultas o leyendas.
- Evaluacion de similitud cruzada video-texto en ambos sentidos.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, tool calling ni capacidades de agente: es un codificador, no un modelo generativo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de video en archivos audiovisuales: indexar clips mediante `embed_video` y consultar con descripciones de texto para localizar escenas sin depender de metadatos manuales.
- Moderacion y clasificacion de contenido: comparar videos con un conjunto de leyendas canonicas y derivar puntuaciones de similitud para filtrar o priorizar material.
- Organizacion automatica de bibliotecas de video: generar etiquetas descriptivas y agrupar clips por escenas similares en un espacio comun.
- Sistemas de recomendacion basados en consulta textual: recuperar videos relevantes a partir de una frase o intencion del usuario en un catalogo.
- Etiquetado asistido de conjuntos de datos: seleccionar leyendas candidatas de mayor puntuacion frente a un video para revisar y curar anotaciones.
- Recuperacion de recetas y procedimientos: usar el modelo en dominios como YouCook2 para localizar videos por pasos descritos en texto.
- Anotacion de video en herramientas de accesibilidad o documentales: emparejar descripciones escritas con fotogramas clave de una secuencia.

## Benchmarks y rendimiento

Recuperacion zero-shot, R@1, segun la model card. El promedio sobre todos los datasets y ambas direcciones es **57,1**.

| Metrica | ActivityNet | DiDeMo | LSMDC | MSR-VTT | MSVD | VATEX | YouCook2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Texto a video | 66,6 | 70,7 | 36,2 | 55,1 | 57,3 | 76,1 | 28,2 |
| Video a texto | 59,3 | 66,1 | 31,7 | 54,4 | 81,8 | 89,9 | 26,1 |

No se han publicado en la informacion disponible comparaciones avec otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- Parametros: 350.048.770 (unos 350 M), aproximadamente 1,4 GB en el repositorio de pesos en safetensors. El codificador de imagen SigLIP2-B/16-256 se descarga aparte al ejecutar el codigo.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con unos 350 M de parametros, el peso completo ocuparia del orden de 0,7 GB en fp16 antes de activaciones y de la memoria del codificador de imagen adicional.
- GPU recomendadas: no especificadas. Por tamano, el modelo es apto para GPU de consumo, aunque no hay lista concreta de modelos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: el codigo oficial usa JAX (`simmer`). No se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es SigLIP2-B/16-256, utilizado como codificador de imagen congelado, y Gemma 3 270M, base del codificador de texto; no se ofrecen sus metricas en este contexto para una comparacion valida.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| simmer-b-cd | 350.048.770 | no disponible | Apache 2.0 + Gemma Terms | Hugging Face (YueCrew/simmer-b-cd) |
| Comparativa adicional | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia mixta: los tensores `text.encoder.*` estan sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy; el resto de pesos es Apache 2.0. Debe revisarse la compatibilidad para uso comercial.
- El codificador de imagen SigLIP2-B/16-256 no esta en el repositorio y se descarga desde su publicacion oficial; su disponibilidad y terminos afectan al despliegue.
- Es un codificador de recuperacion, no un modelo generativo: no produce texto ni responde a instrucciones.
- El preentrenamiento usa leyendas sinteticas de InternVid, lo que puede introducir sesgos y errores de descripcion no medidos en la informacion disponible.
- Rendimiento bajo en LSMDC (36,2 / 31,7 R@1) y YouCook2 (28,2 / 26,1 R@1), ambos por debajo del resto de datasets evaluados.
- No se especifican idiomas soportados, longitud de contexto, cuantizaciones ni latencias.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/YueCrew/simmer-b-cd
- Articulo (arXiv): https://arxiv.org/abs/2612.44040
- Codigo: https://github.com/YueCrew/simmer
- Coleccion de modelos Simmer: https://huggingface.co/collections/YueCrew/simmer-6b2d9165d9826b02a579b862
- Terminos de Gemma: https://gemma.ai/resources/terms
- Politica de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited-use/
- Dataset InternVid: https://huggingface.co/datasets/OpenGVLab/InternVid
- Dataset Molmo2-Cap: https://huggingface.co/datasets/allenai/Molmo2-Cap
