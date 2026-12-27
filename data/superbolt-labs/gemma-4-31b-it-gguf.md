# superbolt-labs/gemma-4-31B-it-GGUF

## Resumen

SuperBolt Gemma 4 31B-IT Dynamic GGUF es una coleccion de cuantizaciones en formato GGUF del modelo `google/gemma-4-31B-it`, producida por superbolt-labs y pensada para su uso con llama.cpp. El modelo base es un transformer denso de 60 capas con Per-Layer Embeddings (PLE) y capacidades nativas de vision-lenguaje (multimodal), comercializado como instructivo (IT) para generacion de texto y tareas de razonamiento y codigo.

La aportacion diferencial de esta version no es el modelo en si, sino el proceso de cuantizacion: matriz de importancia (imatrix) calibrada sobre cinco dominios disjuntos y verificacion con divergencia KL exacta en FP64 frente a la referencia BF16. La repo publica una escalera de diez niveles de cuantizacion, desde Q8_0 (30,39 GiB) hasta IQ1_M (11,61 GiB), junto con el proyector multimodal a precision completa (`mmproj-BF16`, 1,2 GiB) y los ficheros de verificacion.

Es relevante ahora porque permite desplegar un modelo multimodal de 31B en hardware de consumo con cuantizaciones de 4 y 5 bits (20,97 GiB y 23,13 GiB), manteniendo el 89,6 % y el 92,35 % de coincidencia Top-1 frente al modelo de referencia, con recetas de servicio listas para llama-server y contexto configurado hasta 131.072 tokens en el ejemplo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Per-Layer Embeddings (PLE), 60 capas, vision-lenguaje multimodal |
| Parametros totales | 31B (segun el nombre del modelo; recuento de parametros de la repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en la receta oficial de llama-server (`-c 131072`) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF BF16 |
| Tamano del repo | 1,2 GB (solo el fichero mmproj BF16; el resto se descarga por fichero) |
| Biblioteca | llama.cpp |
| Modelo base | google/gemma-4-31B-it |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas que incorpora Per-Layer Embeddings (PLE), una tecnica que introduce representaciones de embedding adicionales por capa para mejorar la calidad sin aumentar de forma proporcional los parametros activos en cada paso. La model card describe el modelo como multimodal nativo (vision-lenguaje), lo que se materializa en el proyector `gemma-4-31B-it-mmproj-BF16.gguf` de 1,2 GiB que se distribuye junto a las cuantizaciones.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni el uso de RLHF, DPO u otras etapas de alineacion del modelo base. Como variante instructiva, el sufijo IT indica que ha pasado por una etapa de ajuste para instrucciones, pero no se detalla el metodo.

La innovacion documentada en esta repo es el pipeline de cuantizacion "SuperBolt Dynamic": una matriz de importancia calibrada con cinco dominios disjuntos (entre ellos matematicas, codigo y uso de herramientas, segun las columnas de KLD por dominio) y una verificacion de divergencia KL en FP64 contra la referencia BF16. Los resultados de esa verificacion se publican en `gguf_5domain_kld.json` y `SHA256SUMS.txt`. La repo marca explicitamente los niveles por debajo de 3 bits (IQ2_XXS e IQ1_M) como pasados del "fidelity cliff" de 2 bits.

## Capacidades

- Generacion de texto en ingles y otras lenguas no especificadas en la informacion disponible.
- Razonamiento y resolucion de problemas, con un KLD por dominio de matematicas de 0,0054 en Q8_0 y 0,0446 en Q4_K_XL.
- Generacion de codigo, con KLD de 0,0277 en Q8_0 y 0,0956 en Q4_K_XL.
- Uso de herramientas (tool use / function calling), evaluado con un KLD especifico de 0,0417 en Q8_0 y 0,1151 en Q4_K_XL.
- Capacidad multimodal de vision-lenguaje mediante el proyector `mmproj-BF16.gguf`, distribuido con todas las cuantizaciones.
- Ejecucion en llama.cpp con `--jinja` para plantillas de chat y soporte de contexto largo (hasta 131.072 tokens en la receta de ejemplo).
- Formato instructivo (IT) orientado a conversacion y seguimiento de instrucciones.
- No se documenta en la informacion disponible un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Servicio local de chat multimodal: arrancar `llama-server` con la cuantizacion Q4_K_XL y el proyector `mmproj-BF16` permite atender conversaciones con imagenes y texto en un unico proceso, con contexto utilizable de hasta 131.072 tokens segun la receta.
- Asistente de codigo en estacion de trabajo: la cuantizacion Q5_K_XL (23,13 GiB) mantiene un KLD de codigo de 0,0507, adecuada para autocompletado, explicacion de funciones y revisiones sobre repositorios grandes merced al contexto largo.
- Agente con uso de herramientas en producción: el KLD especifico de tool use (0,0599 en Q5_K_XL) respalda la integracion del modelo como planificador que emite llamadas a funciones en pipelines internos.
- Analisis de documentos extensos: procesar contratos, informes o transcripciones largas aprovechando la ventana configurable de 131.072 tokens y el ajuste instructivo para resumen y extraccion estructurada.
- Despliegue en GPU de consumo: con Q4_K_XL (20,97 GiB) el modelo cabe en tarjetas de 24 GB, lo que permite usarlo en un portatil o torre con RTX 4090 para tareas de razonamiento y vision sin depender de la nube.
- Evaluacion y benchmarking de cuantizaciones: la repo publica KLD y coincidencia Top-1 por dominio para diez niveles, util como referencia para decidir el compromiso calidad-memoria en un despliegue concreto.
- Transcripcion visual de capturas y diagramas: uso del proyector BF16 para extraer descripciones de imagenes en flujos de documentacion tecnica o soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La repo si publica metricas de fidelidad de la cuantizacion frente al modelo BF16: divergencia KL media, coincidencia Top-1 y KLD por dominio.

| GGUF | Tamano | KLD media | Top-1 % | KLD mat. | KLD cod. | KLD tool |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 30,39 GiB | 0,0677 | 95,76 | 0,0054 | 0,0277 | 0,0417 |
| SB-Q6_K_XL | 27,64 GiB | 0,0903 | 94,53 | 0,0078 | 0,0552 | 0,0591 |
| SB-Q5_K_XL | 23,13 GiB | 0,1306 | 92,35 | 0,0246 | 0,0507 | 0,0599 |
| SB-Q4_K_XL | 20,97 GiB | 0,2229 | 89,60 | 0,0446 | 0,0956 | 0,1151 |
| SB-IQ4_XS | 19,51 GiB | 0,2782 | 88,24 | 0,0560 | 0,1229 | 0,1567 |
| SB-Q3_K_XL | 17,56 GiB | 0,4518 | 84,14 | 0,1079 | 0,2465 | 0,2388 |
| SB-IQ3_XXS | 16,01 GiB | 0,6598 | 79,12 | 0,1837 | 0,3536 | 0,3567 |
| SB-Q2_K_XL | 14,30 GiB | 1,0301 | 75,65 | 0,3260 | 0,5492 | 0,4904 |
| SB-IQ2_XXS | 12,32 GiB | 2,2035 | 58,88 | 0,9186 | 1,7822 | 1,5350 |
| SB-IQ1_M | 11,61 GiB | 4,1763 | 45,23 | 1,7791 | 4,9728 | 3,8169 |

## Requisitos de hardware

- VRAM estimada a partir del tamano del fichero GGUF mas overhead de contexto KV: Q8_0 unos 30,4 GiB; Q6_K_XL 27,6 GiB; Q5_K_XL 23,1 GiB; Q4_K_XL 21,0 GiB; IQ4_XS 19,5 GiB; Q3_K_XL 17,6 GiB; IQ3_XXS 16,0 GiB; Q2_K_XL 14,3 GiB; IQ2_XXS 12,3 GiB; IQ1_M 11,6 GiB. Sumar el proyector multimodal (1,2 GiB) si se usa la entrada de imagen.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090, RTX 4090D) en IQ4_XS o Q4_K_XL; en tarjetas de 16 GB solo caben los niveles de 3 bits o inferiores, con perdida de fidelidad notable (Top-1 de 84,14 % en Q3_K_XL).
- GPU de datacenter recomendadas para los mejores niveles: A100 80 GB o H100 80 GB para Q8_0 y Q6_K_XL; A100 40 GB o H100 40 GB para Q5_K_XL; L40S 48 GB tambien es suficiente para cualquier nivel.
- Opciones de despliegue: llama.cpp (`llama-server` segun la receta de la repo, con `-ngl 99 -fa 1` y cache de contexto cuantizada `-ctk q8_0 -ctv q8_0`), y en principio otros runners capaces de cargar GGUF compatibles con llama.cpp; la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el ejemplo oficial activa `-fa 1` (flash attention) y cache KV cuantizada a q8_0, lo que reduce el consumo de contexto a cambio de una ligera perdida de fidelidad no medida en la repo.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos en la informacion proporcionada que permitan una comparativa numerica precisa. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|
| superbolt-labs/gemma-4-31B-it-GGUF | 31B (sin verificar) | 131.072 tokens (receta) | Apache 2.0 | GGUF | Cuantizaciones con imatrix de 5 dominios y verificacion KLD |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | no disponible | Modelo base original, fuente de las cuantizaciones |
| Otras cuantizaciones GGUF de gemma-4-31B-it | 31B | no disponible | no disponible | GGUF | No disponible en esta informacion |

## Limitaciones y advertencias

- La licencia declarada en la repo es Apache 2.0, pero conviene verificar la licencia del modelo base `google/gemma-4-31B-it` antes de uso comercial, ya que la model card de la repo no la reproduce.
- Los niveles por debajo de 3 bits (IQ2_XXS, IQ1_M) presentan una degradacion severa: KLD media de 2,20 y 4,18 y coincidencia Top-1 de 58,88 % y 45,23 %, respectivamente. La propia repo los califica como pasados del "fidelity cliff" de 2 bits y no los recomienda para producción.
- El recuento de parametros (31B) proviene del nombre del repositorio y no esta verificado por Hugging Face; la repo ocupa solo 1,2 GB, correspondiente al proyector, no al modelo completo.
- No se detallan los idiomas soportados, por lo que el soporte multilingue real no puede confirmarse a partir de la informacion disponible.
- El proceso de cuantizacion, aunque verificado con KL, introduce derivas en tareas de codigo y tool use que crecen al bajar de Q5: por ejemplo, el KLD de codigo pasa de 0,0277 en Q8_0 a 0,0956 en Q4_K_XL.
- Riesgo de alucinacion no evaluado en la informacion disponible; debe valorarse en despliegue con pruebas propias.
- La repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creada el mismo dia que se actualizo; no hay historial de uso publico como para validar la calidad de las cuantizaciones de forma independiente.
- El ejemplo de servicio usa cache KV cuantizada a q8_0, lo que puede afectar a tareas sensibles a precision en contexto muy largo.
- No se documentan resultados de benchmarks estandar, solo metricas de fidelidad frente al BF16, que no miden capacidad absoluta del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion de la familia SuperBolt: https://huggingface.co/collections/superbolt-labs/gemma-4-31b-it-6b2d564f8a4670da58a72683
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Ficheros de verificacion en la repo: `gguf_5domain_kld.json` y `SHA256SUMS.txt` (descargables desde el repositorio)
