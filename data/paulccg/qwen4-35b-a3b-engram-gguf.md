# paulccg/Qwen4-35B-A3B-Engram-GGUF

## Resumen

Qwen4-35B-A3B-Engram-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B publicada por el usuario paulccg, centrada en reducir el tamano de la tabla de n-gramas (engram) que acompana a los pesos del transformer. El modelo base, Qwen4-35B-A3B, es un modelo MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, y este repositorio ofrece dos alternativas de tabla compacta (Q2_0 y PTQ1_0) frente a la tabla original de Unsloth (IQ4_NL), manteniendo identico el primer fichero de pesos.

La aportacion principal no es un nuevo modelo sino una optimizacion de almacenamiento e inferencia en CPU: el primer shard UD-Q3_K_XL se mantiene sin cambios y la segunda parte (la tabla de lookup del mecanismo engram) pasa de 10,73 GiB a 5,36 GiB (Q2_0) o 4,17 GiB (PTQ1_0), reduciendo la descarga total de 28,76 GiB a 23,40 GiB o 22,20 GiB respectivamente. El coste medido es un aumento moderado de perplejidad (de 7,268 a 7,402 y 7,426) sobre una muestra de 16 pasajes de WikiText-2.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B en CPU con llama.cpp y memoria limitada, ya que documenta de forma reproducible el protocolo de conversion, la verificacion de decodificacion y las estimaciones de memoria para contextos de 2K a 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo engram (tabla de n-gramas) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun el nombre del modelo base |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 256K estimado en planes de asignacion; probado en chat con 2K |
| Tipos de cuantizacion | UD-Q3_K_XL (primer fichero), tablas Q2_0 y PTQ1_0; referencia IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos. Este repositorio anade un mecanismo engram: una tabla de lookup de n-gramas con 160.003.584 filas de 128 valores cada una, que se almacena separada de los pesos del transformer. Unsloth separo esa tabla del resto de pesos en su conversion GGUF original; paulccg parte de la tabla en BF16 de Unsloth y la recodifica en dos formatos mas compactos (Q2_0 y PTQ1_0) ajustando escalas para minimizar el error cuadratico de reconstruccion antes de redondear a FP16, usando los formatos estandar de llama.cpp.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que la model card solo documenta el proceso de conversion y cuantizacion. Cada bloque fue decodificado durante la conversion y un decodificador independiente verifico 39.064 filas muestreadas. El primer fichero de pesos (UD-Q3_K_XL) es identico en las tres variantes; solo cambia la tabla engram.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y aritmetica basica: en la prueba de chat de 2K de contexto, ambas variantes respondieron correctamente una comprobacion aritmetica.
- Ejecucion en CPU con llama.cpp (probado en Linux x86-64, llama.cpp b13638, cuatro hilos, cache F16).
- Carga perezosa de filas de la tabla engram mediante `--lazy-mode auto` y `--ple` para PTQ1_0.
- Soporte de contextos largos estimado hasta 256K (planes de asignacion para caches F16, Q8_0 y Q4_0), aunque no verificado en calidad.
- Capacidades de vision no verificadas con estos ficheros; existe un proyector de vision separado (Qwen4-35B-A3B-mmproj-GGUF, 469 MiB).
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en CPU de un MoE de 35B: el modelo permite ejecutar Qwen4-35B-A3B en equipos sin GPU gracias a la cuantizacion UD-Q3_K_XL y a las tablas engram reducidas, con un pico de memoria de proceso de unos 18,4 GiB en contexto de 2K.
- Despliegue con presupuesto de disco ajustado: la variante PTQ1_0 reduce la descarga a 22,20 GiB frente a 28,76 GiB de la tabla original, util en entornos con almacenamiento limitado o descargas lentas.
- Reutilizacion de descargas existentes: si ya se dispone del primer shard UD-Q3_K_XL de Unsloth, solo hay que descargar la tabla de 4,17 GiB (PTQ1_0) y cargarla con `--ple`, evitando repetir la descarga completa.
- Experimentacion con mecanismos engram: el repositorio documenta el protocolo de conversion, el codigo de reconstruccion y la verificacion, lo que sirve como base reproducible para investigar tablas de n-gramas en modelos MoE.
- Evaluacion de compromiso calidad-tamano: los datos de perplejidad (7,268 frente a 7,402 y 7,426) permiten decidir entre la tabla original y las compactas segun la tolerancia a perdida de calidad.
- Chat conversacional de contexto corto en entornos de desarrollo: las pruebas de chat con 2K de contexto y la configuracion de llama-cli documentada facilitan la integracion en prototipos locales.
- Planificacion de memoria para contextos largos: los 36 planes de asignacion para 2K-256K con caches F16, Q8_0 y Q4_0 permiten dimensionar RAM antes de desplegar.

## Benchmarks y rendimiento

Evaluacion sobre 16 pasajes del split de test raw de WikiText-2, 512 tokens por pasaje, puntuando los ultimos 256 tokens:

| Tabla | Perplejidad (menor es mejor) | Primeras opciones correctas | Cambios vs original | KL media en nats (menor es mejor) |
|---|---:|---:|---:|---:|
| IQ4_NL (original) | 7,268 | 2.303 / 4.096 | 0 | 0 |
| Q2_0 | 7,402 | 2.314 / 4.096 | 398 | 0,0677 |
| PTQ1_0 | 7,426 | 2.293 / 4.096 | 445 | 0,0799 |

Q2_0 acerto 11 primeras opciones mas que la original pero asigno menos probabilidad global a los tokens verdaderos; ambas tablas reducidas empeoraron la perdida de prediccion en 12 de 16 pasajes. El autor advierte que estas muestras cortas en ingles dicen poco sobre codigo, chat, razonamiento o prompts largos. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no verificada en GPU; el autor indica explicitamente que no ha probado uso en GPU con estos ficheros.
- Memoria de proceso en CPU: pico de 18,42 GiB con Q2_0 y 18,45 GiB con PTQ1_0 en una prueba de chat de 2K de contexto con carga perezosa automatica.
- Almacenamiento: 23,40 GiB en disco con Q2_0 y 22,20 GiB con PTQ1_0 (frente a 28,76 GiB con la tabla original IQ4_NL).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no verificado.
- Opciones de despliegue: llama.cpp b13638 (probado); otros motores de inferencia no verificados. Comandos documentados con `--lazy-mode auto --no-repack --fit off -ngl 0 -fa on -c 2048 -t 4 -tb 4 -b 512 -ub 128` y `--ple` para PTQ1_0.
- Latencia y throughput: no disponibles.
- Planes de asignacion de memoria: 36 estimaciones para contextos de 2K a 256K con caches F16, Q8_0 y Q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (WikiText-2, misma prueba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paulccg/Qwen4-35B-A3B-Engram-GGUF (Q2_0) | 35B totales / 3B activos | hasta 256K estimado | 7,402 | Apache 2.0 | GGUF en Hugging Face |
| paulccg/Qwen4-35B-A3B-Engram-GGUF (PTQ1_0) | 35B totales / 3B activos | hasta 256K estimado | 7,426 | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q3_K_XL, IQ4_NL) | 35B totales / 3B activos | no disponible | 7,268 | Apache 2.0 | GGUF en Hugging Face |

Las tres variantes comparten el mismo primer fichero de pesos y solo difieren en la tabla engram; la comparativa con otros modelos de la misma categoria (MoE de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de calidad se limita a 16 pasajes cortos en ingles de WikiText-2; no hay datos sobre codigo, chat, razonamiento ni prompts largos.
- Ambas tablas reducidas empeoran la perplejidad respecto a la original (7,402 y 7,426 frente a 7,268) y empeoran la perdida de prediccion en 12 de 16 pasajes.
- El ahorro en disco no se traduce directamente en ahorro de RAM: con carga perezosa, el pico de memoria fue practicamente identico (18,42 frente a 18,45 GiB).
- No se ha verificado el uso en GPU, otros motores de inferencia, vision ni calidad en contexto largo con estos ficheros.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; es una conversion independiente sin validacion de la comunidad.
- Los idiomas soportados no estan disponibles en los metadatos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE y las condiciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Qwen4-35B-A3B-Engram-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Selector de ficheros: https://paul-cch.github.io/which-gguf/qwen4-engram/
- Comparativa de ocho descargas de Qwen4: https://paul-cch.github.io/which-gguf/qwen4-gguf-sizes/
- Codigo de conversion y evaluacion: https://github.com/paul-cch/which-gguf/tree/main/tools/engram
- Space Which GGUF?: https://huggingface.co/spaces/paulccg/which-gguf
- Proyector de vision: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
