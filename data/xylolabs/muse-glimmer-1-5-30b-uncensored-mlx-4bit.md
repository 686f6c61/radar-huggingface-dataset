# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Xylolabs. El modelo base lo desarrolla `meta-models` y esta orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) junto con generacion de texto conversacional. La ficha anadiendo como valor diferencial que se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo parcialmente neutralizadas.

La publicacion esta destinada a ejecucion en Apple Silicon mediante la libreria MLX, con pesos cuantizados a 4 bits en safetensors y un repositorio que ocupa 19.5 GB. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de la familia Muse-Glimmer en hardware de Apple con requisitos de memoria reducidos respecto a los pesos completos, a cambio de asumir los riesgos propios de una variante sin censura. El identificador de parametros de 30B es el que aparece en el nombre del repositorio; no se ha verificado el recuento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun nombre del modelo, sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion MLX) |

Otros datos tecnicos relevantes: libreria `mlx`, pipeline `image-text-to-text`, tags `quantized`, `abliterated`, `uncensored`, `multimodal`, `conversational`, `muse_glimmer`. Repositorio de 19.5 GB. Modelo base: `meta-models/Muse-Glimmer-1.5-30B`. Acceso gated. Referencias arXiv asociadas en las etiquetas: 2504.13181 y 2609.19969.

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo base: no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni se indican datos de entrenamiento como numero de tokens, composicion del dataset o tecnicas de alineamiento (RLHF, DPO). Tampoco hay informacion sobre mecanismos tecnicos destacables como decodificacion especulativa o atencion lineal.

Lo unico documentado en esta ficha es que se trata de una cuantizacion de 4 bits realizada con MLX sobre el modelo base y que la variante ha sido modificada para reducir la censura ("abliterated", "uncensored"). Esta modificacion implica intervenciones sobre los pesos o las activaciones orientadas a eliminar la tendencia del modelo a declinar peticiones, aunque el procedimiento concreto no se describe en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multi-turno (segun el tag `conversational`).
- Procesamiento multimodal imagen-texto-a-texto: el modelo puede recibir imagenes junto con texto y generar respuestas textuales.
- Capacidades abliteradas/uncensored: esta variante busca reducir los rechazos del modelo base ante peticiones sensibles.
- Corriendo sobre MLX, esta disenado para ejecutarse en Apple Silicon.
- Razonamiento, codigo, matematicas, tool calling, uso de agentes y capacidades multilingues: no disponibile informacion en la ficha del repositorio.
- No se documenta ningun modo especial (por ejemplo modo thinking o entrada de audio).

## Casos de uso
- Prototipado multimodal en Mac: el modelo permite realizar experimentos de vision-lenguaje (descripcion de imagenes, VQA) directamente en un Mac con Apple Silicon gracias a la cuantizacion MLX de 4 bits, evitando depender de GPUs externas.
- Generacion de descripciones de imagenes y etiquetado automatico: para flujos internos de curacion de datasets donde se necesita texto descriptivo a partir de imagenes sin filtrar el contenido por politicas de moderacion.
- Asistente conversacional local: util para desarrolladores que quieren un chatbot local en Apple Silicon y que el modelo responda a peticiones que un modelo censurado rechazaria.
- Investigacion sobre seguridad y sesgo: al ser una variante abliterated, sirve como referencia para estudiar como la supresion de las capas de rechazo afecta a la utilidad del modelo y a sus riesgos.
- Evaluacion comparativa de cuantizacion: el modelo es un buen objeto de estudio para medir la perdida de calidad de 4 bits MLX frente a los pesos completos del modelo base en una carga multimodal.
- Integracion en aplicaciones de escritorio en macOS: mediante MLX, puede embeberse en herramientas de analisis de imagen o de documentos con graficos que corran en local.
- El modelo no es adecuado, sin validacion adicional, para despliegues de atencion al cliente en produccion con politicas de contenido estrictas, ni para pipelines de codigo o agentes que requieran tool calling, ya que esas capacidades no estan documentadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: con pesos en 4 bits y un tamano de repositorio de 19.5 GB, se necesita al menos ~20 GB de memoria unificada solo para los pesos, mas margen para la cache KV y el procesador de vision. Una estimacion razonable seria contar con 24-32 GB de memoria unificada en Apple Silicon. Este calculo es orientativo, ya que no se ha verificado el recuento de parametros.
- GPU recomendadas: ordenadores Apple Silicon (M-series) equipados con al menos 32 GB de memoria unificada (M1/M2/M3/M4 Pro y Max con 24 GB o mas; idealmente 32 GB o 48 GB para mayor contexto).
- No es directamente desplegable en GPUs NVIDIA/AMD con el formato MLX; para esos entornos habria que usar otra cuantizacion (por ejemplo GGUF o safetensors estandar) del modelo base.
- Opciones de despliegue: libreria MLX propia de Apple (`mlx-lm`, `mlx-vlm` segun corresponda). No constan soportes para vLLM, TGI, Ollama o llama.cpp en esta publicacion concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | 30B (sin verificar) | no disponible | Si | 4 bits MLX | Apache 2.0 | Gated |
| Muse-Glimmer-1.5-30B (base) | 30B (sin verificar) | no disponible | Si | pesos completos | Apache 2.0 | Segun repo base |
| Otras variantes MLX 4-bit de modelos 30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para construir una comparativa cuantitativa; las dos filas comparadas se apoyan unicamente en la informacion del repositorio.

## Limitaciones y advertencias
- Variante uncensored/abliterated: al eliminarse o reducirse las capas de rechazo, aumenta el riesgo de generar contenido ofensivo, ilegal o peligroso; no deberia desplegarse en aplicacion publica sin capas adicionales de moderacion.
- La cuantizacion a 4 bits introduce perdida de calidad; no hay benchmarks que cuantifiquen esa degradacion.
- Riesgo de alucinacion no cuantificado, especialmente en tareas multimodales.
- Sin informacion sobre idiomas soportados ni contexto maximo; no se puede garantizar comportamiento correcto en castellano en contextos largos.
- La licencia Apache 2.0 del repositorio se aplica a la cuantizacion publicada; conviene verificar la licencia y las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- El repositorio tiene acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face y autenticarse para descargarlo.
- Solo es utilizable directamente en ecosistema Apple (MLX); en otros entornos se requiere conversion.
- No se documentan capacidades de tool calling, agentes ni uso en produccion, por lo que cualquier integracion debe validarse empiricamente.
- El recuento de parametros no se ha verificado: no debe usarse el nombre del modelo para inferir requisitos exactos de memoria.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Paper arXiv 2609.19969: https://arxiv.org/abs/2609.19969
