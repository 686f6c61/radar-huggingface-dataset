# OrtariaCore/Glimmer-3090-GGUF

## Resumen
Glimmer-3090-GGUF es un paquete de archivos GGUF publicados por OrtariaCore que reproduce una configuracion de inferencia optimizada para ejecutar el modelo Muse-Glimmer-1.5-30B de Meta en una unica GPU consumer RTX 3090. No es un modelo nuevo ni una cuantizacion propia: los pesos son copias sin modificar del GGUF de unsloth y del proyector de vision de Meta, redistribuidos para garantizar la disponibilidad de los archivos exactos empleados en las pruebas.

El paquete incluye tres ficheros: el modelo principal en cuantizacion UD-Q4_K_XL (15,69 GB), un drafter DFlash2 para decodificacion especulativa en Q4_K_M (1,88 GB) y un proyector de vision en INT4 (1,66 GB). El repositorio ocupa 19,2 GB y acumula 1.406 descargas desde su publicacion el 22 de diciembre de 2026.

Su relevancia es practica: demuestra que un modelo de aproximadamente 27,85 mil millones de parametros puede servirse con contexto de hasta 1M tokens en 24 GB de VRAM, con mejoras medidas de entre el 14 % y el 26 % en generacion y del 41 % al 69 % en prefill frente a una linea base de llama.cpp sobre el mismo hardware.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.000.000 de tokens segun la model card (probado hasta 128K y 1M con limitaciones documentadas) |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo principal), Q4_K_M (drafter DFlash2), INT4 (proyector de vision); KV cache Q4_1 en capas globales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | GGUF |

Ficheros incluidos en el repositorio:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf | 15.686.273.120 | 638bff03d01a73b9a6efb869f8044e629f42664e947d1fc41956cdc192d584fa |
| dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf (drafter DFlash2) | 1.883.987.232 | 06617fd223cfaaa9ced6eb06d926a63e28b91f3ddfe9601de39933203f0e4be9 |
| mmproj-Muse-Glimmer-1.5-30B-INT4.gguf (vision) | 1.664.293.760 | 7b7ccaf0d05732d42c6c41add16616086cffdf426c7c55b9460db82429da2827 |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el mecanismo de aceleracion en inferencia: decodificacion especulativa DFlash2 mediante un drafter dedicado de 1,88 GB cuantizado en Q4_K_M, combinado con un micro-batch ampliado (`-ub 2048` frente a `-ub 512` de la linea base) y una KV cache cuantizada en Q4_1 aplicada a las capas globales.

El autor advierte explicitamente que las dos configuraciones comparadas no usan los mismos ajustes, por lo que parte de la ganancia en prefill procede del micro-batch mayor. Ademas, el motor de inferencia es aproximado: la KV cache esta cuantizada y la atencion INT8 no es exacta. En un documento de 128K, la divergencia KL frente a atencion exacta paso de 0,0715 a 0,0553 con los kernels nuevos activados.

## Capacidades
- Generacion de texto conversacional y continuacion de contexto largo, con ventana de hasta 1M tokens.
- Entrada de imagen mediante el proyector de vision INT4 (tablas, graficos, logos y peticiones con dos imagenes simultaneas verificadas).
- Decodificacion especulativa con drafter DFlash2 integrada en el paquete.
- Generacion de codigo, prosa y JSON, con mejoras de velocidad variables segun el tipo de contenido.
- Razonamiento aritmetico y tareas de matematicas dentro del conjunto de pruebas usado por el autor.
- Recuperacion de informacion en contextos muy largos (14/16 codigos recuperados a 1M en una prueba, 15/16 con ajustes antiguos; 6/6 con `--spec-draft-n-max 15`).
- Compatible con endpoints (`endpoints_compatible`) y pipeline de text-generation.
- Entrada de video: no probada.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos en una sola pasada: con hasta 1M tokens de contexto y 112 tok/s de generacion a 32K, un usuario puede cargar contratos, expedientes o manuales completos y hacer preguntas sin trocear el texto.
- Extraccion y resumen de imagenes tecnicas: el proyector INT4 permite procesar capturas de tablas, graficos y diagramas y devolver los valores en texto, verificado con resultados correctos en cuatro peticiones cortas.
- Generacion de codigo asistida en local: el modelo produce codigo y JSON a velocidades superiores a la linea base (111,3 tok/s a 512 tokens de contexto), adecuado para entornos donde no se quiere salida a la nube.
- Despliegue en estacion de trabajo de un solo operador: con unos 22,3 GB de VRAM a 128K de contexto, es viable en una sola RTX 3090 para uso individual con privacidad de datos.
- Servicio de chat de contexto largo: la combinacion de KV cache cuantizada y decodificacion especulativa mantiene la generacion por encima de 107 tok/s hasta 8K, suficiente para asistencia conversacional interactiva.
- Procesamiento por lotes de documentos con prompts mixtos: el prefill de 2.321 tok/s a 32K reduce el tiempo de arranque en flujos de extraccion estructurada con muchos documentos.
- Prototipado de agentes con contexto acumulado: sesiones largas de multiples pasos caben en la ventana sin resumir el historial, aunque las peticiones en paralelo no estan probadas.

## Benchmarks y rendimiento

Generacion (tok/s) en una RTX 3090:

| Contexto | Linea base llama.cpp | Glimmer-3090 | Ganancia mediana por ejecucion |
|---|---:|---:|---:|
| 512 | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 muestreos) | 108,7 | 124,4 | +14 % |

Prefill (tok/s) en una RTX 3090:

| Contexto | Linea base llama.cpp | Glimmer-3090 | Ganancia |
|---|---:|---:|---:|
| 512 | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

Condiciones de la medicion: mismos ficheros GGUF y misma sesion en una RTX 3090, DFlash2 en ambos lados, muestreo recomendado por Meta (temperatura 1, top_p 0,95, top_k 64). Hasta 32K se usaron 12 textos (codigo, prosa, JSON, matematicas), 2 muestreos por texto, 384 tokens generados; Glimmer-3090 fue mas rapido en 68 de 72 ejecuciones. A 128K los valores son medias de 2 muestreos.

Tiempo de carga hasta servidor listo:

| Escenario | Memory-mapped | 4 hilos lectores |
|---|---:|---:|
| Fichero fuera de la cache de paginas de Linux (2 ejecuciones) | 25,4 s | 12,3 s |
| Fichero ya en cache de paginas (3 ejecuciones, mediana) | 4,6 s | 3,9 s |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: unos 22,3 GB con contexto de 128K segun la model card; el modelo principal ocupa 15,69 GB, el drafter 1,88 GB y el proyector de vision 1,66 GB.
- GPU recomendada: una RTX 3090 (24 GB), unico hardware validado por el autor.
- Cabe en GPU consumer de 24 GB; no hay datos sobre GPUs de 16 GB o menos ni sobre A100 o H100.
- Opciones de despliegue: motor OrtariaCore (actual), builds anteriores de llama.cpp con soporte de DFlash2 y variables de entorno como `LLAMA_LOAD_THREADS`, `GGML_CUDA_G256_MAX_KV` y `GGML_CUDA_FATTN_INT8_MAX_KV`. vLLM, TGI y Ollama no aparecen en la informacion proporcionada.
- Latencia y throughput: 111,3 tok/s de generacion y 1.988 tok/s de prefill a 512 tokens; 124,4 tok/s de generacion y 1.982 tok/s de prefill a 128K.
- Carga de modelo: el loader usa como maximo 4 hilos lectores y nunca mas de la mitad de los nucleos logicos.
- Sistema operativo: probado solo en Linux; Windows y otras GPUs no estan verificados.
- Peticiones en paralelo: no probadas.

## Comparativa con modelos similares
| Aspecto | Glimmer-3090 (Muse-Glimmer-1.5-30B) | Linea base llama.cpp sobre los mismos GGUF | unsloth/Muse-Glimmer-1.5-30B-GGUF | meta-models/Muse-Glimmer-1.5-30B-GGUF |
|---|---|---|---|---|
| Parametros | 27,85 mil millones | 27,85 mil millones | 27,85 mil millones | 27,85 mil millones |
| Contexto | hasta 1M | hasta 1M | no disponible | no disponible |
| Generacion (32K) | 112,4 tok/s | 79,5 tok/s | no disponible | no disponible |
| Prefill (32K) | 2.321 tok/s | 1.458 tok/s | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Repo con 1.406 descargas; pesos copiados sin modificar | Configuracion de referencia | Origen de los GGUF de modelo y drafter | Origen del proyector de vision |

Las alternativas comparadas son versiones del mismo modelo base; no se dispone de datos sobre modelos de otros desarrolladores de tamano o tarea equivalentes.

## Limitaciones y advertencias
- El autor indica explicitamente que el resultado no es sin perdidas: KV cache cuantizada y atencion INT8 aproximada.
- Contexto de 1M: recuperacion de 14/16 codigos frente a 15/16 con ajustes antiguos en una prueba; 5/6 con `--spec-draft-n-max 7` y 6/6 con 15. Por encima de 262.144 tokens con kernels antiguos hay que fijar `GGML_CUDA_G256_MAX_KV=262144` y `GGML_CUDA_FATTN_INT8_MAX_KV=262144`.
- Los JSON apenas se benefician: -1 % a 512, +8 % a 8K y +12 % a 32K.
- Las cifras comparan configuraciones distintas: la linea base usa KV cache F16 y `-ub 512`, Glimmer-3090 usa KV Q4_1 en capas globales y `-ub 2048`; parte de la ganancia de prefill es atribuible al micro-batch.
- Validado unicamente en una RTX 3090 bajo Linux; otras GPUs, Windows, entrada de video y peticiones en paralelo no estan probadas.
- Los resultados de paginas web son de una ejecucion por motor y muestra, por lo que no dicen nada sobre la calidad de la pagina generada.
- Sesgos conocidos: no disponible.
- Riesgo de alulcinacion: no disponible.
- Idiomas soportados: no disponibles; no hay validacion linguistica publicada.
- Licencia Apache 2.0, pero el modelo base declara ademas la politica de uso de Meta, que debe revisarse antes de un uso comercial.
- El codice de la linea base de llama.cpp usada en las mediciones ya no esta en linea; las instrucciones actuales remiten al motor OrtariaCore.

## Enlaces
- [OrtariaCore/Glimmer-3090-GGUF en Hugging Face](https://huggingface.co/OrtariaCore/Glimmer-3090-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Politica de uso de Meta](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md)
- [unsloth/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)
- [meta-models/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF)
- [Motor OrtariaCore](https://github.com/OrtariaCore/OrtariaCore)
- [Instrucciones y resultados de Glimmer](https://github.com/OrtariaCore/Glimmer)
- [Resultados de paginas web (pages.jsonl)](https://github.com/OrtariaCore/Glimmer/blob/main/glimmer/results/pages.jsonl)
- [Strata](https://github.com/Niko1221/Strata)
