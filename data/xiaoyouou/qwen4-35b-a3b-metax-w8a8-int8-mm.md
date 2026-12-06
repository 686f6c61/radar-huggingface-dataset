# XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM

## Resumen

Qwen4-35B-A3B-MetaX-W8A8-INT8-MM es una cuantizacion W8A8 INT8 del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario XiaoYouou. Se trata de una variante de precision reducida generada por un tercero (no por el equipo de Qwen) que conserva la arquitectura Mixture-of-Experts (MoE) del modelo base, su torre de vision nativa y la ventana de contexto de 1.048.576 tokens. El modelo esta empaquetado en formato `compressed-tensors` y verificado en hardware MetaX C550 de 64 GiB con la pila de inferencia FlagOS vLLM.

El modelo base combina una arquitectura MoE con atencion hibrida (lineal y dispersa) y un total de 56.823.261.843 parametros en safetensors, de los cuales aproximadamente 3B estan activos por token. La cuantizacion reduce el peso de 105,84 GiB (BF16) a 78,95 GiB, manteniendo en BF16 las capas sensibles (torre de vision, cabezas de atencion, expertos compartidos, embeddings, `lm_head`, el modulo Engram PLE y la cabeza de prediccion multi-token).

Su relevancia actual es doble: por un lado, demuestra que es posible servir un modelo multimodal de contexto de 1M en aceleradores no-NVIDIA (MetaX C550) con cuantizacion INT8 y decodificacion especulativa; por otro, documenta de forma inusualmente detallada el proceso de cuantizacion (busqueda de coeficiente MSE, SQNR medido) y los resultados de rendimiento en hardware real, lo que lo convierte en una referencia util para quienes despliegan modelos MoE multimodales en entornos con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal y dispersa) y torre de vision nativa |
| Parametros totales | 56.823.261.843 (dato de safetensors; el autor indica 35B nominales) |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W8A8 INT8 (`compressed-tensors`): pesos simetricos por canal, activaciones dinamicas por token; resto en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 fragmentos, `compressed-tensors`), 78,95 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 256 expertos por capa y activacion de aproximadamente 3B parametros por token. La arquitectura incorpora atencion hibrida que mezcla atencion lineal (GDN), atencion dispersa (QSA) y un modulo Indexer, ademas de un modulo Engram PLE que puede descargarse a CPU. Incluye una torre de vision nativa (333 tensores `visual.*`) que habilita la entrada image-text-to-text, y una cabeza de prediccion multi-token (MTP) de BF16 que actua como decodificador especulativo.

Esta publicacion no entrena el modelo: parte de los pesos BF16 oficiales de Qwen y aplica una cuantizacion W8A8 INT8 sobre las capas lineales de los expertos MoE (`gate_proj`, `up_proj`, `down_proj`) en 36 de las 40 capas, que representan el 88,7% del peso residente en memoria. El autor emplea una busqueda en rejilla del coeficiente de recorte `alpha` en el rango [0,80, 1,00] para minimizar el error cuadratico medio de cuantizacion, obteniendo un SQNR medio de 40,38 dB (rel_L2 = 0,957%), ligeramente superior al absmax tradicional (40,31 dB). Las capas 0, 6, 7 y 22, ademas de atencion, expertos compartidos, embeddings, `lm_head`, Engram PLE y `mtp.*`, se mantienen en BF16.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Comprension de imagenes y generacion multimodal image-text-to-text, con soporte estable de mas de 45 imagenes en una sola peticion.
- Procesamiento de contexto ultra-largo: verificado con recuperacion de aguja en 931K tokens (89% de la ventana de 1M).
- Tool calling y function calling estructurado, con soporte de llamadas paralelas a multiples herramientas y salida JSON valida.
- Razonamiento agente multi-paso con modo de razonamiento configurable (`reasoning_effort`).
- Generacion de codigo (validado con plantilla `qwen3_coder`) y cadenas de pensamiento matematicas.
- Decodificacion especulativa nativa mediante MTP-2, con etiquetas think para el modo de razonamiento.
- Capacidad de offload del modulo Engram PLE a CPU para reducir la VRAM residente.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: el modelo puede procesar informes de 180K tokens con decenas de figuras en una sola peticion, gracias a la ventana de 1M y a la torre de vision conservada en BF16.
- Agentes de atencion al cliente con herramientas: el soporte de tool calling estructurado (100% de exito en las pruebas del autor) permite integrar el modelo en flujos de resolucion de incidencias con llamadas a APIs internas.
- Generacion de codigo en pipelines de CI/CD: la plantilla `qwen3_coder` y la decodificacion MTP-2 ofrecen hasta 99,8 tok/s en tareas de codigo Python, adecuado para autocompletado y revision automatizada.
- Recuperacion aumentada sobre corpus masivos: con hasta 2,82M tokens de KV cache por instancia TP=2, se pueden mantener sesiones de RAG con historiales extensos sin truncar.
- Despliegue en infraestructura no-NVIDIA: es una de las pocas opciones verificadas para MetaX C550, lo que permite servir modelos multimodales de gran tamano en entornos con aceleradores domesticos.
- Procesamiento por lotes de alta concurrencia: en configuracion de 8x C550 con 4 instancias TP=2 se alcanzan 257,5 TPS en regimen caliente con 64 peticiones concurrentes.
- Investigacion sobre cuantizacion: el recetario detallado (busqueda MSE, SQNR, capas protegidas) sirve como referencia para replicar el proceso en otros modelos MoE.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento en hardware MetaX C550, no benchmarks academicos estandar.

| Prueba | Entrada | TTFT | Prefill / Decode | Resultado |
|---|---|---|---|---|
| NIAH 342K | 342.308 tok | 106,71 s | 3.208 tok/s | Encontrado (FOUND=True) |
| NIAH 931K | 931.260 tok | 379,90 s | 2.451 tok/s | Encontrado (FOUND=True) |
| Multimodal 52K + 45 imagenes | 51.820 tok | 10,55 s | 4.911 / 56,2 tok/s | HTTP 200, sin errores |
| Multimodal 184K + 42 imagenes | 183.038 tok | 54,10 s | 3.384 / 55,6 tok/s | HTTP 200, sin errores |

| Tarea (MTP=0 vs MTP=2) | MTP=0 | MTP=2 | Aceleracion |
|---|---|---|---|
| Pregunta corta (160 tok) | 42,8 tok/s | 76,6 tok/s | 1,79x |
| Cadena matematica (512 tok) | 42,8 tok/s | 158,3 tok/s | 3,70x |
| Tool calling de agente | 48,7 tok/s | 88,6 tok/s | 1,82x |
| Generacion de codigo Python (768 tok) | ~43-56 tok/s | 99,8 tok/s | ~1,8-2,3x |

Tasa de aceptacion MTP: 86,5% en posicion 0 y 52,0% en posicion 1 (2,385 tok/step). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,23 GiB por GPU en TP=2 con Engram PLE descargado a CPU; 21,23 GiB por GPU con MTP-2 activo.
- GPU verificadas: MetaX C550 de 64 GiB (2 por instancia TP=2; 8 por servidor para 4 instancias).
- No se ha verificado en GPUs de consumo (RTX 4090, etc.); el peso total de 78,95 GiB y la necesidad de `compressed-tensors` con vLLM lo hacen inviable en una sola GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: FlagOS vLLM (verificado); el formato `compressed-tensors` es compatible con vLLM estandar, aunque el autor solo documenta la ruta FlagOS/MetaX.
- KV cache: 2.821.469 tokens por instancia TP=2 con MTP-2 (2,69x la ventana de 1M); 3.284.910 tokens sin MTP.
- Throughput agregado en 8x C550: hasta 257,5 TPS de salida en regimen caliente con 64 peticiones concurrentes; 868,6 TPS en decodificacion pura de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base BF16) | 56,8B (3B activos) | 1M | Multimodal | Apache-2.0 | Hugging Face |
| Este modelo (W8A8 INT8) | 56,8B (3B activos) | 1M | Multimodal | Apache-2.0 | Hugging Face |
| Modelos MoE INT8 de terceros comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks academicos que permitan una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documenta soporte de castellano ni de otros idiomas.
- No se han publicado evaluaciones academicas (MMLU, HumanEval, GSM8K) que permitan estimar la degradacion de calidad frente al modelo BF16.
- La cuantizacion W8A8 INT8 introduce un error medido de rel_L2 = 0,957%; el impacto en tareas de razonamiento complejo no esta cuantificado.
- Es una publicacion de un tercero (XiaoYouou), no oficial de Qwen; no hay garantias de mantenimiento ni de soporte.
- El rendimiento esta verificado exclusivamente en MetaX C550 con FlagOS vLLM; el comportamiento en NVIDIA u otras pilas no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y de las dependencias de cuantizacion.
- Riesgo de alucinacion inherente a los modelos generativos, no mitigado de forma especifica en esta publicacion.
- El modo MTP=3, 4 o 5 no es estable en C550 (limitaciones de memoria compartida y alineacion); solo MTP=2 esta verificado como optimo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
