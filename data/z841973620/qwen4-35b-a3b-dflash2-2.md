# Z841973620/Qwen4-35B-A3B-DFlash2

## Resumen

Qwen4-35B-A3B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa, publicado por el usuario Z841973620 en Hugging Face, disenado para acelerar la inferencia del modelo base Z841973620/Qwen4-35B-A3B-NVFP4. No es un modelo generativo autonomo: se trata de un adaptador de tipo `DFlash2DraftModel` con 5 capas causales con GQA que propone bloques de tokens candidatos que el modelo principal verifica en paralelo, reduciendo el coste por token generado en despliegues con vLLM.

El artefacto pesa 1,3 GB y contiene 395.158.784 parametros en 81 tensores BF16 en un unico archivo Safetensors, con dimension oculta de 2048 y vocabulario de 248.320 tokens. Su relevancia practica reside en que permite aplicar decodificacion especulativa sobre un modelo MoE de 35B parametros totales y 3B activos (segun la nomenclatura del identificador) sin necesidad de reentrenar el modelo base, siempre que el motor de inferencia soporte la arquitectura DFlash2 y la seleccion de candidatos por rango.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales con GQA (modelo borrador para decodificacion especulativa) |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no disponible (el identificador del modelo base sugiere 3B activos, dato no verificado) |
| Longitud de contexto | Maximo de posiciones configurado en 1M; el motor de evaluacion impone un limite de 128K |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base referenciado es NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (un unico archivo, BF16) |
| Dimension oculta / vocabulario | 2048 / 248.320 |
| Atencion | 16 cabezas de consulta, 2 cabezas KV, 128 dimensiones por cabeza |
| Ventana deslizante | 2048 tokens por capa |
| Bloque de verificacion | 1 token conocido + 7 tokens borrador, `block_size=8` |
| Selector de candidatos | rango 256, reordena entre los Top-16 candidatos de cada posicion |
| Capas de caracteristicas del modelo principal | `[19, 23, 27, 31, 35]`, tomando `block_input` antes de la atencion |
| Cache KV del borrador | BF16, 5120 bytes por token en cache |
| Libreria | vllm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura de borrador especulativo denominada `DFlash2DraftModel`, compuesta por 5 capas causales con atencion de consultas agrupadas (GQA) de 16 cabezas de consulta y 2 cabezas KV de 128 dimensiones, con una ventana deslizante de 2048 tokens por capa. La dimension oculta es 2048 y el vocabulario de 248.320 tokens. El borrador consume caracteristicas internas del modelo principal extraidas de las capas 19, 23, 27, 31 y 35 (concretamente la entrada de bloque previa a la atencion, `block_input`), lo que le permite condicionar sus propuestas al estado intermedio del modelo verificado.

El mecanismo de decodificacion especulativa opera con bloques de verificacion de 8 tokens: 1 token conocido mas 7 tokens borrador. Un selector de candidatos de rango 256 reordena, en cada posicion, las 16 mejores propuestas antes de la verificacion, lo que reduce el numero de candidatos que el modelo principal debe comprobar. La cache KV del borrador ocupa 5120 bytes por token en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no documenta el proceso de entrenamiento.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre el modelo base Qwen4-35B-A3B-NVFP4.
- Propuesta de bloques de hasta 7 tokens por paso de verificacion (`block_size=8`).
- Reordenacion de candidatos mediante un selector de rango 256 sobre los Top-16 por posicion.
- Condicionamiento a caracteristicas intermedias de 5 capas del modelo principal (19, 23, 27, 31 y 35).
- Soporte de ventana deslizante de 2048 tokens por capa y posiciones configuradas hasta 1M (limitadas a 128K en el motor de evaluacion).
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni razonamiento multi-paso por si mismo, y no se documentan capacidades multilingues, de vision ni de audio.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: el borrador se carga junto al modelo base Qwen4-35B-A3B-NVFP4 para reducir la latencia por token generado mediante verificacion especulativa de bloques de 8 tokens, aprovechando que el modelo principal verifica 7 propuestas en una sola pasada.
- Servicio de chat de baja latencia: en despliegues interactivos donde el tiempo hasta el primer token y el tiempo por token son criticos, la decodificacion especulativa con un borrador de 395M parametros amortiza el coste de verificacion del modelo MoE de 35B.
- Generacion de codigo en pipelines de CI/CD: para tareas de autocompletado o generacion de parches donde se requiere throughput alto, el borrador permite aumentar tokens por segundo sin cambiar el modelo verificado ni la calidad de las salidas.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el artefacto sirve como referencia reproducible para medir la tasa de aceptacion de tokens borrador y el speedup frente a decodificacion autoregresiva estandar en un MoE de 35B.
- Despliegue con cuantizacion NVFP4 del modelo base: al estar disenado como adaptador del checkpoint NVFP4, permite mantener el modelo principal en precision reducida mientras el borrador opera en BF16 con un coste de memoria adicional de 1,3 GB.
- Investigacion sobre selectores de candidatos: el selector de rango 256 con reordenacion Top-16 por posicion es un componente aislado y medible, util para estudiar el impacto del reordenamiento en la tasa de aceptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion de tokens, speedup medido, ni comparativas de latencia o throughput frente a decodificacion autoregresiva.

## Requisitos de hardware

- VRAM del borrador: 1,3 GB en BF16 para los pesos (395.158.784 parametros en 81 tensores BF16), mas la cache KV del borrador a 5120 bytes por token en cache.
- VRAM total: debe sumarse la del modelo base Qwen4-35B-A3B-NVFP4, cuyo requisito no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El modelo esta etiquetado para vLLM, lo que en la practica implica GPUs con soporte de ese motor (por ejemplo, series A100, H100 o RTX con suficiente memoria para el modelo base), pero no hay recomendaciones explicitas en la model card.
- Cabe en GPU de consumo: el borrador por si solo si (1,3 GB), pero el despliegue completo depende del modelo base, cuyo tamano en memoria no se especifica.
- Opciones de despliegue: vLLM es la libreria declarada (`library_name: vllm`). No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2 | 395.158.784 (borrador) | 1M configurado, 128K en motor de evaluacion | Borrador de decodificacion especulativa para Qwen4-35B-A3B-NVFP4 | apache-2.0 | Hugging Face, 73 descargas |
| Qwen4-35B-A3B-NVFP4 | no disponible (identificador sugiere 35B totales, 3B activos) | no disponible | Modelo base verificado | no disponible | Hugging Face (referenciado como base_model) |
| Otros borradores de decodificacion especulativa | no disponible | no disponible | Borrador especulativo | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto efectivo o calidad de aceptacion con alternativas concretas.

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona acoplado al modelo base Z841973620/Qwen4-35B-A3B-NVFP4 y requiere un motor que implemente la arquitectura DFlash2DraftModel; no es compatible con motores genericos que solo carguen transformers estandar.
- El limite de posiciones configurado es 1M, pero el motor de evaluacion lo restringe a 128K; no hay garantia de comportamiento correcto por encima de ese limite.
- La ventana deslizante de 2048 tokens por capa limita la informacion que el borrador puede atender directamente, lo que puede reducir la tasa de aceptacion en contextos muy largos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue; al ser un borrador, los errores se manifiestan como propuestas rechazadas por el verificador, no como salidas directas.
- La licencia apache-2.0 permite uso comercial del artefacto, pero el uso en produccion queda condicionado por la licencia y los terminos del modelo base, no documentados aqui.
- El recuento de parametros y el tamano del repositorio (1,3 GB) corresponden al borrador; no deben usarse para inferir el tamano de pesos ni la VRAM del modelo principal.
- El modelo tiene 73 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni resultados de benchmarks publicados; se recomienda evaluar la tasa de aceptacion en el caso de uso concreto antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
