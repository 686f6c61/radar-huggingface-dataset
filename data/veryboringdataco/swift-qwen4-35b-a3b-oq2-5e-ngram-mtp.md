# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo mediante el cuantizador de precision mixta oQ de oMLX (v0.8.6rc2) en el nivel oQ2.5e, la variante "enhanced" que emplea una matriz de importancia para asignar bits por tensor. Conserva la cabeza de prediccion multi-token (MTP) y la tabla de busqueda n-gram sin cuantizar.

El checkpoint ocupa 56,0 GB en disco y esta pensado exclusivamente para Apple silicon a traves del runtime oMLX. La arquitectura base es de tipo Qwen4 MoE con vision (pipeline image-text-to-text), y la cuantizacion solo modifica los pesos: no hay fine-tuning adicional respecto al modelo base. La tabla n-gram, que ronda los 26 GB de cada build, se puede mapear desde disco en lugar de mantenerla en memoria.

Su relevancia radica en que ofrece un nivel intermedio (2,5 bits efectivos) entre las variantes oQ2e (55,5 GB) y oQ4e (63,4 GB) del mismo modelo base, con la misma semilla de calibracion y ajustes identicos, lo que permite comparar niveles de cuantizacion de forma controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), con torre de vision y cabeza MTP; transformer con mezcla de expertos |
| Parametros totales | no disponible (el ID indica 35B-A3B; el recuento no esta verificado) |
| Parametros activos | no disponible (el ID indica A3B, no verificado) |
| Longitud de contexto | no disponible en la informacion proporcionada; el benchmark y las pruebas de velocidad usan prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ2.5e (oQ nivel 2.5, modo enhanced con matriz de importancia; group size 64; 2 bits por tag) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato `mlx`, para Apple silicon) |

## Arquitectura y entrenamiento

El modelo base ukisai/Swift-Qwen4-35B-A3B es un fine-tune de Qwen/Qwen4-35B-A3B, con arquitectura MoE de tipo Qwen4 y torre de vision integrada (pipeline image-text-to-text). Esta variante concreta es una cuantizacion de solo pesos: no se ha realizado fine-tuning ni modificacion adicional respecto al repositorio base en la revision `1b5a2e9eaf9d`.

La cuantizacion se ha generado con oMLX v0.8.6rc2 en nivel oQ2.5e, que decide la precision por tensor mediante una matriz de importancia. La calibracion usa el conjunto `oqe_code_multilingual` de oMLX con muestras de 512 tokens (128 solicitadas, ampliadas en pasos de 128 hasta 1.024 hasta cubrir todos los expertos) y semilla 4002 compartida por todos los niveles. La asignacion de bits por tensor queda registrada en `config.json`. Se preserva la cabeza MTP y la tabla n-gram se escribe sin cuantizar en el dtype del checkpoint (unos 26 GB por build), con posibilidad de mapearla desde disco.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado en las evaluaciones publicadas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision incluida en el checkpoint.
- Prediccion multi-token (cabeza MTP preservada), que habilita decodificacion especulativa.
- Tabla n-gram preservada a precision original, aprovechable como mecanismo de aceleracion por busqueda n-gram.
- Generacion de codigo: la evaluacion local sobre LiveCodeBench v6 obtiene 57,1%.
- Razonamiento cientifico: GPQA Diamond con 84,3% en la evaluacion local del nivel oQ4e (no de este nivel).
- Conocimiento factual: SimpleQA con 9,0% en la evaluacion local del nivel oQ4e, sin herramientas ni busqueda.
- Capacidades multilingues: no disponibles; el conjunto de calibracion se denomina `oqe_code_multilingual`, pero no se detallan los idiomas soportados.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple silicon: el checkpoint esta construido y probado con oMLX en Mac, por lo que encaja en flujos de trabajo que requieren ejecutar un modelo grande sin GPU dedicada, siempre que se disponga de un Mac con memoria unificada suficiente (las mediciones usan un M5 Ultra de 256 GB).
- Procesamiento de imagenes con descripcion o extraccion de texto: como el pipeline es image-text-to-text y la torre de vision esta incluida, permite tareas de vision-lenguaje en local.
- Razonamiento cientifico de alta dificultad: con el nivel oQ4e del mismo modelo se midio 84,3% en GPQA Diamond con thinking activado; este nivel 2.5e no esta evaluado, pero comparte base y calibracion.
- Generacion de codigo asistida en local: la evaluacion del nivel oQ4e sobre LiveCodeBench v6 da 57,1%, lo que sitúa al modelo como candidato para autocompletado y generacion de codigo en entornos sin conectividad.
- Evaluacion comparativa de tecnicas de cuantizacion: dispone de niveles oQ2e, oQ2.5e y oQ4e con mismos ajustes y semilla, lo que permite estudiar la relacion entre bits y rendimiento de forma reproducible.
- Decodificacion acelerada con MTP y n-gram: la cabeza multi-token y la tabla n-gram permiten experimentar con decodificacion especulativa y offload de la tabla a disco para reducir memoria residente.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al nivel oQ4e-ngram-mtp, con arnes independiente y no oficial. Otros niveles, incluido este oQ2.5e, no han sido evaluados.

| Benchmark | Score | Corte por limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (300 preguntas) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Ajustes: thinking activado, temperatura 0, maximo 250.000 tokens de salida, 4 peticiones en paralelo, servido por oMLX con la tabla n-gram mapeada desde disco; una sola pasada. SimpleQA sin herramientas ni busqueda, evaluado por Claude Sonnet 5.5 con el prompt estandar.

Velocidad y memoria medidos en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2 y tabla n-gram mapeada desde disco (prompt indicado, 1.024 tokens generados):

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.132 | 193 | 5,3 s | 19,1 GB |
| 8K | 4 | 7.706 | 321 | 12,8 s | 21,1 GB |
| 16K | 1 | 9.533 | 186 | 5,5 s | 20,4 GB |
| 32K | 1 | 9.470 | 135 | 7,6 s | 21,5 GB |
| 64K | 1 | 9.664 | 90 | 11,3 s | 23,3 GB |
| 64K | 8 | 7.555 | 98 | 83,3 s | 41,8 GB |

## Requisitos de hardware

- Peso en disco: 56,0 GB (repositorio de safetensors MLX); la tabla n-gram suma unos 26 GB de ese total y puede mapearse desde disco.
- Memoria pico observada en inferencia con tabla n-gram mapeada: 19,1 GB (8K, 1 peticion) hasta 41,8 GB (64K, 8 peticiones).
- En los benchmarks con thinking activado y 4 peticiones en paralelo la memoria pico fue de 77,5 a 81,7 GB.
- GPU recomendadas: no se listan GPU CUDA; el checkpoint esta construido para Apple silicon y el runtime probado es oMLX v0.8.6rc2.
- Mac equivalente observado en las pruebas: Mac Studio con M5 Ultra y 256 GB de memoria unificada. No se publican minimos oficiales.
- Opciones de despliegue: oMLX (unico runtime probado; requiere `trust_remote_code` activado y, opcionalmente, offload de la tabla n-gram a SSD). Otros runtimes MLX no estan probados con este checkpoint.
- Throughput de prefill: 7.214 a 9.664 tok/s segun longitud de prompt y paralelismo. Throughput de salida: 90 a 354 tok/s (incluye procesamiento del prompt en el calculo).

## Comparativa con modelos similares

| Modelo | Relacion | Tamano en disco | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| oQ2e-ngram-mtp (VeryBoringDataCo) | Mismo base | 55,5 GB | oQ2e | no disponible | Apache 2.0 | Mismos ajustes y semilla |
| oQ2.5e-ngram-mtp (este) | Mismo base | 56,0 GB | oQ2.5e | no disponible | Apache 2.0 | Mismos ajustes y semilla |
| oQ4e-ngram-mtp (VeryBoringDataCo) | Mismo base | 63,4 GB | oQ4e | no disponible | Apache 2.0 | Unico nivel evaluado (GPQA 84,3%, LCB 57,1%) |
| ukisai/Swift-Qwen4-35B-A3B | Base de la cuantizacion | no disponible | Sin cuantizar | no disponible | Apache 2.0 | Fine-tune de Qwen/Qwen4-35B-A3B |

No se dispone de datos de comparativa frente a modelos de otras familias.

## Limitaciones y advertencias

- Nivel no evaluado: los benchmarks publicados son del nivel oQ4e; el rendimiento real de oQ2.5e no se conoce.
- Pensado para Apple silicon: solo oMLX v0.8.6rc2 esta probado; otros runtimes MLX no, y el formato no es compatible con llama.cpp, vLLM o TGI.
- Requiere `trust_remote_code` activado por incluir codigo personalizado de tokenizer y processor del repositorio base.
- La tabla n-gram ocupa unos 26 GB; sin el offload a SSD se carga en memoria, elevando el consumo.
- La evaluación con thinking activo alcanzo 77,5 a 81,7 GB de memoria pico, incompatible con equipos de memoria unificada reducida en esos ajustes.
- Riesgo de alucinacion factual alto: SimpleQA del nivel oQ4e es 9,0%.
- Corte por limite de tokens cuenta como fallo (8 de 198 en GPQA, 24 de 175 en LiveCodeBench, 15 de 300 en SimpleQA).
- Pasadas repetidas de builds comparables difirieron en varios puntos, segun el autor.
- Sesgos, idiomas soportados y restricciones de uso comercial no se documentan mas alla de la licencia Apache 2.0.
- Descargas y likes a 0 en el momento de la consulta; no hay validacion comunitaria del checkpoint.
- Capacidades de tool calling y comportamiento en agentes no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
- Otro nivel oQ2e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Otro nivel oQ4e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
