# vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3

## Resumen

MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 es una cuantizacion en formato EXL3/REXL3 del modelo borrador (draft) de decodificacion especulativa `openbmb/MiniCPM5-15B-A2.5B-DSpark`, desarrollado por el usuario vcruz305 a partir del modelo original de OpenBMB. No es un modelo generativo autonomo: es un drafter que acelera la inferencia del modelo objetivo `MiniCPM5-15B-A2.5B` prediciendo varios tokens por paso y verificandolos con el modelo grande, sin alterar la distribucion de salida. Sigue la arquitectura DSpark de DeepSeek y comparte el tokenizador y los embeddings congelados del modelo objetivo.

El paquete se distribuye en dos subdirectorios con precisiones mixtas medidas: `4.12bpw/` (recomendado, 320.389.778 bytes) y `3.17bpw/` (277.791.314 bytes), cuantizados con SAGE, un metodo de cuantizacion en precision mixta propio del autor cuyo algoritmo no esta publicado. El borrador tiene 5 capas, 32 cabezas Q y 2 cabezas KV con `head_dim` 128, `block_size` 7 y toma estados ocultos de las capas `[1, 7, 13, 19, 25]` del objetivo. Su relevancia actual es practica: permite servir el modelo objetivo de 15B (2.5B activos, MoE) en una unica RTX 4090 o en un DGX Spark con una receta concreta de TabbyAPI y un fork de ExLlamaV3.

La ficha describe tanto el artefacto cuantizado como el modelo borrador subyacente, del que se dispone de especificaciones y datos de evaluacion en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DSpark (5 capas, 32 cabezas Q / 2 cabezas KV, `head_dim` 128, `block_size` 7, taps en capas [1, 7, 13, 19, 25]) |
| Parametros totales | ~0,43B en el borrador (excluyendo embeddings compartidos y LM head); el modelo objetivo MiniCPM5-15B-A2.5B es MoE de 15B totales |
| Parametros activos | 2,5B en el modelo objetivo (MoE); no aplica al borrador |
| Longitud de contexto | No disponible para el borrador; el entrenamiento uso secuencias de hasta 8.192 tokens; el contexto del objetivo no se detalla en la informacion disponible |
| Tipos de cuantizacion | EXL3/REXL3 con precision mixta SAGE en dos variantes: 4.12bpw y 3.17bpw |
| Idiomas soportados | Ingles, chino y multilingue (heredados del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (`quant_method: "exl3"`), safetensors, libreria exllamav3 |

## Arquitectura y entrenamiento

El borrador DSpark es un modelo auxiliar de 5 capas que consume los estados ocultos intermedios del modelo objetivo en las capas 1, 7, 13, 19 y 25 y propone hasta 7 tokens por paso de forward. Comparte los embeddings de tokens y el LM head congelados del objetivo y se supervisa conjuntamente sobre sus estados ocultos intermedios y sus distribuciones de salida, con una funcion de perdida que combina entropia cruzada, L1 y una perdida de confianza. El entrenamiento uso aproximadamente 2 millones de prompts de instruccion de corpus abiertos (Open-PerfectBlend y datasets internos de matematicas y codigo), con completiones muestreadas del modelo objetivo a temperatura 1,0 y top_p 0,95 en modos thinking y no-thinking, totalizando unos 4 millones de ejemplos y 10.400 millones de tokens durante 10 epocas con AdamW y longitud maxima de 8.192 tokens.

La cuantizacion aplicada en este repositorio es SAGE, un metodo de precision mixta para EXL3 en el que cada tensor usa un valor `K` distinto y los kernels lo leen del propio tensor en tiempo de carga. El metodo no esta publicado. El artefacto requiere el fork de ExLlamaV3 en el commit `105936553aaa3d108fe144a3d4eea1e3286bb775`, que registra la ruta del drafter DSpark y la clase `MiniCPM5MoEForCausalLM`.

## Capacidades

- Prediccion especulativa de hasta 7 tokens por forward pass para acelerar la decodificacion autoregresiva del objetivo sin modificar la distribucion de salida.
- Soporte de modos thinking y no-thinking, entrenado con ejemplos de ambos.
- Longitud media de aceptacion medida de 4,12 tokens en modo thinking con temperatura 0 y 3,82 en modo no-thinking con temperatura 0.
- No genera texto de forma autonoma: su funcion es proponer tokens que el modelo objetivo verifica.
- Multilingue en la medida en que lo es el modelo objetivo (ingles y chino como idiomas principales).
- Integracion con recetas de despliegue de TabbyAPI y SGLang (el modelo objetivo dispone de instrucciones para SGLang en su model card).

## Casos de uso

- Servicio de inferencia acelerado en una unica RTX 4090: la receta del autor combina este drafter con el paquete objetivo `MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw` en TabbyAPI, logrando decodificacion especulativa de hasta 7 tokens por paso en hardware consumer.
- Despliegue en DGX Spark: la misma receta esta pensada para servir el objetivo de 15B MoE en un DGX Spark, donde la memoria unificada permite cargar el objetivo y el borrador de 305,5 MiB sin fragmentar el presupuesto de VRAM.
- Reduccion de latencia en tareas de matematicas y codigo: los datos de aceptacion muestran longitudes medias de 4,98 y 4,41 en modo thinking a temperatura 0, por lo que el borrador es especialmente rentable en dominios de razonamiento estructurado.
- Evaluacion de pipelines de decodificacion especulativa: el paquete con dos bitwidths (4.12bpw y 3.17bpw) permite medir el compromiso entre tamano del borrador y tasa de aceptacion en un mismo entorno.
- Investigacion sobre cuantizacion en precision mixta: al ser un artefacto EXL3 con valores `K` autodescriptivos por tensor, sirve para estudiar el efecto de la cuantizacion del borrador sobre la tasa de aceptacion.
- Integracion en entornos de produccion con ExLlamaV3: el fork especificado expone el drafter DSpark, de modo que se puede incorporar a servidores compatibles con exllamav3 para reducir la latencia por token del objetivo.

## Benchmarks y rendimiento

Los datos disponibles corresponden al borrador original `openbmb/MiniCPM5-15B-A2.5B-DSpark` (longitud media de aceptacion = tokens generados totales divididos por pasos de verificacion especulativa, con `max_new_tokens` de 4.096 en thinking y 2.048 en no-thinking):

| Dominio | Thinking (T=0) | Thinking (T=1.0) | No-thinking (T=0) | No-thinking (T=1.0) |
|---|---:|---:|---:|---:|
| Matematicas | 4,98 | 4,38 | 5,77 | 5,32 |
| Codigo | 4,41 | 3,76 | 4,66 | 3,96 |
| General | 3,67 | 2,97 | 2,89 | 2,59 |
| Agregado | 4,12 | 3,46 | 3,82 | 3,40 |

No se han publicado resultados de benchmarks del artefacto cuantizado con SAGE en la informacion disponible; los valores anteriores son del borrador en BF16.

## Requisitos de hardware

- VRAM del borrador: 305,5 MiB para la variante 4.12bpw y 264,9 MiB para la 3.17bpw, segun los tamanos de fichero publicados.
- VRAM total: la del modelo objetivo MiniCPM5-15B-A2.5B (MoE de 15B totales y 2,5B activos) mas el borrador; el paquete objetivo de referencia esta cuantizado a 2,86bpw.
- GPU recomendadas: una RTX 4090 o un DGX Spark segun la receta del autor; no se detallan otros perfiles en la informacion disponible.
- Despliegue: TabbyAPI sobre el fork de ExLlamaV3 en el commit `105936553aaa3d108fe144a3d4eea1e3286bb775`; el modelo objetivo dispone de instrucciones para SGLang. No se indica soporte de llama.cpp ni Ollama para este artefacto EXL3.
- Latencia y throughput: no disponibles de forma directa; el efecto esperado es un multiplicador de hasta 4,12 tokens aceptados por paso de verificacion en el caso agregado de thinking a temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 (este) | ~0,43B (borrador) | No disponible | Aceptacion agregada 4,12 (thinking, T=0) | Apache 2.0 | EXL3/REXL3, exllamav3 |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | ~0,43B (borrador) | No disponible | Aceptacion agregada 4,12 (thinking, T=0) | Apache 2.0 | BF16 y GGUF |
| openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF | ~0,43B (borrador) | No disponible | No disponible | Apache 2.0 | GGUF |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El borrador no es un modelo autonomo: sin el modelo objetivo y el fork de ExLlamaV3 en el commit indicado no puede utilizarse.
- El metodo de cuantizacion SAGE no esta publicado, lo que limita la reproducibilidad y la auditoria del artefacto.
- Los benchmarks de aceptacion publicados corresponden al borrador en BF16; no hay mediciones de la tasa de aceptacion tras la cuantizacion SAGE.
- La cuantizacion a 3.17bpw puede reducir la tasa de aceptacion frente a 4.12bpw; no se aportan datos comparativos.
- Riesgo de alucinacion y sesgos: los hereda del modelo objetivo, ya que la verificacion se realiza contra el.
- Cobertura idiomatica limitada principalmente a ingles y chino, segun las etiquetas del modelo.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias (fork de ExLlamaV3 y receta de TabbyAPI) deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- Modelo base (borrador original): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Paquete objetivo cuantizado: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw
- Receta de despliegue (TabbyAPI, RTX 4090 / DGX Spark): https://github.com/vcruz305/MiniCPM5-15B-SAGE-EXL3-recipe
- Fork de ExLlamaV3: https://github.com/vcruz305/exllamav3
- Repositorio MiniCPM: https://github.com/OpenBMB/MiniCPM
- Informe tecnico MiniCPM (arXiv:2506.07900): https://arxiv.org/pdf/2506.07900
- Arquitectura DSpark (arXiv:2607.05147): https://arxiv.org/abs/2607.05147
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Pesos GGUF del borrador: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
