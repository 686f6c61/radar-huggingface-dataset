# Xylolabs/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-MLX-8bit es una version afinada (abliterated/uncensored) y cuantizada a 8 bits en formato MLX del modelo multimodal Qwen3.5-2B de Qwen, orientada a la inferencia local en dispositivos Apple Silicon. El modelo base pertenece a la familia Qwen3.5, con arquitectura transformer de aproximadamente 2.000 millones de parametros, y soporta la tarea image-text-to-text (entrada de imagen y texto, salida de texto) mediante la libreria mlx-vlm.

Su relevancia actual radica en que combina tres factores poco frecuentes a la vez: cuantizacion 8-bit nativa para MLX (aprovechando la memoria unificada de los chips M de Apple), eliminacion de los mecanismos de rechazo del modelo base y soporte multimodal dentro de un tamano que cabe en un portatil. El repositorio ocupa 2,7 GB, incluyendo pesos en safetensors y la configuracion necesaria para ejecutarlo con mlx-vlm.

La licencia declarada es Apache 2.0, pero el acceso al repositorio esta restringido: es un modelo gated que exige aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles de capas y atencion no disponibles |
| Parametros totales | 2B (segun nombre del modelo; recuento no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX quantized); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una derivacion del Qwen3.5-2B de Qwen: un transformer multimodal de la familia Qwen3.5, con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La variante de Xylolabs aplica una cuantizacion de 8 bits en formato MLX (compatible con el runtime de Apple para MLX y con mlx-vlm) y un proceso de "abliteration" o "uncensoring", que en la practica consiste en modificar pesos internos para reducir los comportamientos de rechazo aprendidos durante el alineamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otros metodos de alineamiento, ni sobre innovaciones tecnicas especificas del modelo base (por ejemplo, decodificacion especulativa o atencion lineal). El autor de la adaptacion tampoco detalla el metodo exacto de abliteration empleado ni el procedimiento de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Razonamiento y comprension de imagenes junto con texto (image-text-to-text).
- Procesamiento multimodal: entrada de imagen y texto, salida de texto.
- Respuestas con menor tasa de rechazo que el modelo base, por el afinado uncensored/abliterated (comportamiento esperado, no verificado con datos publicados).
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues concretas ni modos especiales como thinking mode.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo recibe una imagen y una pregunta en texto y devuelve una respuesta generada, ejecutandose en Apple Silicon con MLX sin envio de datos a la nube.
- Asistentes conversacionales privados en portatiles macOS: gracias al peso de 2,7 GB y a la cuantizacion 8-bit, el modelo se puede integrar en aplicaciones de escritorio que requieran confidencialidad total.
- Prototipos de vision-lenguaje en investigacion: util para experimentos academicos que necesiten un VLM pequeno y rapido de iterar en equipos Apple, sin depender de GPU externas.
- Clasificacion o extraccion de informacion a partir de imagenes y texto: por ejemplo, revisar capturas de pantalla, documentos escaneados o fotos con preguntas de extraccion de campos.
- Generacion de contenido sin filtros editoriales: el caracter uncensored es util para aplicaciones de escritura creativa, personajes o simulacion donde los rechazos del modelo base resulten molestos, asumiendo las responsabilidades legales del despliegue.
- Evaluacion comparativa de alineamiento: investigadores que estudian el efecto de la abliteration pueden comparar este modelo con el Qwen3.5-2B original en las mismas tareas.
- Desarrollo de plugins para entornos MLX y mlx-vlm: el modelo sirve como ejemplo o base para pipelines de inferencia multimodal en la pila de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 2,7 GB en disco, que es una referencia aproximada del tamano de los pesos; el autor advierte que el recuento de parametros no esta verificado y no se debe inferir de este dato la VRAM exacta.
- Lista de viñetas con: GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y superiores). No se indica soporte para GPU NVIDIA u otras.
- Si cabe en consumer GPU: no aplica de forma directa; en formato MLX cabe en equipos macOS con memoria unificada de 8 GB o superior como estimacion practica, aunque no hay cifra oficial.
- Opciones de despliegue: libreria mlx y mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-MLX-8bit | ~2B | no disponible | Si (image-text-to-text) | apache-2.0 | safetensors (MLX) | Gated en HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Si | apache-2.0 (segun el declarado en esta ficha) | no disponible | No disponible |
| Otros VLM de ~2B para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluaciones publicadas de este modelo adaptado; al ser un ajuste uncensored sobre un VLM de 2B, la fiabilidad en tareas factuales complejas es menor que la de modelos mas grandes.
- Efecto de la abliteration: reducir los rechazos puede aumentar la probabilidad de contenido danino, insensible o legalmente problematico; el despliegue debe contar con controles propios.
- Idiomas: no se especifican idiomas soportados en la informacion disponible; no se recomienda asumir un buen rendimiento en castellano sin validarlo.
- Contexto: la longitud de contexto no esta publicada para esta adaptacion; planifica las conversaciones largas con margen.
- Licencia: el modelo hereda de Apache 2.0 segun la etiqueta, pero el acceso esta restringido (gated); deben aceptarse las condiciones en Hugging Face antes de la descarga y conviene revisar los terminos del modelo base Qwen/Qwen3.5-2B.
- Hardware: dependencia del runtime MLX; no es portable a entornos Linux con GPU NVIDIA sin reconversión del formato.
- Madurez: el modelo se creo el 2026-12-01 y tiene 0 likes y 463 descargas en la fecha indicada; el historico de calidad es bajo y conviene validarlo antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- No se encontraron papers, blogs, repos adicionales ni demos en la informacion disponible.
