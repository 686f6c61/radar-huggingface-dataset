# smcs/s1x-r5

## Resumen

s1x-r5 es un modelo de extraccion estructurada de texto desarrollado por el usuario smcs, obtenido por ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B. Se distribuye como un modelo solo de texto: el autor indica que se han eliminado la torre de vision y los pesos MTP del modelo original, quedando un transformer causal de 8.953.803.264 parametros (8,954B) con la clase `Qwen3_5ForCausalLM`.

Su proposito declarado es la extraccion estructurada, es decir, obtener datos organizados (por ejemplo JSON) a partir de texto de entrada, apoyandose en la ventana de contexto y las capacidades del modelo Qwen3.5-9B subyacente. Es relevante para desarrolladores que necesitan un modelo de tamano medio (9B) desplegable con vLLM y compatible con la API de chat-completions de OpenAI, con la licencia permisiva Apache 2.0.

La informacion publicada es escasa: el repositorio no incluye datos de benchmarks, composicion del dataset de ajuste, idiomas soportados ni detalles del proceso de entrenamiento. Esta ficha refleja unicamente lo disponible y marca como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase `Qwen3_5ForCausalLM`), derivado de Qwen3.5-9B sin torre de vision ni pesos MTP |
| Parametros totales | 8.953.803.264 (8,954B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3.5 adaptado a texto. Segun la model card, se han eliminado la torre de vision y los pesos MTP (multi-token prediction) del modelo base, de modo que la arquitectura resultante es exclusivamente de generacion de texto con 8,954B parametros. No se documenta la configuracion interna (numero de capas, dimension oculta, cabezas de atencion) ni si incorpora mecanismos como atencion lineal o decodificacion especulativa.

El autor no detalla el proceso de ajuste fino: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica la innovacion tecnica del ajuste (por ejemplo, formato de datos de extraccion estructurada o esquema de prompts). La model card unicamente describe el modo de servicio: plantilla de chat con thinking desactivado por defecto salvo que la peticion fije `enable_thinking: true`, y `generation_config.json` con temperatura 0 y un maximo de 2.048 tokens nuevos.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la API de chat-completions.
- Extraccion estructurada de informacion a partir de texto, proposito declarado del ajuste.
- Modo thinking opcional controlado por el parametro `enable_thinking` de la peticion.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue con vLLM.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision y audio: no soportados (torre de vision eliminada, modelo solo de texto).

## Casos de uso

- Extraccion de datos de facturas y documentos: el modelo se usaria con prompts que definen un esquema de salida y el texto del documento como entrada, aprovechando la temperatura 0 por defecto para obtener salidas deterministas y parseables.
- Procesamiento de formularios y correos: convertir texto libre en campos estructurados (remitente, fecha, importe) dentro de un pipeline con vLLM y la API compatible con OpenAI.
- Enriquecimiento de bases de datos: transformar registros textuales en JSON normalizado antes de su carga, con un modelo de 9B desplegable en una sola GPU.
- Pipelines de ETL con salida JSON: el ajuste especifico para extraccion estructurada y el limite de 2.048 tokens nuevos por defecto encajan con tareas de extraccion acotadas.
- Clasificacion y etiquetado de texto: usar el modelo para asignar categorias o etiquetas a partir de un conjunto cerrado definido en el prompt.
- Prototipado de asistentes conversacionales: al ser compatible con la API de chat-completions, puede integrarse en aplicaciones existentes sin cambiar el cliente, activando el modo thinking solo cuando se requiera.
- Servicio en produccion con vLLM: el comando `vllm serve smcs/s1x-r5` permite desplegar el modelo con batching continuo y gestion de peticiones concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (8,954B parametros), en FP16 se necesitarian aproximadamente 18 GB solo para pesos; en cuantizacion de 8 bits unos 9 GB y en 4 bits unos 5 GB, mas memoria para el contexto y el cache KV.
- GPU recomendadas: no disponible en la informacion. Por tamano, un despliegue en FP16 requeriria GPUs con 24 GB o mas (por ejemplo A100, H100 o RTX 4090); en cuantizacion podria caber en GPUs de consumo con 8-12 GB.
- Cabe en GPU de consumo: probable en cuantizacion, aunque el autor no publica pesos GGUF ni cuantizados; el repositorio solo contiene safetensors (17,9 GB).
- Opciones de despliegue: vLLM es la opcion documentada por el autor (`vllm serve smcs/s1x-r5`). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas y requeririan conversion previa a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| s1x-r5 | 8,954B | no disponible | Apache 2.0 | Ajuste para extraccion estructurada sobre Qwen3.5-9B, solo texto |
| Qwen/Qwen3.5-9B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base; incluye torre de vision y pesos MTP segun la model card |
| Alternativas de extraccion estructurada de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni comparativas publicadas por el autor |

No se han publicado comparativas de rendimiento con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas de extraccion estructurada ni en tareas generales.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar campos o valores en la salida; en extraccion estructurada conviene validar la salida contra un esquema.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas usados en el ajuste, que el autor no especifica.
- Longitud de contexto no documentada: se desconoce la ventana maxima efectiva del ajuste.
- Limite por defecto de 2.048 tokens nuevos en `generation_config.json`: las salidas mas largas requieren ajustar la configuracion de generacion.
- Sin soporte de vision: la torre de vision fue eliminada, por lo que no puede procesar imagenes aunque el modelo base si pudiera.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.
- Repositorio sin descargas ni likes y con informacion muy limitada: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/smcs/s1x-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
