# odissey/gemma-4-12B-it-oQ8e-mtp

## Resumen

gemma-4-12B-it-oQ8e-mtp es una cuantizacion mixta en formato MLX del modelo google/gemma-4-12B-it, desarrollado por Google DeepMind y distribuido en Hugging Face por el usuario odissey. Se trata de un checkpoint de 12.383 millones de parametros que mantiene la arquitectura "unified" de la familia Gemma 4, en la que no existen encoders separados: los parches de imagen y las formas de onda de audio se proyectan directamente al espacio de embeddings mediante capas lineales ligeras, y todas las modalidades se procesan a traves de un unico transformer decoder-only con 256K tokens de contexto.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en hardware con memoria limitada, especialmente en equipos Apple Silicon donde MLX es el runtime nativo. La cuantizacion oQ8e asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia, logrando un promedio efectivo de 8,523 bits por peso en el backbone de lenguaje y 8,778 bits por peso en el checkpoint completo, con un almacenamiento total de 12,654 GiB.

Es relevante ahora porque combina tres elementos poco habituales en un solo artefacto: cuantizacion mixta de alta precision (8 bits), soporte multimodal any-to-any (texto, imagen, audio) y una cabeza de prediccion multi-token (MTP) fusionada desde google/gemma-4-12B-it-assistant, que habilita decodificacion especulativa para acelerar la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only "unified" (gemma4_unified), sin encoders separados; proyecciones lineales para vision y audio; cabeza MTP |
| Parametros totales | 12.382.587.188 (12,383B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e mixta: affine 8-bit grupo 64 (96,295% de pesos) + BF16 (3,705%); 8,523 bits/peso en backbone, 8,778 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 13,6 GB (12,654 GiB de pesos) |
| Modelo base | google/gemma-4-12B-it |
| Desglose de almacenamiento | Backbone de lenguaje 11,943B / 11,849 GiB; proyeccion vision 0,015B; proyeccion audio 0,002B; cabeza MTP 0,423B / 0,788 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only unificado de la familia Gemma 4. A diferencia de los disenos multimodales clasicos que emparejan un encoder de vision o audio con un decoder de lenguaje, este modelo proyecta directamente los parches de imagen y las formas de onda de audio al espacio de embeddings del decoder mediante capas lineales ligeras (0,015B de parametros para vision y 0,002B para audio). Todas las modalidades comparten el mismo backbone de 11,943B parametros y el mismo contexto de 256K tokens.

El checkpoint incorpora una cabeza de prediccion multi-token (MTP) de 0,423B parametros fusionada desde google/gemma-4-12B-it-assistant. Esta cabeza permite decodificacion especulativa: el modelo predice varios tokens por paso y el backbone los verifica, lo que reduce el numero de pasos secuenciales en inferencia. La cuantizacion oQ8e, realizada con oMLX 0.8.0, asigna bits segun la sensibilidad medida de cada capa y aplica un redondeo con matriz de importancia (128 muestras x 512 tokens) mas un reajuste de escala y sesgo por minimos cuadrados ponderados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un unico decoder con contexto de 256K tokens.
- Procesamiento de imagen: parches proyectados directamente al espacio de embeddings, sin encoder dedicado.
- Procesamiento de audio: formas de onda proyectadas al espacio de embeddings mediante capa lineal.
- Modalidad any-to-any: entrada y salida en multiples modalidades segun el pipeline declarado.
- Decodificacion especulativa mediante la cabeza MTP fusionada, orientada a reducir latencia de generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion de 8 bits permiten ejecutar un modelo multimodal de 12,4B parametros en equipos con memoria unificada de 16-24 GB, usando la libreria mlx directamente.
- Transcripcion y analisis de audio en local: la proyeccion de audio integrada permite procesar formas de onda sin un pipeline separado de ASR, util para prototipos de analisis de reuniones en portatiles.
- Descripcion de imagenes y VQA offline: al proyectar parches de imagen al mismo decoder, se puede construir un asistente de descripcion de imagenes que no requiere conexion a servicios externos.
- Generacion de texto con contexto largo: los 256K tokens de ventana permiten resumir o consultar documentos extensos (informes, expedientes, bases de codigo) en una sola pasada.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token fusionada permite implementar decodificacion especulativa para reducir la latencia en tareas de generacion larga, como redaccion asistida.
- Evaluacion y experimentacion con cuantizacion mixta: util para investigadores que comparan la perdida de calidad de oQ8e frente al modelo base en BF16 en tareas multimodales.
- Prototipado de asistentes multimodales en macOS: al ser un checkpoint MLX nativo, se integra en flujos de trabajo de desarrollo en Mac sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 12,654 GiB de pesos en disco; en inferencia se necesita al menos esa cantidad mas overhead de KV cache. Con contexto de 256K tokens, la KV cache puede crecer de forma significativa y requerir memoria adicional.
- GPU recomendadas: no disponible en la informacion proporcionada. El formato MLX esta orientado a Apple Silicon (memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090 en esta ficha.
- Cabe en consumer GPU: no confirmado. El formato MLX no es directamente compatible con CUDA; en Apple Silicon se requiere un equipo con memoria unificada suficiente (previsiblemente 16 GB o mas, aunque no se especifica).
- Opciones de despliegue: libreria mlx (runtime nativo de Apple); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para decodificacion especulativa, pero no se publican cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-12B-it-oQ8e-mtp (este) | 12,383B | 256K | Texto, imagen, audio | Apache-2.0 | MLX safetensors, 8-bit mixto |
| google/gemma-4-12B-it (base) | 11,95B (segun model card) | 256K | Texto, imagen, audio | Apache-2.0 | Safetensors BF16 |
| google/gemma-4-12B-it-assistant | 0,423B (cabeza MTP) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8,778 bits/peso introduce perdida de precision respecto al modelo base en BF16; el autor indica que la version actual reduce el error de cuantizacion, pero no cuantifica la degradacion.
- La cabeza MTP anade 0,423B parametros y 0,788 GiB de almacenamiento; si no se usa decodificacion especulativa, ese coste es innecesario.
- El contexto de 256K tokens implica una KV cache grande; en equipos con memoria unificada limitada puede provocar desbordamiento de memoria en secuencias muy largas.
- El formato MLX limita el despliegue a Apple Silicon; no es compatible con ecosistemas CUDA ni con runtimes como vLLM o llama.cpp.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento en tool calling, por lo que no se pueden evaluar riesgos especificos en esos ejes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el comportamiento general de los modelos de lenguaje.
- La licencia Apache-2.0 se hereda del modelo base, pero el autor enlaza a la licencia Gemma 4 de Google; conviene revisar los terminos de uso comercial de esa licencia antes de desplegar en produccion.
- El checkpoint se actualizo el 2026-11-19 con un re-cuantizado; copias anteriores presentan mayor error de cuantizacion y deberian descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/odissey/gemma-4-12B-it-oQ8e-mtp
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo asistente (cabeza MTP): https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
