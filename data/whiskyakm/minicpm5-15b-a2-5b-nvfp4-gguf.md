# WhiskyAKM/MiniCPM5-15B-A2.5B-NVFP4-GGUF

## Resumen

MiniCPM5-15B-A2.5B-NVFP4-GGUF es una cuantización en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario WhiskyAKM. El modelo original es un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenBMB, con 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamaño comparable.

Esta versión concreta emplea cuantización NVFP4 (formato de 4 bits en coma flotante) combinada con capas selectivas en Q5_K, Q6_K y Q8_0, generando un único fichero de 8,8 GB listo para ejecutarse en llama.cpp y runtimes compatibles con GGUF. La model card indica una divergencia KL de 0,091 respecto al modelo original, un valor bajo que sugiere una degradación de calidad contenida.

El interés de esta ficha radica en que permite desplegar un MoE de 15B en hardware de consumo, algo inviable con los pesos en BF16 originales (unos 30 GB). El autor advierte de que se trata de una cuantización temprana y que se actualizará en el futuro, por lo que debe considerarse una versión preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun modelo base |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card; no se confirma el maximo nativo) |
| Tipos de cuantizacion | NVFP4 por defecto; Q6_K en atencion Q/K y salida; NVFP4 en atencion V; Q5_K en FFN down; Q8_0 en embeddings |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 8,8 GB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura de mezcla de expertos: 15.000 millones de parametros totales de los que solo 2.500 millones se activan por token. Esta relacion de activacion (aproximadamente el 16,7 % del total) es la que permite que una cuantizacion de 4 bits quepa en 8,8 GB y que la inferencia sea viable en GPUs de consumo, manteniendo una capacidad de representacion propia de un modelo mucho mayor.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo original (atencion lineal, decodificacion especulativa, etc.). La cuantizacion de WhiskyAKM aplica una estrategia mixta: NVFP4 como tipo por defecto, pero elevando a Q6_K las proyecciones Q/K y la capa de salida, a Q5_K la proyeccion FFN down y a Q8_0 los embeddings, lo que protege las capas mas sensibles a la cuantizacion agresiva. La divergencia KL reportada de 0,091 cuantifica la diferencia de distribucion respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multilingue, segun la etiqueta `multilingual` y el pipeline `text-generation`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la informacion disponible.
- Soporte multimodal: la model card incluye un ejemplo con `--mmproj mmproj.gguf` en llama-server, lo que sugiere soporte de vision, si bien el fichero mmproj no aparece listado en la tabla de ficheros.
- Compatibilidad con llama.cpp: ejecutable mediante `llama-cli` y `llama-server` con API compatible con OpenAI.
- Capacidad de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el fichero de 8,8 GB cabe en GPUs con 12 GB o mas de VRAM, permitiendo ejecutar un MoE de 15B en local sin conexion a servicios en la nube.
- Servicio de API compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en el puerto 8080 y sustituir llamadas a APIs comerciales en prototipos, con contexto de hasta 32.768 tokens.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Asistente de codigo en IDE: la baja activacion de parametros (2,5B) reduce la latencia por token, lo que resulta adecuado para autocompletado y generacion de fragmentos de codigo en entornos de desarrollo.
- Traduccion y atencion al cliente multilingue: la etiqueta multilingue y la ventana de contexto permiten conversaciones multi-turno con usuarios en varios idiomas.
- Experimentacion e investigacion: al ser una cuantizacion ligera con KLD de 0,091, sirve para comparar el impacto de NVFP4 frente a otros formatos (Q4_K_M, Q8_0) en tareas de evaluacion.
- Prototipado de pipelines RAG: el tamano reducido permite montar un servidor de inferencia en una sola GPU junto con el indice vectorial, simplificando la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es la divergencia KL de 0,091 del fichero `minicpm-5-15b-a2.5b-nvfp4.gguf` respecto al modelo original, que indica una perdida de fidelidad moderada-baja en la distribucion de salida.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9-10 GB para cargar el fichero de 8,8 GB mas la cache KV; con contexto de 32.768 tokens la cache KV incrementa el requisito segun el numero de capas y cabezas del modelo base.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 3090 (24 GB); en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) puede requerir offload parcial a CPU.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; por debajo, usar offload de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada. La activacion de solo 2,5B parametros por token deberia reducir el coste computacional frente a un modelo denso de 15B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-NVFP4-GGUF (esta ficha) | 15B | 2,5B | 32K (ejemplo) | Apache 2.0 | GGUF 8,8 GB |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15B | 2,5B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion temprana: el autor advierte explicitamente de que el fichero se actualizara en el futuro, por lo que puede contener errores o una calidad suboptima frente a versiones posteriores.
- Perdida de calidad por cuantizacion: la KLD de 0,091 implica una divergencia no nula respecto al modelo original; en tareas sensibles (matematicas, codigo) conviene validar los resultados.
- Contexto no confirmado: los 32.768 tokens aparecen en los ejemplos de uso, pero no se documenta el maximo nativo del modelo base ni el comportamiento de la cache KV a esa longitud.
- Soporte multimodal incierto: el ejemplo de `llama-server` referencia `mmproj.gguf`, pero ese fichero no figura en la tabla de ficheros publicados; la vision podria no estar disponible en esta version.
- Idiomas: la etiqueta es generica (`multilingual`) sin listado de idiomas ni evaluacion por lengua; el rendimiento en castellano no esta verificado.
- Sesgos y alucinaciones: no hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion del modelo base en la documentacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar los terminos del modelo original openbmb/MiniCPM5-15B-A2.5B.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria del fichero.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/WhiskyAKM/MiniCPM5-15B-A2.5B-NVFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp: https://github.com/ggerganov/llama.cpp
