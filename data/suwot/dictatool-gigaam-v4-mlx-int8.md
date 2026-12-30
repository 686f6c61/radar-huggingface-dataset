# suwot/Dictatool-GigaAM-v4-MLX-INT8

## Resumen

Dictatool-GigaAM-v4-MLX-INT8 es una cuantizacion en INT8 de solo pesos (*weight-only*) del modelo de reconocimiento automatico del habla (ASR) GigaAM-v4, en su variante RNNT (*Recurrent Neural Network Transducer*) de extremo a extremo, adaptada a MLX para su ejecucion local en Apple Silicon. Lo distribuye el usuario suwot y deriva del modelo base `aystream/GigaAM-v4-e2e-rnnt-mlx`, a su vez conversion del original `ai-sage/GigaAM-v4` de Giga / Sber. No es un modelo entrenado de nuevo: es una distribucion derivada orientada a reducir la huella de memoria y mejorar la latencia en Macs con chip de la serie M.

La cuantizacion aplica enteros de 8 bits con esquema afino de MLX (grupo 64) sobre 128 modulos `Linear` estandar del codificador; el resto de parametros conserva su precision original y el computo en tiempo de ejecucion es float32. Este proceso reduce el fichero de pesos de 476.350.579 bytes a 273.887.450 bytes (un 42,5 % menos) con una degradacion practicamente nula en la tasa de error de palabras (WER). El tokenizador (SentencePiece) se mantiene sin cambios.

Es relevante ahora porque permite desplegar un ASR de calidad sobre hardware de consumo de Apple sin conexion, con transcripcion en streaming a 320 ms y tambien en contexto completo, manteniendo el soporte de ruso e ingles. Su utilidad principal es la dictacion local y la integracion en aplicaciones nativas de macOS que requieran privacidad, cero dependencia de nube y bajo consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador RNNT (transducer end-to-end), libreria MLX |
| Parametros totales | No disponibles de forma explicita; el fichero de pesos INT8 ocupa 273.887.450 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; soporta modo contexto completo y streaming nativo a 160/320/640 ms (probado a 320 ms) |
| Tipos de cuantizacion | INT8 weight-only, MLX affine, group_size 64 sobre 128 modulos Linear del codificador; computo runtime en float32 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.safetensors` (MLX) + `tokenizer.model` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura RNNT end-to-end de GigaAM-v4, es decir, un *transducer* compuesto por un codificador acustico, un predictor y una capa conjunta de fusion. La arquitectura subyacente no se ha modificado: solo se han cuantizado los pesos de determinados modulos `Linear` del codificador a enteros de 8 bits mediante cuantizacion afino de MLX con tamano de grupo 64. Durante la ejecucion, los parametros se convierten a float32 y el calculo se realiza en esa precision, lo que explica que el ahorro se concentre en almacenamiento y en picos del asignador MLX mas que en prevision numerica.

No se ha realizado ningun entrenamiento ni ajuste fino por parte del autor de esta distribucion; el detector de inicio y fin de habla, el tokenizador SentencePiece y la API de inferencia (contexto completo y streaming) son los del modelo base `aystream/GigaAM-v4-e2e-rnnt-mlx`. Los datos de entrenamiento originales de GigaAM-v4 (numero de tokens, composicion del corpus, uso de RLHF o DPO) no se detallan en la informacion proporcionada; el README unicamente indica el origen (Giga / Sber) y la revision RNNT de origen (`9fe3ebf50c9e0cce5eed60d546938632238b6a96`). La innovacion tecnica destacable de esta ficha es precisamente la cuantizacion INT8 selectiva sobre 128 capas del codificador, que reduce el peso del artefacto un 42,5 % manteniendo el WER.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles, incluidas emisiones con mezcla de idiomas (marcas y terminos tecnicos en ingles dentro de frases en ruso).
- Transcribe habla espontanea y habla conversacional real, segun los datos de evaluacion proporcionados.
- Inferencia en modo contexto completo y en modo streaming nativo con ventanas de 160, 320 y 640 ms; el autor ha verificado el modo de 320 ms y el de contexto completo en un Apple M4 Pro.
- Procesamiento local sin conexion sobre Apple Silicon mediante MLX, sin necesidad de ejecutar codigo remoto Python desde el repositorio del modelo.
- Integracion programatica: se puede cargar de forma explicita con `gigaam-mlx` (verificado con `gigaam-mlx==0.4.1` y MLX 0.33.0) y ejecutarse en aplicaciones de dictado.
- No se indica soporte de tool calling, agentes, vision, audio de salida ni modo de razonamiento extendido; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado local en macOS: integrar el modelo en una aplicacion de escritorio que transcriba a tiempo real el habla del usuario. La cuantizacion INT8 reduce el pico del asignador MLX a 714 MiB en caliente y 269 MiB en carga en frio, lo que cabe en cualquier Mac Apple Silicon.
- Subtitulado y transcripcion de reuniones con mezcla de idiomas: para grabaciones donde se alternan frases en ruso y terminos en ingles (marcas, nombres tecnicos), el modelo base proporciona WER de entorno al 10 % en contexto completo (9,98 % en INT8 segun la evaluacion del autor).
- Asistentes de voz en tiempo real: el modo streaming a 320 ms permite emitir hipotesis mientras el usuario habla, con una latencia de computo mediana de 306 ms en M4 Pro en el modo streaming, segun los datos reportados.
- Aplicaciones de privacidad reforzada: procesos de transcripcion donde el audio no puede salir del dispositivo, por ejemplo notas medicas internas o entrevistas juridicas. Al no requerir red, la fuga de datos es minima.
- Pipelines de transcripcion masiva en portatiles: convertir ficheros de audio en lotes en un MacBook o Mac mini usando `gigaam-mlx` como libreria, aprovechando que el artefacto de pesos ocupa solo 273 MB.
- Prototipado y evaluacion de investigacion en ASR: usar la variante INT8 como referencia ligera en experimentos de reconocimiento del habla en ruso/ingles sobre Apple Silicon, con la API de streaming y contexto completo sin cambios respecto al modelo base.
- Herramientas para desarrolladores en entornos corporativos rusos o bilingues: transcripcion de hebras de audio tecnicas (tutoriales, reuniones de ingenieria) donde los terminos en ingles se mezclan habitualmente con el idioma principal.

## Benchmarks y rendimiento

Los unicos datos de rendimiento proporcionados provienen de la evaluacion comparativa del propio autor sobre 230 grabaciones (unos 62 minutos, 7.023 palabras de referencia), compuestas por habla espontanea rusa e inglesa, emisiones reales con alternancia de idioma y un pequeno cohorte sintetico de TI. Es una evaluacion de cuantizacion sobre una muestra fija, no un benchmark universal.

| Metrica | Original MLX | INT8 MLX |
|---|---:|---:|
| WER en streaming 320 ms | 11,82 % | 11,86 % |
| WER en contexto completo | 10,00 % | 9,98 % |
| Pico del asignador MLX en caliente | 1.421 MiB | 714 MiB |
| Latencia de computo en streaming (p50) | 498 ms | 306 ms |

El autor reporta ademas que la carga en frio en un proceso nuevo tarda 22 ms y alcanza un pico del asignador MLX de 269 MiB. Senalan expresamente que los tiempos dependen del dispositivo y del contexto y que la memoria del asignador MLX no equivale a la memoria total del proceso.

## Requisitos de hardware

- VRAM/unificada estimada: 714 MiB de pico del asignador MLX en caliente y 269 MiB en carga en frio, segun los datos del autor en Apple M4 Pro. La memoria total del proceso sera algo superior.
- Plataforma objetivo: exclusivamente Apple Silicon (chips de la serie M). El modelo no se distribuye en otros formatos (no hay GGUF ni versiones para CUDA), por lo que en GPUs NVIDIA o AMD no es ejecutable directamente con MLX.
- Cabe en hardware de consumo: si, en cualquier Mac Apple Silicon; no hay requisitos de GPU discreta.
- Proveedores de despliegue: la especificacion del autor menciona la libreria `gigaam-mlx` (ejecucion nativa con MLX). No se ofrece soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque el modelo no esta en formato GGUF ni como servicio estandar; habria que adaptar la carga mediante la API de MLX.
- Latencia y throughput: latencia p50 de computo 306 ms en streaming a 320 ms y 498 ms en el original; el autor no reporta throughput (xRT) agregado ni valores fuera del M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / modo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dictatool-GigaAM-v4-MLX-INT8 (este) | 273,9 MB (INT8, desde 476,4 MB) | Contexto completo y streaming 160/320/640 ms | ru, en | MIT | Hugging Face, libreria MLX |
| aystream/GigaAM-v4-e2e-rnnt-mlx | 476,4 MB | Contexto completo y streaming | ru, en | MIT | Hugging Face, libreria MLX |
| ai-sage/GigaAM-v4 (original) | No disponible en la informacion proporcionada | No disponible | ru, en | MIT | Hugging Face |
| Otras alternativas ASR abiertas (por ejemplo, Whisper) | No se dispone de datos comparables en la informacion proporcionada | No disponible | Multiples | No disponible | disponible |

La comparativa cuantitativa con modelos de ASR como Whisper o variantes de terceros no se puede completar con los datos proporcionados en esta busqueda; solo se dispone de la comparacion directa entre el original MLX, el base MLX y esta variante INT8.

## Limitaciones y advertencias

- Al ser una cuantizacion de solo pesos, no corrige ni mitiga los sesgos o limitaciones propias del modelo base GigaAM-v4, que no se documentan en la model card ofrecida.
- Riesgo de alucinacion y errores de transcripcion: el WER reportado del propio autor es del 10-12 % en las condiciones evaluadas; en audio fuera de dominio, ruido o acentos no cubiertos el error puede ser sensiblemente mayor.
- Cobertura de idiomas limitada a ruso e ingles; no hay soporte declarado para castellano ni otras lenguas, y la mezcla de idiomas solo se ha evaluado en el par ru/en.
- El repositorio no proporciona datos sobre sesgos sociodemograficos, longitud de contexto maxima acustica ni comportamiento con audio fuera de la duracion de streaming probada (solo 320 ms y contexto completo han sido verificados por el autor).
- La API de carga estandar `gigaam_mlx.load_model` no inicializa los modulos Linear cuantizados; es obligatorio usar el cargador explicito documentado en el README. De lo contrario, la ejecucion es incorrecta.
- La licencia MIT permite uso comercial y redistribucion, pero el autor deja claro que no existe afiliacion ni endoso por parte de Giga / Sber (propietarios del modelo original), por lo que conviene consultar las notas de atribucion antes de redistribuir en producto.
- Restriccion de plataforma: el artefacto es exclusivamente MLX para Apple Silicon; no es portable a servidores GPU sin conversion adicional, lo que limita su uso en infraestructura cloud de NVIDIA.
- No se ha publicado validacion externa ni terceros independientes han verificado los numeros de WER del autor; tomarlos como provisionales en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/suwot/Dictatool-GigaAM-v4-MLX-INT8
- Modelo base MLX: https://huggingface.co/aystream/GigaAM-v4-e2e-rnnt-mlx
- Modelo original GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de la libreria MLX: https://github.com/aystream/gigaam-mlx
