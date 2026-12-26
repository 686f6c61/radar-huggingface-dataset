# Skytons/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una version cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Skytons a partir del trabajo de AtomicChat. Sobre los pesos cuantizados de referencia se ha aplicado una edicion orientada a eliminar comportamientos de rechazo (abrication o abliteration mediante direccion de rechazo, RCO), empaquetada en seis builds GGUF de entre 222,88 GB y 303,70 GB repartidos en siete shards cada uno.

El modelo resuelve el problema de ejecutar localmente un modelo de gran tamano de la familia DeepSeek V4.1 Flash con una ventana de contexto configurable (el ejemplo de la model card usa `-c 8192`) y con un perfil de respuestas sin filtros de rechazo. Es relevante ahora porque permite probar en hardware propio variantes sin censura de un modelo de frontera, aunque el volumen de pesos —cerca de 900 GB de repositorio— lo situa fuera del alcance de GPU de consumo y exige despliegues de multiples aceleradores o combinaciones de GPU con offload a CPU.

La model card documenta tambien componentes opcionales no incluidos en los tamanos indicados: un proyector de vision y un modelo borrador DSpark para decodificacion especulativa, lo que apunta a capacidades multimodales y a tecnicas de aceleracion de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se describe la estructura de bloques: 40 bloques, con proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion arranca con `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, Q2_K, Q3_K, IQ4_NL, Q5_K, dentro de seis builds: IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214. La model card describe la estructura sobre la que se aplico la edicion: 40 bloques con tensores `attn_output_b`, `ffn_down_shexp` y dos proyecciones `engram_kv`, lo que sugiere un transformer con proyecciones separadas de atencion, capas de expertos tipo MoE (`ffn_down_shexp`) y un modulo llamado Engram con tabla de embeddings propia (a la que se refieren los builds `-Engram-Q2_K` y `-Engram-Q3_K`).

El proceso de edicion consistio en fusionar un adaptador de rango uno (LoRA) sobre los pesos GSQ-RCO de AtomicChat con escala 2.0. Se aplicaron 82 de los 122 pares de tensores del adaptador en los 40 bloques: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se hizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Cargar el adaptador completo sobre el modelo base modificaria tambien esos expertos. Los shards 1 a 3 son identicos a los del modelo base y los shards 4 a 7 contienen las ediciones. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, con comportamiento observado tambien en ruso: en la prueba documentada el modelo identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso.
- Generacion de codigo: no hay evidencia especifica en la informacion disponible, si bien la model card menciona capacidades de chat y generacion de texto.
- Razonamiento y matematicas: no documentados.
- Vision: la model card menciona un proyector de vision opcional y describe el uso como "text and images", pero no detalla las capacidades exactas.
- Tool calling y function calling: no documentados.
- Agentes y razonamiento multi-paso: no documentados.
- Capacidades multilingues: no documentadas formalmente (los idiomas del modelo aparecen como no disponibles en Hugging Face).
- Modo sin filtros de rechazo: los pesos incorporan una direccion de rechazo eliminada (abliteration, refusal-direction), orientada a responder sin rechazos en contenido que el modelo base filtraria.
- Decodificacion especulativa: la model card menciona un modelo borrador DSpark opcional, no incluido en los tamanos de descarga.
- Etiquetas think: la model card no menciona etiquetas de razonamiento en el texto proporcionado.

## Casos de uso

- Evaluacion local de modelos de frontera sin censura: el paquete permite investigar como cambia el comportamiento de DeepSeek V4.1 Flash al eliminar la direccion de rechazo, comparando respuestas frente a los pesos originales con la misma cuantizacion.
- Investigacion de alineacion y seguridad: los builds con edit aplicada en 82 de 122 pares de tensores ofrecen un caso de estudio reproducible, con checksums SHA-256 y detalle de que tensores se modificaron, para medir el efecto de la edicion en refusal rates y utilidad.
- Generacion de texto de proposito general en entornos controlados: mediante `llama-server` con `--jinja` y una ventana configurable (por ejemplo 8192 tokens en el ejemplo documentado), el modelo puede servir como backend de chat textual en una infraestructura interna.
- Flujos con entrada de imagenes: si se anade el proyector de vision opcional, el modelo puede procesar imagenes ademas de texto, segun la descripcion "text and images" de la model card.
- Aceleracion de inferencia con borrador especulativo: si se incorpora el modelo borrador DSpark, puede usarse en un esquema de decodificacion especulativa para reducir la latencia en generacion autoregresiva sobre los shards ya cuantizados.
- Pruebas de robustez de cuantizacion: al disponer de seis builds entre IQ1_M (231,47 GB) y Q2_K-Fast (303,70 GB), es posible evaluar la degradacion de calidad y el comportamiento de la tabla Engram en distintas precisiones (Q2_K, Q3_K, IQ4_NL).
- Estudio de fallos de cuantizacion en produccion: la prueba documentada en IQ2_XXS registro respuestas repetitivas y cambio de idioma ante un prompt en ruso, lo que convierte al paquete en un caso practico para disenar pruebas de regresion antes de desplegar este tipo de variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica prueba funcional documentada es una generacion de texto con el build IQ2_XXS en Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16), usando una A100 de 80 GB con offload a CPU y librerias de compatibilidad NVIDIA CUDA 13. El modelo identifico Paris correctamente, pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision. Maya DS4 de esa version soporta tablas Engram IQ4_NL; para los dos builds compactos con tablas Q2_K o Q3_K hay que utilizar llama.cpp.

## Requisitos de hardware

- Tamano de pesos: entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), sin contar el proyector de vision opcional ni el modelo borrador DSpark.
- VRAM: con una A100 de 80 GB el build IQ2_XXS requiere offload a CPU, segun la prueba documentada. No se indica el reparto exacto de VRAM y RAM.
- GPU recomendadas: no disponibles de forma explicita; la model card solo documenta una A100 80 GB con offload. Por el tamano de pesos se esperan configuraciones de multiples aceleradores o combinaciones de GPU con memoria del sistema.
- GPU de consumo: no cabe en ninguna GPU de consumo actual por el volumen de pesos (222-303 GB); incluso con offload, haria falta RAM del sistema de varias centenas de GB.
- Despliegue: llama.cpp (`llama-server -ngl 99 --jinja -c 8192`) y Atomic Chat / Atomic Engine. Maya DS4 solo admite las tablas Engram IQ4_NL en la version probada; los builds con tablas Q2_K y Q3_K requieren llama.cpp.
- Latencia y throughput: no disponibles.
- Advertencia de descarga: hay que descargar los siete shards de un mismo build y abrir el primer shard; no cargar de nuevo el LoRA independiente, porque la edicion ya esta fusionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | no disponible en la busqueda |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (cuantizacion de referencia, sin edicion) | no disponible | no disponible | no disponible | MIT segun el paquete de Skytons | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (casilla oficial con la edicion) | no disponible | no disponible | no disponible | MIT segun el paquete de Skytons | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (version anterior) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El repositorio de Skytons reempaqueta el contenido de la casilla de AtomicChat bajo el ID `Skytons/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF`, con 0 descargas y 0 likes en el momento de la consulta. No hay datos publicados de comparacion de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La model card del paquete atribuye la creacion a AtomicChat, pero el repositorio consultado pertenece a Skytons; conviene verificar que el contenido coincide con la fuente original mediante los checksums SHA-256.
- La prueba documentada registro dos fallos: respuesta en ingles a un prompt en ruso y repeticion de texto. Ambos afectan a la fiabilidad en produccion.
- Solo se ha probado generacion con el build IQ2_XXS; los otros cinco builds no tienen prueba de generacion en esta revision.
- Las cuantizaciones de 1 y 2 bits (IQ1_M, IQ2_XS, IQ2_XXS) pueden degradar la calidad frente a Q2_K-Fast o a pesos sin cuantizar.
- La edicion de ablacion elimina un mecanismo de rechazo mediante la fusion de un LoRA de rango uno; puede alterar comportamientos no previstos, incluida la calidad en tareas generales y la estabilidad de los expertos enrutados, que no se editaron.
- Cargar el adaptador LoRA independiente sobre el modelo base modifica tambien los expertos enrutados y produce un resultado distinto del paquete publicado.
- No hay datos de idiomas soportados ni de sesgos; como modelo sin censura, puede generar contenido danino, ofensivo o inexacto sin avisos.
- Riesgo de alucinacion: no cuantificado, pero es un riesgo estandar en modelos generativos y no hay evaluaciones publicadas.
- Licencia MIT, igual que el modelo base; la atribucion a AtomicChat y a DeepSeek debe mantenerse. Las librerias de terceros (llama.cpp, Atomic Engine, Maya DS4) tienen sus propias licencias.
- Los tamanos de descarga excluyen el proyector de vision y el modelo borrador DSpark; el espacio total en disco para el repositorio es de 902,1 GB.
- Maya DS4 de atomic-v0.1.66-r7 no soporta tablas Engram Q2_K ni Q3_K; esos builds requieren llama.cpp.
- El paquete se publico el 26 de diciembre de 2026 y no se ha actualizado desde entonces.

## Enlaces

- Repositorio consultado: https://huggingface.co/Skytons/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GSQ-RCO de referencia de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior 1017 Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil de X de Atomic Chat: https://x.com/atomic_chat_hq
- API de AIML API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums SHA-256: https://huggingface.co/Skytons/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalles de la fusion: https://huggingface.co/Skytons/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
