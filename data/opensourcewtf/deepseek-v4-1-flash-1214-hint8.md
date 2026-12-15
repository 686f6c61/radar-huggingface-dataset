# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8

## Resumen
DeepSeek-V4.1-Flash-1214-HINT8 es un empaquetado cuantizado del modelo de mezcla de expertos (MoE) DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario OpensourceWTF el 15 de diciembre de 2026 para el servidor de inferencia mlx-serve sobre Apple silicon. El paquete conserva los valores de los pesos del release original (tronco en MXFP8 y expertos enrutados en MXFP4) y añade una copia int8 de 100 matrices del tronco de las capas 0 a 19, denominada HINT8-RF (Hadamard-rotated int8 con una escala f32 por fila), que se emplea solo en la fase de prefill.

El objetivo es acelerar el prefill en chips Apple de la serie M aprovechando las unidades int8 de los aceleradores neuronales, manteniendo el resto de cálculos con los valores originales de DeepSeek. El paquete ocupa aproximadamente 510 GB (475 GiB) en disco y está diseñado para ejecutarse en un Mac con M5 Ultra y 512 GB de memoria unificada mediante el plugin `nvfp4_ds41` de CommunityServe.

En el momento de la publicación, la subida está en curso: el repositorio contiene únicamente la model card y la licencia, el plugin no es público y el comando de servicio está pendiente, por lo que el paquete todavía no se puede servir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el modelo base DeepSeek-V4.1-Flash-1214 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 32.768 tokens (medición de memoria pico del modelo base; el contexto máximo no se indica) |
| Tipos de cuantización | MXFP8 (tronco), MXFP4 (expertos enrutados), HINT8-RF int8 (copia del tronco, capas 0-19), LM head a 8 bits en grupos de 64 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye `hint8/trunk.safetensors` y `model-mxfp8-scales.safetensors`) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos de DeepSeek. El paquete no reentrena ni modifica los valores de los pesos: el tronco se almacena en MXFP8 (códigos FP8 E4M3 con una escala potencia de dos por cada 32 valores de una fila) y los expertos enrutados en MXFP4 (códigos E2M1 con una escala potencia de dos por cada 32 valores). También incluye las dos tablas Engram de DeepSeek en las capas 1 y 14, cuyo formato definitivo está pendiente de confirmar (FP8 de unos 101,4 GB cada una o MXFP4 de unos 52 GB cada una).

La innovación principal del paquete es la copia int8 HINT8-RF: 100 matrices del tronco de las capas 0 a 19 se rotan por bloques de 256 valores con una matriz de Hadamard con signo de 256 puntos, se cuantizan a int8 con una escala f32 por fila (`s = max(a / 127, 1e-20)`, donde `a` es el mayor valor absoluto de la fila rotada) y se usan solo en prefill con pasadas de 1.024 tokens o más. Durante el prefill, los kernels rotan cada fila de activación del mismo modo y la redondean a int8 con una escala por fila; las sumas enteras son exactas, por lo que la pérdida proviene del redondeo de pesos y activaciones. El paquete también incluye `draft-vocab.txt`, el vocabulario del borrador integrado DSpark de DeepSeek, y un `config.json` modificado con la entrada `omlx_deepseek_v41.engram_tables` y el marcador `hint8_trunk`. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Generación de texto y razonamiento mediante el modelo base DeepSeek-V4.1-Flash-1214 (capacidades específicas no detalladas en la información disponible).
- Prefill acelerado en int8 en las capas 0 a 19 mediante la copia HINT8-RF, activada automáticamente al detectar el marcador `hint8_trunk` en `config.json` (nivel 5 del interruptor `NVFP4_DS41_PF_INT8`).
- Decodificación especulativa con el borrador integrado DSpark (se incluye `draft-vocab.txt`).
- Modo sin pérdidas disponible: con `NVFP4_DS41_PRECISION=lossless` y `NVFP4_DS41_HEAD8=0` se sirven los valores originales de DeepSeek en todas las capas y el LM head en BF16.
- LM head cuantizado a 8 bits en grupos de 64 generado al cargar, activado por defecto.
- Soporte de tool calling, agentes, multilingüismo, visión u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso
- Servicio local de LLM en Apple silicon: el paquete está pensado para mlx-serve con el plugin `nvfp4_ds41` en un Mac con M5 Ultra y 512 GB de memoria unificada, lo que permite ejecutar un MoE de gran tamaño en hardware de escritorio.
- Procesamiento de prompts largos: la copia int8 HINT8-RF acelera el prefill en pasadas de 1.024 tokens o más, adecuada para tareas de resumen, análisis de documentos extensos o RAG con contextos de hasta 32.768 tokens.
- Evaluación de cuantización en prefill: útil para investigadores que comparan el nivel 5 (copia int8 almacenada) con el nivel 4 (int8 generado al cargar con otro cuantizador y kernel) y miden el impacto en calidad mediante KLD.
- Despliegue con modo sin pérdidas: con las variables de entorno adecuadas se puede servir el modelo con los valores exactos de DeepSeek, útil como referencia de calidad frente a las variantes cuantizadas.
- Generación con decodificación especulativa: el borrador DSpark incluido permite reducir la latencia de decodificación en el servidor mlx-serve.
- Investigación sobre formatos de cuantización: el formato HINT8-RF (rotación Hadamard + int8 con escala por fila) sirve como caso de estudio reproducible para técnicas de cuantización que aprovechan unidades int8.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que la precisión "as served" (con la copia int8 y el LM head a 8 bits) está pendiente, y que la copia int8 con LM head en BF16 supera la regla del autor para cambios con pérdida. La velocidad está pendiente de remedición en la build del plugin fijada por el pull request. La memoria pico medida en el modelo base es de 327,1 GB a 32.768 tokens de contexto con las tablas Engram en FP8 en la ruta de pesos `ssd`; para este paquete está pendiente.

## Requisitos de hardware
- VRAM/memoria unificada: el paquete ocupa unos 510 GB (475 GiB) en disco; la memoria pico medida en el modelo base es de 327,1 GB a 32.768 tokens de contexto con las tablas Engram en FP8 en la ruta `ssd`. Para este paquete, la memoria pico está pendiente.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada (requisito indicado por el autor para el plugin `nvfp4_ds41`).
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamaño del paquete.
- Opciones de despliegue: mlx-serve con el plugin `nvfp4_ds41` de CommunityServe (no público todavía); el plugin compila con ajuste de kernels TurboNAX. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están indicadas en la información disponible.
- Latencia y throughput: pendientes de medición.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos.

## Limitaciones y advertencias
- El paquete no se puede servir todavía: la subida está en curso, el repositorio solo contiene la model card y la licencia, el plugin no es público y el comando de servicio está pendiente.
- La precisión "as served" (copia int8 más LM head a 8 bits) está pendiente de verificación; solo se indica que la copia int8 con LM head en BF16 supera la regla del autor para cambios con pérdida.
- El formato de las tablas Engram y la memoria pico de este paquete están pendientes de confirmar.
- La cuantización del LM head a 8 bits se aplica por defecto a todos los paquetes que sirve el plugin; para evitarla hay que configurar `NVFP4_DS41_HEAD8=0`.
- La copia int8 solo se usa en prefill de las capas 0 a 19 y en pasadas de 1.024 tokens o más; el resto de cálculos usa los valores originales.
- Licencia MIT: permite uso comercial, pero el modelo base y el plugin pueden tener condiciones propias no detalladas aquí.
- Sesgos, riesgo de alucinación, limitaciones de idioma y caveats de producción del modelo base: no disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
