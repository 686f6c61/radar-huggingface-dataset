# qleap/gemma-4-E4B-it-oQ3e

## Resumen

`qleap/gemma-4-E4B-it-oQ3e` es una cuantizacion mixta de precision `oQ3e` en formato MLX del modelo `google/gemma-4-E4B-it`, generada por el usuario `qleap` mediante calibracion con imatrix de oMLX. El modelo base es la variante instruct de la familia Gemma 4 de Google, orientada a tareas de generacion de texto, razonamiento y, segun la libreria declarada (`mlx-vlm`), vision.

La relevancia de esta publicacion radica en que ofrece una version comprimida a 3 bits (etiqueta `3-bit`) pensada para ejecucion en hardware Apple Silicon a traves del stack MLX, reduciendo el peso en disco a 4,5 GB. El repositorio no incluye informacion sobre parametros, contexto, idiomas ni benchmarks, por lo que la ficha se limita a los datos verificables del identificador, las etiquetas y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-E4B-it`, familia Gemma 4) |
| Parametros totales | no disponible (el identificador sugiere "E4B", sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion mixta `oQ3e` a 3 bits con calibracion imatrix (oMLX) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base `google/gemma-4-E4B-it` en la informacion disponible (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). La model card del repositorio cuantizado solo indica que se trata de una conversion MLX `oQ3e` de precision mixta producida con calibracion imatrix de oMLX, y que es compatible con `mlx-vlm`, `mlx-lm`, `oMLX` y `mlx-swift-lm`.

La innovacion tecnica destacable de esta publicacion es precisamente el esquema de cuantizacion mixta `oQ3e` a 3 bits, que asigna precisiones distintas a capas o tensores segun su sensibilidad (determinada por la matriz de calibracion imatrix), buscando preservar calidad frente a una cuantizacion uniforme a 3 bits. El resultado declarado es un peso de 4,21 GB en disco, con un tamano de repositorio de 4,5 GB.

## Capacidades

- Generacion de texto en el modelo base (capacidades especificas no detalladas en la informacion disponible).
- Soporte de vision implicito por la compatibilidad declarada con `mlx-vlm` (el modelo base pertenece a la familia Gemma 4).
- Compatibilidad con el ecosistema MLX: `mlx-lm`, `mlx-vlm`, `oMLX` y `mlx-swift-lm`.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en formato MLX y pesa 4,5 GB, por lo que puede cargarse en equipos con memoria unificada moderada usando `mlx-lm` o `mlx-vlm` sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de vision-lenguaje en macOS: la compatibilidad con `mlx-vlm` permite integrar el modelo en pipelines de descripcion de imagenes o respuesta visual dentro de apps nativas de Apple.
- Desarrollo de apps iOS/macOS con `mlx-swift-lm`: el soporte declarado para `mlx-swift-lm` facilita la integracion del modelo en aplicaciones Swift con inferencia en el dispositivo.
- Evaluacion de cuantizacion a 3 bits: util como referencia para medir la perdida de calidad de `oQ3e` frente al modelo base `google/gemma-4-E4B-it` en tareas concretas antes de adoptar una cuantizacion en produccion.
- Despliegue en entornos con restricciones de almacenamiento: al ocupar 4,5 GB frente al peso completo del modelo base, es adecuado para entornos donde el espacio en disco o la memoria son limitados.
- Flujos de generacion de texto en local con privacidad de datos: al ejecutarse en el dispositivo via MLX, permite procesar texto sin enviar datos a servicios externos, sujeto a la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma oficial; el peso en disco es de 4,21 GB (repositorio de 4,5 GB), por lo que se requiere al menos esa cantidad de memoria mas el overhead de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. El formato MLX esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Compatibilidad con GPU consumer NVIDIA: no aplicable directamente, ya que el formato es MLX; seria necesario reconvertir a otro formato.
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, `oMLX` y `mlx-swift-lm` (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| `qleap/gemma-4-E4B-it-oQ3e` | no disponible | no disponible | oQ3e 3 bits (imatrix) | gemma | MLX safetensors |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | sin cuantizar | gemma | safetensors |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | no disponible | gemma | MLX |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia `gemma` impone condiciones de uso (incluidas restricciones comerciales y obligaciones de atribucion) que deben revisarse antes de un despliegue en produccion.
- El modelo esta empaquetado en formato MLX, por lo que no es directamente utilizable en entornos CUDA, vLLM o llama.cpp sin conversion previa.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 23 de diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de las etiquetas del identificador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qleap/gemma-4-E4B-it-oQ3e
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
