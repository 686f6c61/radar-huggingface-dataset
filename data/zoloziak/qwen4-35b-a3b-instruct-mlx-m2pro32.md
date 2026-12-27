# zoloziak/Qwen4-35B-A3B-Instruct-mlx-m2pro32

## Resumen

Qwen4-35B-A3B-Instruct-mlx-m2pro32 es una cuantizacion personalizada con MLX del modelo instruct Qwen/Qwen4-35B-A3B, desarrollada por el usuario zoloziak y publicada en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) disenado por Qwen para generacion de texto y conversacion, y esta version concreta redistribuye el presupuesto de bits por clase de tensor para encajar en el hardware concreto de un Apple M2 Pro de 32 GB de memoria unificada.

Frente a una cuantizacion uniforme de 4 bits, esta build deja las rutas criticas para la calidad (atencion, router, embeddings, LM head, shared expert y MTP) en 8 bits y comprime la mayor parte de los expertos a 4-5 bits, logrando un promedio de 5,168 bits por peso y un tamano de repo de 36,2 GB. Se publica como control no abliterado dentro de una coleccion del mismo autor, de modo que las diferencias de capacidad frente a sus variantes sin censura se puedan atribuir a la edicion y no al proceso de cuantizacion.

Su relevancia actual es practica: permite ejecutar localmente un modelo MoE de clase 35B con vision en equipos Apple Silicon de gama alta sin GPU dedicada, con una receta reproducible incluida. No hay resultados de benchmarks publicados; el propio autor indica que la evaluacion esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de vision |
| Parametros totales | 35B en el modelo base (denominacion Qwen4-35B-A3B; no verifique el recuento publicado) |
| Parametros activos | 3B (segun la denominacion A3B; 8 de 256 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por clase de tensor: 4 bits (grupo 64) en gate_proj/up_proj de expertos; 5 bits (grupo 64) en down_proj de expertos; 4 bits (grupo 32) en shards de embeddings N-gram/PLE; 8 bits (grupo 128) en shared expert; 8 bits (grupo 64) en atencion, router, embeddings, LM head y MTP; torre de vision en BF16. Promedio 5,168 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantizacion MLX; receta en recipe-m2pro32.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos con 256 expertos por capa y 8 expertos activos por token, repartidos en 40 capas segun la receta de cuantizacion. Incluye ademas un shared expert, embeddings N-gram/PLE, un modulo MTP (multi-token prediction) y una torre de vision, lo que convierte al modelo en multimodal (texto e imagen). Los datos de entrenamiento del modelo original, la composicion del dataset y el proceso de alineacion (RLHF, DPO u otros) no estan disponibles en la informacion proporcionada.

La innovacion de esta build esta en la cuantizacion selectiva: en lugar de aplicar 4 bits de forma uniforme, el autor asigna bits por clase de tensor. Los caminos sensibles a la precision se mantienen a 8 bits (casi sin perdida) mientras el grueso de parametros de expertos, que solo se activa parcialmente en cada token, se comprime a 4-5 bits. La conversion se realizo con mlx-vlm a partir del checkpoint BF16 del modelo base y la receta exacta se distribuye en recipe-m2pro32.json, lo que permite reproducirla o adaptarla a otros equipos Apple Silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y respuesta a instrucciones, al ser la variante Instruct sin editar del modelo base.
- Capacidades de vision: la torre de vision se mantiene en BF16, de modo que la entrada multimodal por imagen sigue operativa.
- Mezcla de expertos con activacion dispersa: 8 de 256 expertos por token, lo que reduce el coste computacional frente a un denso de 35B.
- Prediccion multi-token (MTP) en la arquitectura, util para decodificacion especulativa.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Ejecucion local en Apple Silicon mediante mlx-vlm.

## Casos de uso

- Asistente conversacional local en un MacBook Pro con M2 Pro de 32 GB: el modelo cabe en memoria unificada con la receta m2pro32 y permite mantener conversaciones privadas sin enviar datos a la nube.
- Analisis de documentos con imagenes en escritorio: al mantener la torre de vision en BF16, se pueden pasar capturas, diagramas o capturas de pantalla al modelo junto con preguntas de texto para extraer informacion.
- Prototipado de aplicaciones de IA en local: desarrolladores que quieran probar un MoE de clase 35B en su equipo antes de desplegarlo en servidor pueden usar esta cuantizacion como referencia de comportamiento del modelo base.
- Evaluacion comparativa de ediciones: al ser el control no abliterado con la misma receta que sus variantes sin censura, sirve para medir el impacto de ediciones de seguridad o alineacion sobre la calidad.
- Generacion de texto asistida en flujos de trabajo offline: redaccion, resumenes y reescritura de contenido en entornos sin conexion, aprovechando que el modelo corre integramente en local.
- Investigacion sobre cuantizacion selectiva: la receta por clase de tensor y el archivo recipe-m2pro32.json permiten estudiar el compromiso entre compresion y calidad en modelos MoE, y replicar el experimento con otros presupuestos de bits.
- Base para fine-tuning o adaptaciones ligeras en Apple Silicon: al estar en formato MLX y safetensors, puede servir como punto de partida para experimentos de ajuste con LoRA en equipos locales, siempre que el entorno MLX lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion esta pendiente y que no hara afirmaciones de rendimiento hasta medirlas.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 36,2 GB en disco; en inferencia necesita aproximadamente ese orden de magnitud en memoria unificada, disenado para un Apple M2 Pro de 32 GB (con margen ajustado y posible uso de swap o carga por capas).
- GPU recomendadas: Apple M2 Pro de 32 GB de memoria unificada es el objetivo declarado. No se proporcionan recomendaciones para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 32 GB o mas de memoria unificada; no hay datos para GPUs de consumo tipo RTX 4090 porque el formato es MLX, no CUDA.
- Opciones de despliegue: mlx-vlm (libreria indicada), con el comando `python -m mlx_vlm.generate --model zoloziak/Qwen4-35B-A3B-Instruct-mlx-m2pro32 --prompt "Hello"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es directamente compatible con ellos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoloziak/Qwen4-35B-A3B-Instruct-mlx-m2pro32 | 35B totales / 3B activos (MoE) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Sin datos en la informacion proporcionada | Apache 2.0 | Hugging Face, BF16 |
| Variantes del mismo autor (Swift, HauhauCS, DavidAU) | 35B totales / 3B activos (MoE) | No disponible | Sin datos en la informacion proporcionada | Apache 2.0 (segun la coleccion) | Hugging Face, misma receta m2pro32 |

El modelo base y las variantes editadas del mismo autor comparten arquitectura y receta de cuantizacion, por lo que la comparativa se centra en si se trata del modelo original (control) o de una edicion sin censura. No hay datos de rendimiento para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluaciones publicadas; no se puede asumir su calidad relativa frente al modelo base BF16 sin medirla.
- La cuantizacion mixta introduce perdida de precision en los expertos comprimidos a 4-5 bits; el propio autor la describe como "casi sin perdida" solo en las rutas a 8 bits, no en el conjunto.
- El campo de idiomas no esta informado; no se puede garantizar el comportamiento multilingue.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje instruct; no hay datos especificos de evaluacion de fidelidad.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y aviso de cambios; el modelo derivado debe conservar la licencia.
- El despliegue esta limitado a entornos MLX (Apple Silicon); no es directamente utilizable en vLLM, llama.cpp u otros motores CUDA.
- El modelo va muy justo en 32 GB de memoria unificada, por lo que la latencia y la estabilidad pueden verse afectadas por presion de memoria en tareas con contexto largo o imagenes.
- El autor lo marca como control no abliterado; no incorpora ediciones de censura, de modo que el filtrado de contenido depende del alineamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoloziak/Qwen4-35B-A3B-Instruct-mlx-m2pro32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion del autor: https://huggingface.co/zoloziak
- Libreria mlx-vlm: no se proporciona URL directa en la informacion; se menciona como dependencia en el README.
