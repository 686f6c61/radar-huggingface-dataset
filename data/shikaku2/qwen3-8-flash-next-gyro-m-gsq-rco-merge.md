# shikaku2/Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge

## Resumen

Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge es una cuantizacion GGUF publicada por el usuario shikaku2 que fusiona, tensor a tensor, dos cuantizaciones ya existentes del modelo base Qwen/Qwen3.8-Flash-Next: la rama Gyro de agentionai y la rama GSQ-RCO IQ3_XXS de ISTA-DASLab. No es una recuantizacion: los bytes de cada tensor se copian tal cual del fichero de origen que resulte mas pequeno, de modo que cada tensor conserva su dtype y su base (los tensores Gyro siguen en base rotada por Hadamard y los IQ3 en base plana). El resultado son 1224 tensores, de los cuales 806 provienen de Gyro-M y 418 de ISTA IQ3_XXS.

El modelo base es un MoE de Qwen con 125.743.653.760 parametros segun los metadatos del Hub, y el fichero combinado ocupa 64,26 GB, frente a los 91,97 GB de Gyro-M y los 76,4 GB de IQ3_XXS. La mayor parte del ahorro procede de la tabla PLE de n-gramas (per_layer_token_embd.weight), que pasa de 50,66 GiB a 26,82 GiB al adoptar la cuantizacion IQ4_NL de ISTA.

Su relevancia es practica y acotada: es una pieza de ingenieria de cuantizacion para entornos con VRAM limitada, no un modelo nuevo. Requiere el motor Strata, porque mezcla el tipo de cuantizacion propietario TQ2_T (id 144 de ggml) con i-quants de llama.cpp en la misma tabla de tensores, y llama.cpp mainline rechaza el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-Flash-Next); mezcla de tipos de cuantizacion por tensor |
| Parametros totales | 125.743.653.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: TQ2_T (id 144, base rotada por Hadamard) de Gyro-M e IQ3_XXS de ISTA; tabla PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (combinado y variante noPLE + PLE separada) |
| Tamano del repo | 128,5 GB |
| Tamano del fichero combinado | 64,26 GB (64.256.835.424 B) |
| Payload empaquetado | 59,83 GiB |
| Pesos residentes (payload menos tabla PLE) | 33,01 GiB |
| Motor compatible | Strata (llama.cpp mainline no soporta TQ2_T) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia Qwen3.8-Flash-Next, con 125.743.653.760 parametros totales y una tabla de embeddings de n-gramas por capa (PLE, per_layer_token_embd.weight) de 28,8 GB en el fichero combinado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta publicacion es el metodo de fusion: se comparan los tensores de dos cuantizaciones del mismo modelo base por nombre y se conserva el de menor tamano en bytes, sin deconstruir ni recuantizar. El reparto resultante es de 806 tensores de Gyro-M y 418 de ISTA IQ3_XXS. Los 18 tensores fusionados de gate/up de expertos apenas aportan ahorro (2,06 frente a 2,125 bpw, unos 0,12 GiB en total); el ahorro principal viene de la tabla PLE y de los tensores de atencion y FFN denso. Los metadatos son identicos byte a byte a los del fichero base Gyro salvo las tres claves general.architecture.split.*, y general.name y general.file_type siguen describiendo el modelo base de forma deliberada.

La fusion se construyo con la herramienta gguf-writer del repositorio Llamp-Skill de shikaku2 (subcomandos extract y merge), cuyo selftest hace round-trip a traves de gguf-py como lector independiente. El autor documenta que la descomposicion en noPLE + PLE es exacta byte a byte respecto al fichero combinado (1223/1223 tensores en noPLE y 1/1 en PLE, cero bytes distintos), aunque la ruta de servicio con ficheros separados no se ejecuto por separado en esa medicion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y conocimiento general, medido en el autor con las tareas ARC-Easy, ARC-Challenge, HellaSwag, WinoGrande y PIQA.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica explicitamente que no se midieron benchmarks de agentes ni de razonamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Carga con cache de expertos configurable: el motor Strata dimensiona automaticamente la cache (6905 slots, 8,36 GiB de VRAM en la maquina de prueba, frente a 5733 slots del Gyro-M original con la misma regla de guarda).
- Lectura directa de la tabla PLE: 37.446 filas/s en la RX 9060 XT del autor, frente a 6.609 filas/s del fichero Gyro original en la misma tarjeta.

## Casos de uso

- Despliegue en GPU de consumo con VRAM ajustada: con 33,01 GiB de pesos residentes y una cache de expertos de 8,36 GiB, el modelo cabe en configuraciones de 48 GB o en una GPU de 16 GB con offload parcial de expertos, como demuestra la prueba del autor en una RX 9060 XT de 15,9 GiB.
- Servicio de chat multi-turno en local: el fichero es compatible con endpoints y la etiqueta conversational, y el autor reporta 48,0 t/s de decodificacion en prompt corto y 42,7 t/s con prompt de 4k, suficiente para interaccion en tiempo real con un unico usuario.
- Procesado de prompts largos (hasta 16k tokens en las pruebas): 989 t/s de prefill y 16,6 s de TTFT en la configuracion medida, util para resumen de documentos o analisis de contexto extenso en entornos sin GPU de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye merge_report.csv con la procedencia por tensor (columna 7 = fichero de origen), lo que permite reproducir y auditar que tensor vino de cada rama.
- Investigacion en motores de inferencia alternativos: sirve como caso de prueba para validar soporte de listas de rotacion por tensor (el loader aplico la especificacion Hadamard por capa "0 0 1" exactamente en las 9 capas cuyos expertos vienen del lado IQ3 sin rotar).
- Integracion en pipelines de generacion de codigo o analisis de datos: no hay datos especificos de rendimiento en codigo o matematicas para este fichero, por lo que el uso en produccion exigiria validacion propia previa.
- Banco de pruebas de cuantizacion mixta en entornos academicos: la combinacion de TQ2_T e i-quants en una misma tabla de tensores permite estudiar el impacto de mezclar bases rotadas y planas en calidad y velocidad.

## Benchmarks y rendimiento

El autor reporta mediciones locales en Strata 0.1.81-hip sobre AMD RX 9060 XT (gfx1200), 15,9 GiB de VRAM, motores frescos y un modelo a la vez. No se publican KLD, perplejidad ni benchmarks de agentes o razonamiento: el autor indica que KLD requiere logits de referencia en BF16 (354 GB), que Strata no expone logprobs y que su maquina no puede ejecutar esas suites.

Benchmark estandar Strata v1 (protocolo congelado de 22 peticiones, sanity 12/12 en ambas ejecuciones):

| Metrica (mediana) | Gyro-M | Este merge |
|---|---:|---:|
| Decodificacion, prompt corto | 46,4 t/s | 48,0 t/s |
| Decodificacion, prompt 4k | 37,9 t/s | 42,7 t/s |
| Decodificacion, prompt 16k | 42,6 t/s | 43,0 t/s |
| Velocidad de prefill, prompt 16k | 1119 t/s | 989 t/s |
| TTFT, prompt 16k | 14,7 s | 16,6 s |

Precisión en suite de opcion multiple con puntuacion por generacion (100 muestras por tarea de ARC-Easy, ARC-Challenge, HellaSwag, WinoGrande y PIQA; decodificacion greedy con formato ANSWER: <letra>):

| Tarea | Gyro-M | Este merge |
|---|---:|---:|
| arc_easy | 0,990 | 0,990 |
| arc_challenge | 0,960 | 0,960 |
| hellaswag | 0,840 | 0,790 |
| winogrande | 0,910 | 0,920 |
| piqa | 0,990 | 0,990 |
| Media | 0,9380 | 0,9300 |

Con n=100 por tarea, 1 sigma es aproximadamente 0,037, por lo que la diferencia de -0,008 en la media queda dentro del ruido; el autor la califica de paridad, con una posible ligera perdida en HellaSwag.

Carga medida (log del motor, literal): "loaded 29.77 GiB at 1.82 GiB/s"; cache de expertos autodimensionada a 6905 slots / 8,36 GiB de VRAM.

## Requisitos de hardware

- VRAM estimada: 33,01 GiB de pesos residentes (payload menos tabla PLE) mas cache de expertos; en la prueba del autor, 29,77 GiB cargados y 8,36 GiB de cache de expertos sobre una GPU de 15,9 GiB con gestion de memoria del motor.
- GPU recomendadas: el autor solo documento AMD RX 9060 XT (gfx1200, 15,9 GiB). Para el fichero completo sin offload se necesita una GPU con al menos 48-64 GB de VRAM (A6000, L40S, A100 80 GB, H100); no hay datos publicados de rendimiento en esas tarjetas.
- GPU de consumo: cabe en tarjetas de 16 GB solo con el esquema de cache de expertos y offload del motor Strata; no hay datos para tarjetas de 24 GB.
- Opciones de despliegue: unicamente Strata (motor usado en todas las mediciones). llama.cpp mainline no soporta el tipo TQ2_T y rechaza el fichero. No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp.
- Ficheros: el combinado (64,26 GB) es el que se sirvio y midio; la pareja noPLE (35,46 GB) + PLE (28,81 GB) se pasa con los flags documentados --native y --ple-gguf, pero esa ruta no se ejecuto por separado en este build.
- Latencia y throughput: 48,0 t/s de decodificacion con prompt corto, 42,7 t/s con 4k, 43,0 t/s con 16k, TTFT de 16,6 s con 16k y prefill de 989 t/s con 16k, todo en RX 9060 XT.
- Carga del modelo: 1,82 GiB/s segun el log del motor.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Cuantizacion | Motor | Licencia | Notas |
|---|---|---|---|---|---|
| Este merge (Gyro-M x GSQ-RCO IQ3_XXS) | GGUF, 64,26 GB | Mezcla TQ2_T + IQ3_XXS + PLE IQ4_NL | Strata | qwen-community-license | 33,01 GiB residentes; media MC 0,9300 |
| Agention Gyro-M (fuente A) | GGUF, 91,97 GB | TQ2_T en base Hadamard | Strata | qwen-community-license (heredada) | 34,98 GiB residentes; media MC 0,9380; 46,4 t/s en prompt corto |
| ISTA-DASLab GSQ-RCO IQ3_XXS (fuente B) | GGUF, 76,4 GB | IQ3_XXS | llama.cpp / Strata | qwen-community-license (heredada) | 43,80 GiB residentes; sin datos de benchmark en la informacion disponible |
| Qwen3.8-Flash-Next (base) | Pesos originales | BF16 (referencia) | Diversos | qwen-community-license | 125.743.653.760 parametros; sin datos de benchmark en la informacion disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero mezcla el tipo TQ2_T (id 144 de ggml) con i-quants de llama.cpp y llama.cpp mainline lo rechaza. Solo Strata lo carga tal cual; el autor pide explicitamente no abrir bugs en llama.cpp.
- Caveat de la tabla PLE: el tensor PLE coincide byte a byte con el publicado por ISTA-DASLab, pero no con Qwen3.8-Flash-Next-PLE-IQ4_NL-GyroS.gguf del repositorio Gyro de Agention. Con este merge hay que usar el PLE de este repositorio (o el shard 2 de ISTA), no el del repositorio Gyro; no son intercambiables.
- Metadatos enganosos: general.name y general.file_type siguen describiendo el modelo base Gyro, no la fusion; las unicas claves modificadas son las tres general.architecture.split.*.
- Sin metricas de calidad estandar: no hay KLD ni perplejidad, y la evaluacion de precision usa puntuacion por generacion (100 muestras por tarea, 1 sigma aproximada de 0,037) en lugar del scoring por loglikelihood de lm-eval. No se midieron benchmarks de agentes ni de razonamiento.
- Regresion de prefill: el prefill con prompt de 16k es un 11 % mas lento que en Gyro-M (989 frente a 1119 t/s) y el TTFT sube de 14,7 s a 16,6 s, probablemente porque la mezcla de layouts de expertos pierde la ruta rapida de kernel de cuantizacion unica.
- Ligera perdida en HellaSwag (0,790 frente a 0,840), dentro del ruido estadistico pero a vigilar en tareas de sentido comun.
- Licencia: qwen-community-license, etiquetada como "other" en el Hub; hay que revisar sus terminos antes de cualquier uso comercial.
- Idiomas soportados no documentados en esta ficha; el modelo base es de la familia Qwen, pero no hay confirmacion en la informacion disponible.
- Sin datos de sesgos, alucinacion ni comportamiento en produccion mas alla de las pruebas del autor en una unica GPU.
- La ruta de servicio con ficheros separados (noPLE + PLE) esta documentada pero no se ejecuto por separado en este build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shikaku2/Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fuente A (Gyro GGUF): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Fuente B (GSQ-RCO GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Strata: https://github.com/eddoursul/Strata
- Herramienta gguf-writer (Llamp-Skill): https://github.com/shikaku2/Llamp-Skill
- Informe de fusion por tensor: https://huggingface.co/shikaku2/Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge/blob/main/merge_report.csv
