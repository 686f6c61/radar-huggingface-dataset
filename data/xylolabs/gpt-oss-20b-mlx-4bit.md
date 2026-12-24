# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo gpt-oss-20b de OpenAI, publicada por Xylolabs para su ejecucion en Apple silicon mediante la libreria mlx-lm sobre el framework MLX. Resuelve el problema de desplegar un modelo de 20.000 millones de parametros en equipos con memoria unificada limitada: reduce el peso a 11,5 GB manteniendo un grado de fidelidad respecto a los pesos originales que el autor cuantifica con divergencia KL y tasa de acuerdo top-1.

El modelo hereda la arquitectura y capacidades de su base (openai/gpt-oss-20b), un transformer de mezcla de expertos (MoE) con ventana de contexto de 32K segun la tabla de recomendaciones de hardware de la model card. La ficha es relevante ahora porque permite inferencia local de un modelo instructivo de OpenAI en Macs (de 128 GB o mas de memoria unificada segun la guia del autor) y porque el autor publica variantes de 3, 6 y 8 bits junto a benchmarks de cuantizacion, lo que facilita elegir el compromiso tamano/precision.

El repositorio tiene 963 descargas y ultima actualizacion el 23 de diciembre de 2026; los pesos de 4 bits fueron reemplazados el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el modelo base gpt-oss-20b; no se detalla en la model card |
| Parametros totales | 20.000 millones (denominacion del modelo base); recuento exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware del autor) |
| Tipos de cuantizacion | 4 bits en formato MLX (bpw inferior a 4,5; el autor indica que es para entornos con memoria limitada). El autor publica tambien variantes MLX de 3, 6 y 8 bits |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 (incluye ficheros LICENSE, USAGE_POLICY y NOTICE) |
| Formato de pesos | Safetensors para MLX (libreria mlx-lm 0.32.2); tamano del repositorio 11,5 GB, fichero de pesos de 11,468 GB |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura ni el entrenamiento: se limita a indicar que los pesos proceden de openai/gpt-oss-20b y se ejecutan con mlx-lm sobre MLX. Por el nombre del modelo base se trata de un transformer de mezcla de expertos de 20.000 millones de parametros; el numero de expertos, los parametros activos por token, la composicion del dataset y el uso de RLHF o DPO no se detallan en la informacion disponible.

La aportacion tecnica de este repositorio es la cuantizacion a 4 bits adaptada a MLX y su evaluacion frente a los pesos originales (expertos en MXFP4 y resto de pesos en BF16, segun la referencia declarada). El autor mide divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas (answer check). No se indica el metodo de cuantizacion empleado (por ejemplo, grupo de cuantizacion, calibracion o tipo de escala).

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Razonamiento y respuestas a preguntas: el answer check del autor (7/7) verifica respuestas a un conjunto reducido de preguntas.
- Generacion de codigo y matematicas: no documentado en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Modo de razonamiento (thinking): la model card no lo menciona en esta cuantizacion.
- Capacidades multilingues: no documentado; los idiomas soportados figuran como no disponibles.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple silicon: ejecutar el modelo con `mlx_lm.generate` en equipos con memoria unificada de 128 GB o mas, aprovechando los 11,5 GB de pesos y la ventana de 32K declarada por el autor.
- Asistentes conversacionales en local sin conexion: el pipeline declarado es text-generation y conversational, por lo que sirve para dialogos de uso personal o interno sin enviar datos a un servicio externo.
- Evaluacion de cuantizaciones en investigacion: el autor publica KL, top-1 y answer check por variante (3, 4, 6 y 8 bits), lo que permite estudiar el compromiso entre tamano y fidelidad en un modelo MoE de 20.000 millones de parametros.
- Prototipado en portatiles con MLX: usar los 11,5 GB como version de desarrollo para validar prompts y flujos antes de pasar a la variante de 8 bits o a los pesos originales.
- Procesado de documentos largos: con 32K de contexto se pueden resumir o consultar documentos de decenas de paginas en una sola pasada, siempre que la memoria del equipo lo permita.
- Generacion de respuestas en herramientas de escritorio para macOS: integrar mlx-lm en una aplicacion nativa y servir el modelo por debajo de la capa de interfaz.
- Banco de pruebas de prompts con contexto largo: comparar respuestas frente a los pesos originales usando las metricas que acompanan al repositorio.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos originales, no benchmarks estandar de tareas.

| Variante MLX | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |
| 4-bit (este modelo) | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: pesos de 11,468 GB en 4 bits; el autor recomienda equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con contexto de 32K. El consumo total (pesos mas cache KV) no se detalla.
- GPU: solo se documenta Apple silicon con MLX; no hay datos para A100, H100, RTX 4090 ni otras GPU.
- Consumer GPU: no se documenta compatibilidad con GPU de consumo NVIDIA o AMD en esta ficha.
- Despliegue: `pip install mlx-lm==0.32.2` y `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-4bit --prompt "..."`; el autor enlaza tambien mlx-lm y una guia Model Zoo. No se indican opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Alternativas de memoria: el autor publica variantes de 3 bits (9,981 GB), 6 bits (11,772 GB) y 8 bits (12,076 GB) para quien necesite menos memoria o mas precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Prestaciones | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-4bit | 20.000 millones (MoE, base gpt-oss-20b) | 32K | MLX safetensors, 4 bits, 11,468 GB | KL WikiText-2 0,090175; top-1 78,58 %; answer check 7/7 | Apache 2.0 |
| Xylolabs/gpt-oss-20b-MLX-6bit | 20.000 millones (MoE) | 32K | MLX safetensors, 6 bits, 11,772 GB | KL WikiText-2 0,063642; top-1 83,55 %; answer check 7/7 | Apache 2.0 |
| Xylolabs/gpt-oss-20b-MLX-8bit | 20.000 millones (MoE) | 32K | MLX safetensors, 8 bits, 12,076 GB | KL WikiText-2 0,050752; top-1 86,03 %; answer check 7/7 | Apache 2.0 |
| Xylolabs/gpt-oss-20b-MLX-3bit | 20.000 millones (MoE) | 32K | MLX safetensors, 3 bits, 9,981 GB | KL WikiText-2 0,096789; top-1 77,58 %; answer check 7/7 | Apache 2.0 |

Las cuatro variantes comparten arquitectura, contexto y licencia; la eleccion depende de la memoria disponible y de la fidelidad deseada. La 4-bit ocupa 304 MB menos que la 6-bit y 608 MB menos que la 8-bit, con un empeoramiento de KL de 0,0368 frente a la 6-bit en WikiText-2. Los pesos originales (openai/gpt-oss-20b, expertos MXFP4 y resto en BF16) son la referencia de precision, pero no se indica su tamano en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision medible: la 4-bit casi duplica la KL de la 8-bit en WikiText-2 (0,090175 frente a 0,050752) y reduce el top-1 de 86,03 % a 78,58 %.
- El autor clasifica las variantes de 3 y 4 bits como inferiores a 4,5 bpw y destinadas a entornos con memoria limitada, lo que implica un compromiso de calidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; aplican las caveats del modelo base gpt-oss-20b, que no se reproducen aqui.
- Idiomas soportados: no disponibles en esta model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye ficheros USAGE_POLICY y NOTICE que deben revisarse antes de desplegar en produccion.
- Despliegue: solo se documenta MLX y Apple silicon; no se dan garantias de funcionamiento en GPU NVIDIA ni AMD ni en otros runtimes.
- Los pesos de 4 bits fueron reemplazados el 2 de diciembre de 2026; las evaluaciones publicadas corresponden a esa revision.
- Los recuentos de descargas y likes (963 y 0) no implican validacion de la calidad de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guia Model Zoo del autor: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
