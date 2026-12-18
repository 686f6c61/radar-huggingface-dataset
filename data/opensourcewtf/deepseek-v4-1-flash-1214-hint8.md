# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8

## Resumen

DeepSeek-V4.1-Flash-1214-HINT8 es un pack cuantizado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, el modelo de mezcla de expertos (MoE) de DeepSeek, publicado por el usuario OpensourceWTF el 15 de diciembre de 2026. No es un modelo entrenado desde cero, sino una conversion de pesos orientada a servir el modelo en Apple silicon mediante el plugin `nvfp4_ds41` de mlx-serve, probado sobre un Mac con M5 Ultra y 512 GB de memoria unificada.

El pack combina tres formatos: el tronco en MXFP8 con los mismos valores que la release, los expertos enrutados en MXFP4 sin cambios, y una copia int8 adicional del tronco (matrices de las capas 0 a 19) que se usa en prefill para aprovechar las unidades int8 de los aceleradores neuronales. Las dos tablas de n-gramas (Engram) de las capas 1 y 14 se recuantizan de FP8 a un formato propio de 4 bits (HINT4XL), cambio con perdida que el autor declara como excepcion aceptada a su propia regla de calidad.

Su relevancia es practica: demuestra que un MoE de gran tamano puede servirse en un solo Mac con memoria unificada de 512 GB, con un prefill medido de 6.366,9 tok/s, un 39,2 % por encima de la release nativa, y una divergencia respecto al modelo original de KLD medio 0,011725 y coincidencia top-1 del 95,802 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tablas de n-gramas Engram; formato de inferencia MXFP8/MXFP4/HINT8/HINT4XL |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se midio con contexto de 32.768 tokens) |
| Tipos de cuantizacion | MXFP8 (tronco), MXFP4 (expertos enrutados), HINT8-RF int8 con escala f32 por fila (copia del tronco), HINT4XL 4 bits (tablas de n-gramas), BF16 (LM head) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (424,03 GB en disco; 394,9 GiB) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repo | 424,0 GB |
| Descargas | 116 |
| Fecha de publicacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de DeepSeek con dos tablas Engram, tablas grandes de busqueda de n-gramas situadas en las capas 1 y 14. En la release original el tronco se almacena en FP8 E4M3 con una escala de potencia de dos por cada tile de 32 x 32, los expertos enrutados en MXFP4 y las tablas Engram en FP8.

Este pack no reentrena nada: renombra y reetiqueta los tensores para que el plugin pueda leerlos y anade un fichero de escalas. Las matrices del tronco pasan a MXFP8 (codigos E4M3 y una escala de potencia de dos por cada 32 valores de una fila), manteniendo los mismos valores que la release. Los expertos enrutados conservan los mismos bytes en MXFP4. Las tablas Engram se recuantizan a HINT4XL, un formato de fila de 4 bits con 4,625 bits por valor, que ocupa 56,83 GB por tabla frente a unos 101,4 GB en FP8; es un cambio con perdida. Ademas se anade `hint8/trunk.safetensors`, una copia int8 en formato HINT8-RF (codigos int8 con una escala f32 por fila) de 100 matrices de pesos de las capas 0 a 19, de 2,57 GB, que el plugin emplea en prefill de pasadas de 1.024 tokens o mas sobre las unidades int8 de la GPU. El LM head permanece en BF16.

El plugin `nvfp4_ds41` 0.3.0 activa la copia int8 automaticamente al detectar la marca `hint8_trunk` en `config.json` (nivel 5 del interruptor `NVFP4_DS41_PF_INT8`). El pack incluye tambien `draft-vocab.txt`, el vocabulario del borrador DSpark, el drafter integrado de DeepSeek, lo que apunta a decodificacion especulativa. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash; no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante el borrador DSpark (se incluye `draft-vocab.txt`).
- Prefill acelerado con copia int8 del tronco en pasadas de 1.024 tokens o mas.
- Ejecucion en Apple silicon con memoria unificada mediante mlx-serve y el plugin `nvfp4_ds41`.

## Casos de uso

- Inferencia local de un MoE grande en un Mac de alta gama: con un M5 Ultra y 512 GB de memoria unificada el pack cabe completo, incluidas las tablas Engram en memoria (pico medido de 447,9 GB a 32.768 tokens de contexto), lo que permite trabajar con modelos de esta escala sin servidores GPU dedicados.
- Procesamiento de prompts largos en local: el prefill de 6.366,9 tok/s en prompts de unos 17.600 tokens (greedy, media de 3) lo hace adecuado para tareas de lectura y resumen de documentos extensos en estaciones Apple.
- Investigacion sobre cuantizacion: el pack documenta de forma medible el impacto de recuantizar tablas de n-gramas de FP8 a 4 bits (KLD medio 0,011725, top-1 identico 95,802 %, ratio de perplejidad 1,00165), por lo que sirve como referencia para estudiar tolerancia a la perdida en tablas de busqueda.
- Evaluacion de plugins de serving: permite reproducir la comparativa entre el nivel 5 (copia int8 precalculada) y el nivel 4 (cuantizacion int8 en carga) del interruptor `NVFP4_DS41_PF_INT8`.
- Desarrollo de servidores LLM para Apple silicon: los autores del plugin pueden usar el pack como caso de prueba de integracion de formatos MXFP8, MXFP4, HINT8 y HINT4XL en mlx-serve.
- Despliegue de un asistente de codigo o chat interno en entornos con requisitos de soberania de datos, al no salir del equipo local y tener licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de calidad y velocidad que aporta el autor son:

| Metrica | Valor | Contexto de medida |
|---|---|---|
| KLD medio frente a nativo | 0,011725 | Servido con el pack |
| Coincidencia top-1 | 95,802 % | Servido con el pack |
| Ratio de perplejidad | 1,00165 | Servido con el pack |
| Prefill | 6.366,9 tok/s | Prompts de unos 17.600 tokens, greedy, media de 3 |
| Mejora de prefill frente a la release nativa | 39,2 % | Misma prueba, layout nativo |
| Memoria pico | 447,9 GB | Contexto de 32.768 tokens, tablas Engram en memoria |
| Decode | No comparado de forma equivalente | Ver seccion Speed de la model card |

## Requisitos de hardware

- VRAM/memoria: 424,03 GB en disco; pico medido de 447,9 GB de memoria unificada a 32.768 tokens de contexto con las tablas Engram en memoria. Sin las tablas Engram el pack ocupa 310,36 GB.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada, unica configuracion indicada por el autor.
- GPU consumer: no cabe en tarjetas consumer (RTX 4090, etc.); el propio autor lo plantea para Apple silicon de gama alta.
- Opciones de despliegue: mlx-serve con el plugin `nvfp4_ds41` 0.3.0 de CommunityServe/plugins. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 6.366,9 tok/s en prompts de unos 17.600 tokens; el decode no se comparo de forma equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HINT8 (este pack) | No disponible | No disponible | KLD 0,011725 vs nativo; prefill 6.366,9 tok/s | MIT | Hugging Face, 116 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (release nativa) | No disponible | No disponible | Referencia; el pack mejora su prefill un 39,2 % en layout nativo | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La recuantizacion de las tablas Engram a HINT4XL es con perdida y el propio autor la declara como excepcion aceptada a su regla de calidad; puede degradar tareas dependientes de n-gramas.
- La copia int8 solo cubre 100 matrices de las capas 0 a 19 y solo se usa en prefill con pasadas de 1.024 tokens o mas; no acelera el decode.
- El pack esta pensado para mlx-serve con el plugin `nvfp4_ds41` 0.3.0; fuera de ese entorno no hay garantia de compatibilidad.
- Requiere hardware Apple de gama muy alta (M5 Ultra, 512 GB); no es desplegable en GPU consumer.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano ni VRAM.
- Licencia MIT: permite uso comercial, pero el modelo base y sus pesos derivados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos de esta conversion.
- La metadata del repo no indica pipeline ni idiomas, por lo que la integracion automatica en herramientas que dependan de esos campos puede fallar.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Commit del plugin nvfp4_ds41 0.3.0: https://github.com/CommunityServe/plugins/commit/5feb856afb8f3e2d0ac46a4979f69a0cd8d7ff83
- Pull request 129: https://github.com/CommunityServe/plugins/pull/129
