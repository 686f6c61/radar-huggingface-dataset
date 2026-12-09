# Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1017-Abliterated, publicado por el usuario Nu0p. Se trata de una variante "abliterada" (con los mecanismos de rechazo eliminados) del modelo DeepSeek V4.1 Flash, un modelo multimodal de tipo image-text-to-text con aproximadamente 748.500 millones de parametros totales. El autor lo distribuye como un unico conjunto de ficheros GGUF de 467 GB en 9 shards, pensado para su uso con llama.cpp.

La relevancia de esta publicacion radica en que preserva la estructura del checkpoint original: los expertos enrutados se copian bit a bit en MXFP4 desde el checkpoint FP8, las tablas Engram se cuantizan a Q6_K y el resto de tensores (atencion, expertos compartidos, embeddings y salida) se mantienen en BF16. Esto permite ejecutar un modelo de escala muy grande en llama.cpp con perdida de calidad minima, aunque con requisitos de memoria muy elevados.

El modelo incorpora capacidades multimodales (proyector de vision en BF16) y una cabeza draft DSpark para decodificacion especulativa. La licencia es MIT, igual que la del modelo base. El repositorio no registra descargas ni likes en el momento de la consulta, y no se publican idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y tablas Engram; soporte multimodal image-text-to-text |
| Parametros totales | 748.494.643.824 (aprox. 748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso de llama.cpp configura `-c 32768`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q6_K (tablas Engram), BF16 (resto), F32 (norms, router, mHC, gates) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards), mas `mmproj` BF16 y cabeza DSpark BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE), donde los expertos enrutados ya estaban cuantizados a 4 bits en el checkpoint original FP8. La publicacion GGUF conserva esos expertos en MXFP4 copiados bit a bit (mismos valores E2M1 y escalas E8M0), de modo que el redondeo que preserva la edicion del modelo abliterado se mantiene intacto. Ademas, incorpora tablas Engram en las capas 1 y 14 de 768 millones de filas por 256, que en el original ocupan 203 GB en FP8 y aqui se cuantizan a Q6_K (unos 160 GB) con un error relativo medio del 1,7% (maximo 1,9% sobre 64 filas aleatorias). El resto de componentes (atencion, expertos compartidos, embeddings y capa de salida) se dequantizan de FP8 a BF16 de forma exacta, y las norms, el router, el mHC y las compuertas Engram se mantienen en F32.

La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp sobre el checkpoint FP8, cuantizando las tablas Engram en streaming mediante `ggml_quantize_chunk` para evitar cargar los 197.000 millones de valores en F32 de una vez. El modelo incluye una cabeza draft DSpark propia (8,5 GB en BF16) para decodificacion especulativa en los motores que la soportan. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO en la informacion proporcionada. El proceso de abliteracion (eliminacion de rechazos) se describe en la model card del modelo base BF16, no en esta ficha.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en formato chat (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagenes junto con texto mediante el proyector de vision incluido (`mmproj` BF16).
- Comportamiento "abliterado" y "uncensored": los rechazos del modelo original se han eliminado, por lo que responde a peticiones que el modelo base declina.
- Modo "honesty-protected" segun las etiquetas del autor (no se detalla el mecanismo en la informacion disponible).
- Decodificacion especulativa mediante la cabeza draft DSpark incluida.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local de un modelo de gran escala en llama.cpp: el conjunto GGUF permite cargar el modelo con `llama-server` repartiendo expertos entre GPU y RAM del sistema mediante `--n-cpu-moe`, util para equipos con gran cantidad de memoria combinada.
- Investigacion sobre alineacion y rechazos: al estar abliterado, sirve para estudiar como se comporta un modelo de este tamano sin los mecanismos de rechazo, comparandolo con el modelo base.
- Procesamiento multimodal de documentos: con el proyector de vision se pueden enviar imagenes junto a texto para tareas de descripcion, extraccion o analisis de contenido visual.
- Evaluacion de cuantizaciones: el conjunto conserva los expertos en MXFP4 y las tablas Engram en Q6_K, lo que permite medir el impacto de la cuantizacion frente al checkpoint FP8 original.
- Pruebas de decodificacion especulativa: la cabeza DSpark incluida permite experimentar con aceleracion por speculative decoding en motores compatibles.
- Generacion de texto sin restricciones de contenido para entornos controlados de investigacion, asumiendo la responsabilidad de uso que indica el autor.
- Inferencia por lotes en servidores con memoria abundante: el formato GGUF y la compatibilidad con llama.cpp facilitan su integracion en pipelines de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base BF16 para resultados de rechazo, honestidad y benchmarks, pero esos datos no se incluyen en la informacion proporcionada. El unico dato de validacion es una prueba de humo ("smoke test") en llama.cpp (build `b13119-d26407674`, solo CPU) en la que el modelo carga y responde de forma coherente.

## Requisitos de hardware

- Memoria total estimada: unos 480 GB combinados entre GPU y memoria del sistema, segun la model card.
- VRAM: el conjunto completo ocupa 467 GB; con `--n-cpu-moe` se pueden mantener parte de los expertos en RAM del sistema y el resto en GPU.
- GPU recomendadas: no se especifican modelos concretos; por el volumen de memoria se requieren configuraciones multi-GPU de gama profesional (tipo A100/H100) o reparto intensivo con RAM del sistema.
- GPU de consumo: no cabe en una GPU de consumo individual; solo es viable con reparto a RAM del sistema y aun asi exige una maquina con memoria muy abundante.
- Opciones de despliegue: llama.cpp (build con soporte para DeepSeek V4.1, mainline; conversion en el commit `d26407674`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La prueba de humo se realizo solo en CPU.
- Nota de descarga: el shard 8 ocupa 161 GB porque la tabla Engram es un unico tensor; las herramientas con limite de tamano por fichero pueden fallar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abliterated-GGUF (este) | ~748,5 mil millones | no disponible | GGUF (MXFP4/Q6_K/BF16) | MIT | Abliterado, multimodal, cabeza DSpark |
| Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated (BF16) | ~748,5 mil millones | no disponible | safetensors | MIT | Modelo base del que deriva esta cuantizacion |
| Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-FP8 | no disponible | no disponible | FP8 | MIT | Checkpoint FP8 del que se copiaron los expertos MXFP4 |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: los rechazos se han eliminado, por lo que puede generar contenido que el modelo original declina; el autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de gran escala.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no documentada; el ejemplo de uso fija 32768 tokens, que no debe interpretarse como el maximo del modelo.
- Requisitos de memoria muy elevados (unos 480 GB combinados), lo que limita su uso a infraestructura especializada.
- La cuantizacion Q6_K de las tablas Engram introduce un error relativo medio del 1,7% (maximo 1,9% en la muestra evaluada).
- El shard 8 de 161 GB puede fallar en herramientas de descarga con limite por fichero.
- Licencia MIT: permite uso comercial, pero las implicaciones del contenido abliterado deben evaluarse en cada despliegue en produccion.
- No hay datos de benchmarks ni de rendimiento publicados en la informacion disponible.
- El repositorio no registra descargas ni likes, y la fecha de creacion es de diciembre de 2026, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-GGUF
- Modelo base BF16: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated
- Checkpoint FP8: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-FP8
- llama.cpp (repositorio del motor): no disponible enlace directo en la informacion proporcionada
