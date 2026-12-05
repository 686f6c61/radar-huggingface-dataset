# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF

## Resumen

Sakura DeepSeek-V4.1-Flash-1017 · UD-IQ3_XXS · Engram Q3_K es un repack cuantizado del checkpoint DeepSeek-V4.1-Flash-1017, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado originalmente por DeepSeek y distribuido en formato GGUF por Unsloth. Este paquete concreto, publicado por el usuario webmp3 bajo el paraguas "Sakura", sustituye unicamente las tablas de busqueda Engram del backbone original por datos Q3_K ya existentes, manteniendo intactos todos los expertos enrutados y el backbone UD-IQ3_XXS. El resultado reduce el conjunto principal de ficheros de 394,737 GB a 317,934 GB, un ahorro del 19,46%.

El modelo base declara 748.494.643.824 parametros totales (unos 748,5 mil millones), lo que lo situa en la categoria de modelos frontera servidos mediante arquitectura MoE. Los idiomas declarados son ingles y chino, y la licencia es MIT. El repositorio ocupa 317,9 GB y se distribuye en siete ficheros GGUF numerados que deben mantenerse juntos.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion de terceros, no un modelo entrenado desde cero: el autor advierte explicitamente de que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto, por lo que las garantias de calidad, velocidad y ajuste a hardware son limitadas. Es util para desarrolladores que evaluan opciones de despliegue de modelos MoE de gran tamano en entornos con restricciones de almacenamiento, pero debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con capas Engram de busqueda tabular |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone UD-IQ3_XXS; tablas Engram en Q3_K (GGML tipo 11, 110 bytes por fila de 256 valores) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 ficheros shard numerados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con un total de 748,5 mil millones de parametros. La innovacion estructural mas destacable de esta variante son las capas Engram, presentes en las capas 1 y 14, que funcionan como tablas de busqueda con 384.006.168 y 384.016.682 filas respectivamente (768.022.850 filas en total), cada una de 256 valores. Estas tablas se almacenan en un unico fichero combinado, con la capa 1 seguida de la capa 14, y un indice de inicio de segunda capa en la fila 384.006.168.

El proceso de cuantizacion de este repack no reentrena ni poda nada: los seis shards del backbone se copiaron del repositorio de Unsloth conservando tamanos y hashes LFS SHA-256, y los expertos enrutados no se modificaron. Solo se sustituyo el payload de las tablas Engram por datos Q3_K preexistentes, procedentes de la variante Sakura Maya-S, que a su vez se cuantizo desde las tablas Q6_K de peasantsmith usando GGML en el commit c7fc5094. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (text-generation).
- Razonamiento y conocimiento general heredados del checkpoint DeepSeek-V4.1-Flash-1017 original.
- Soporte multilingue limitado a ingles y chino segun los metadatos declarados.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia estandar.
- Capacidad de ejecucion en formato GGUF mediante runtimes compatibles con el layout DeepSeek-4.1 de Unsloth.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible para este paquete.

## Casos de uso

- Evaluacion de modelos MoE de gran escala en laboratorio: el paquete permite cargar un modelo de 748,5 mil millones de parametros en un espacio de almacenamiento reducido (317,9 GB) para experimentar con tecnicas de cuantizacion y comparar el backbone IQ3_XXS frente a las tablas Engram Q3_K.
- Investigacion sobre cuantizacion de tablas de busqueda: util para estudiar como afecta la sustitucion de tablas Engram Q6_K por Q3_K al comportamiento del modelo, con la salvedad de que el autor no ha medido perplejidad ni calidad de generacion.
- Despliegue en servidores con GPU de gran memoria: con 317,9 GB de pesos, encaja en nodos multi-GPU (por ejemplo, configuraciones de 8x A100 80 GB o 8x H100 80 GB) para servir generacion de texto en ingles y chino.
- Generacion de texto en chino e ingles: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en tareas de redaccion, traduccion o resumen bilingue, siempre que se valide la calidad con pruebas propias.
- Reproduccion de pipelines de cuantizacion GGUF: el repositorio incluye manifests de build, hashes y registros de compatibilidad que sirven como referencia para ingenieros que construyen sus propios repacks.
- Benchmarking de runtimes llama.cpp: el paquete esta pensado para el fork de danielhanchen en el commit b72050d0 (PR #30817), lo que permite comparar el rendimiento del path host-gather Q3_K nativo frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha realizado ninguna prueba de inferencia completa, calidad de generacion, perplejidad ni velocidad sobre este paquete exacto, y que los benchmarks del upstream y de otras variantes Sakura no son mediciones de esta release.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, el conjunto principal de ficheros pesa 296,099 GiB y el repo completo 317,9 GB, por lo que la inferencia requiere memoria agregada del mismo orden (los pesos deben residir en RAM o VRAM).
- GPU recomendadas: no hay cualificacion oficial. Por el volumen de pesos, se necesitan configuraciones multi-GPU de clase数据中心, como 8x A100 80 GB, 8x H100 80 GB o similares; no cabe en una GPU de consumo individual.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.) al tratarse de un modelo de 748,5 mil millones de parametros.
- Opciones de despliegue: llama.cpp en el fork de danielhanchen (commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, PR #30817 de ggml-org/llama.cpp). El autor advierte que no esta cualificado para llama.cpp estandar, LM Studio ni versiones de Maya.
- Latencia y throughput: no disponibles; no se han medido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017 UD-IQ3_XXS Engram Q3_K (este) | 748,5 mil millones | no disponible | Backbone IQ3_XXS + Engram Q3_K | MIT | GGUF, 317,9 GB |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF (upstream directo) | 748,5 mil millones | no disponible | UD-IQ3_XXS original | MIT | GGUF, 394,7 GB |
| Sakura Maya-S IQ2_XXS Engram Q3_K | no disponible | no disponible | IQ2_XXS + Engram Q3_K | MIT | GGUF, 339,5 GB (Maya-S original) |
| DeepSeek-V4.1-Flash-1017 (checkpoint safetensors) | 748,5 mil millones | no disponible | safetensors (sin cuantizar) | MIT | safetensors, ~510,3 GB |

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto: no hay garantias de calidad de generacion, perplejidad ni velocidad.
- No se ha verificado la ejecucion en GPU, Windows ni AMD; solo se hicieron comprobaciones aisladas en CPU y de integridad de ficheros.
- El etiquetado UD-IQ3_XXS describe el backbone, no el modelo completo; las tablas Engram estan en Q3_K, lo que puede inducir a confusion sobre el nivel real de cuantizacion.
- El modelo solo declara soporte para ingles y chino; no hay evidencia de capacidades multilingues adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, no cuantificado para este paquete.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados del checkpoint original de DeepSeek.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado; conviene validar con pruebas propias antes de produccion.
- Requiere un runtime especifico (fork de llama.cpp de danielhanchen en el commit indicado); no es compatible con llama.cpp estandar, LM Studio ni versiones de Maya segun el autor.
- El repositorio ocupa 317,9 GB y debe descargarse completo manteniendo los siete ficheros juntos; los ficheros opcionales (DSpark/drafter, vision, imatrix, runtime y documentacion) quedan fuera del total principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante Sakura Maya-S (origen del payload Q3): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Fork de llama.cpp utilizado: https://github.com/danielhanchen/llama.cpp/tree/b72050d03ae14bb3cb5138ecefab3f3f65157d31
- Pull request de referencia: https://github.com/ggml-org/llama.cpp/pull/30817
- Guia de Unsloth para DeepSeek-V4.1-Flash: https://unsloth.ai/docs/models/deepseek-v4.1-flash
