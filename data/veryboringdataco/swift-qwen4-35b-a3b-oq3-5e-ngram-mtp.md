# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo mediante el cuantizador de precision mixta oQ de oMLX (nivel oQ3.5e, variante enhanced con matriz de importancia) y conserva tanto la cabeza de prediccion de multiples tokens (MTP) como la tabla de busqueda n-grama a precision de origen. Esta pensada para Apple silicon y para el runtime oMLX v0.8.6rc2.

Se trata de un modelo de arquitectura Qwen4 MoE con 35B parametros totales y 3B activos segun el identificador, aunque el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM. El checkpoint ocupa 60,0 GB en disco, de los cuales aproximadamente 26 GB corresponden a la tabla n-grama sin cuantizar, que puede mapearse desde disco en lugar de mantenerse en memoria. Incluye tower de vision y pipeline image-text-to-text.

Su relevancia practica es acotada: es una variante de cuantizacion concreta (3 bits con asignacion por tensor) para un modelo base no publicado fuera de este ecosistema, con datos de evaluacion y de rendimiento medidos en un Mac Studio M5 Ultra de 256 GB. Resulta util para quien necesite ejecutar el modelo base en hardware Apple con huella de memoria reducida manteniendo el MTP y la tabla n-grama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (segun tag `qwen4_moe`), con cabeza MTP y tabla n-grama; tower de vision incluido |
| Parametros totales | 35B segun el identificador; recuento sin verificar |
| Parametros activos | 3B segun el identificador; recuento sin verificar |
| Longitud de contexto | No disponible en la documentacion; hay mediciones con prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ3.5e (nivel oQ 3.5, variante enhanced con matriz de importancia), group size 64; tabla n-grama sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (solo Apple silicon) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con modulo de prediccion de multiples tokens (MTP) y una tabla de busqueda n-grama asociada. Sobre esa base, ukisai publica Swift-Qwen4-35B-A3B como fine-tune, y VeryBoringDataCo produce esta version cuantizada a partir de los ficheros de la revision `1b5a2e9eaf9d` del repositorio base sin modificaciones: la relacion con el modelo base es puramente de cuantizacion (solo pesos, sin reentrenamiento).

La cuantizacion se hizo con oMLX v0.8.6rc2 en modo enhanced (`oQ3.5e`), usando una matriz de importancia para asignar mas precision a determinados pesos. La calibracion emplea el conjunto `oqe_code_multilingual` de oMLX con muestras de 512 tokens: se solicitan 128 y se extienden en pasos de 128 (hasta 1024) hasta cubrir todos los expertos, con semilla 4002 para todos los niveles. El group size es 64 y la asignacion de bits por tensor queda registrada en `config.json`. La cabeza MTP se preserva y la tabla n-grama se guarda en la precision del checkpoint, sin cuantizar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento activado (thinking on en las evaluaciones publicadas; la model card menciona etiquetas think).
- Generacion y resolucion de codigo, con evaluacion en LiveCodeBench v6.
- Conocimiento factual y preguntas abiertas tipo SimpleQA.
- Entrada imagen-texto: pipeline `image-text-to-text` con tower de vision incluido.
- Prediccion de multiples tokens (MTP) conservada, util para decodificacion especulativa.
- Tabla n-grama conservada para acelerar la generacion.
- Soporte multilingue: el conjunto de calibracion es multilingue, pero no se declaran los idiomas soportados.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Apple silicon: el checkpoint esta en formato MLX y se carga con oMLX v0.8.6rc2; con la tabla n-grama mapeada desde disco el pico de memoria medido se situa entre 23,2 GB y 45,3 GB segun longitud de prompt y paralelismo.
- Servicio de chat y razonamiento con prompts largos: con prompts de 32K y 64K tokens el modelo mantiene entre 137 y 169 tok/s de salida con 1 a 8 peticiones en paralelo, adecuado para analisis de documentos extensos en local.
- Evaluacion de codigo asistido: LiveCodeBench v6 con un 57,1% en la variante oQ4e (no en esta oQ3.5e) indica capacidad para problemas de programacion competitiva; util como generador en pipelines internos de revision de codigo.
- Investigacion con modelos MoE cuantizados: permite comparar niveles de cuantizacion oQ2e a oQ8e con el mismo modelo base, mismas semillas y misma matriz de importancia, lo que facilita estudios de degradacion por cuantizacion.
- Procesamiento de imagenes combinado con texto: la pipeline `image-text-to-text` y el tower de vision permiten tareas de descripcion y pregunta-respuesta sobre imagenes, aunque no hay evaluaciones publicadas de vision.
- Prototipado de decodificacion especulativa: la cabeza MTP preservada permite experimentar con prediccion multi-token en oMLX sin partir de un modelo sin cuantizar.

## Benchmarks y rendimiento

Se publican resultados de una ejecucion local de la variante **oQ4e-ngram-mtp**, no de esta oQ3.5e, con harness independiente, thinking on, temperatura 0, maximo de 250.000 tokens de salida, 4 peticiones en paralelo y tabla n-grama mapeada desde disco. Las respuestas que alcanzan el limite de tokens antes de terminar cuentan como fallo. Una sola pasada; repeticiones de builds comparables difieren en varios puntos. SimpleQA se responde sin herramientas ni busqueda y lo puntua Claude Sonnet 5.5.

| Benchmark | Resultado | Cortes por limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

El nivel oQ3.5e de este repositorio no ha sido evaluado. No hay comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Solo Apple silicon: el checkpoint es MLX safetensors y no se ha probado con otros runtimes.
- Tamano en disco de 60,0 GB; unos 26 GB corresponden a la tabla n-grama. Con offload a SSD la memoria viva se reduce: pico entre 23,2 GB (8K, 1 peticion) y 45,3 GB (64K, 8 peticiones). Las evaluaciones con thinking on alcanzaron 77,5-81,7 GB.
- Mediciones en Mac Studio M5 Ultra con 256 GB de RAM y oMLX v0.8.6rc2, prompts con generacion de 1024 tokens (la velocidad de salida incluye el preprocesado del prompt).

| Prompt | Peticiones | Prefill tok/s | Salida tok/s | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 8.971 | 218 | 4,7 s | 23,2 GB |
| 8K | 8 | 7.176 | 368 | 22,3 s | 26,9 GB |
| 16K | 1 | 9.372 | 180 | 5,7 s | 24,2 GB |
| 16K | 8 | 7.438 | 268 | 30,6 s | 29,7 GB |
| 32K | 1 | 9.417 | 137 | 7,5 s | 25,3 GB |
| 32K | 8 | 7.466 | 169 | 48,4 s | 35,3 GB |
| 64K | 1 | 9.567 | 91 | 11,2 s | 27,4 GB |
| 64K | 8 | 7.444 | 97 | 84,8 s | 45,3 GB |

- Opciones de despliegue: oMLX v0.8.6rc2 (dashboard o API), con `trust_remote_code` activado por el codigo personalizado de tokenizer y processor. No probado con vLLM, llama.cpp, Ollama ni TGI; no hay version GGUF.
- No cabe en GPU de consumo convencionales (RTX 4090, A100 80 GB) por formato y tamano; la memoria pico de inferencia con thinking on supera 80 GB en las pruebas publicadas.

## Comparativa con modelos similares

| Modelo | Relacion | Tamano en disco | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp | Misma base, nivel oQ2 | 55,5 GB | MLX safetensors | Apache 2.0 | Misma calibracion y semilla |
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | Misma base, nivel oQ4 | 63,4 GB | MLX safetensors | Apache 2.0 | Unica variante evaluada |
| Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp | Misma base, nivel oQ8 | 80,0 GB | MLX safetensors | Apache 2.0 | Mayor precision |
| ukisai/Swift-Qwen4-35B-A3B | Base sin cuantizar | No disponible | No disponible | No disponible | Referencia del fine-tune |

No hay datos de benchmark para niveles distintos de oQ4e ni modelos comparables evaluados en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluaciones publicadas corresponden a oQ4e, no a este nivel oQ3.5e; el rendimiento de oQ3.5e es desconocido.
- Una sola pasada en las metricas; difieren varios puntos entre builds comparables. SimpleQA con 9,0% indica un conocimiento factual debil y riesgo alto de alucinacion en preguntas abiertas sin herramientas.
- El recuento de parametros (35B/3B) no esta verificado; no debe usarse para estimar VRAM ni tamano de pesos.
- Solo funciona en Apple silicon con runtime MLX; oMLX v0.8.6rc2 es el unico probado, y requiere `trust_remote_code`.
- La tabla n-grama ocupa unos 26 GB; sin offload a SSD la huella de memoria se dispara.
- Licencia Apache 2.0, heredada del base. Conviene revisar el LICENSE del repositorio base (no disponible en la informacion) para restricciones adicionales.
- Idiomas soportados y comportamiento multilingue no documentados; tampoco hay respuesta conocida sobre tool calling ni agentes.
- Riesgo de cortes por limite de tokens (en las pruebas, 8 de 198 en GPQA Diamond, 24 de 175 en LiveCodeBench v6) en regimen de razonamiento largo.
- Tower de vision incluido pero sin evaluacion alguna de tareas visuales.
- Sesgos conocidos: no disponibles.

## Enlaces

- https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp
- https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/jundot/omlx
- Variantes oQ: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp, `.../Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp`, `.../Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp`
