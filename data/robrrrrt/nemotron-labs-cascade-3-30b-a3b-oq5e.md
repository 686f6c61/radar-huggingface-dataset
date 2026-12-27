# robrrrrt/Nemotron-Labs-Cascade-3-30B-A3B-oQ5e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-oQ5e es una cuantizacion mixta de precision del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario robrrrrt en Hugging Face. El checkpoint original es un modelo de lenguaje de arquitectura Nemotron H (familia MoE hibrida de NVIDIA) con 31,578B parametros logicos totales y 3B parametros activos por token, lo que lo situa en la categoría de modelos MoE de gran tamano con coste de inferencia reducido.

Esta version concreta ha sido generada con oQ (oMLX v0.8.9), un cuantizador de precision mixta orientado a Apple Silicon que produce pesos en formato MLX safetensors compatibles con el runtime MLX 0.32.5. El checkpoint resultante ocupa 22,5 GB en disco y promedia 5,702 bits por peso, con la mayor parte de los tensores en 5 bits afines con grupo 64, lo que permite ejecutar un modelo de 30B en Macs de 48 GB o superiores manteniendo el contexto largo nativo (hasta 1024K tokens segun la model card del autor).

Su relevancia practica es doble: por un lado, ofrece una via para usar un modelo MoE de 30B en hardware de consumo Apple sin renunciar al contexto largo; por otro, documenta de forma inusualmente detallada el proceso de cuantizacion (distribucion de bits, calibracion, limites de memoria), lo que facilita evaluar su encaje en producción antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer MoE hibrida, tag `nemotron_h`) |
| Parametros totales | 31,578B (logicos, segun distribucion de bits del checkpoint) |
| Parametros activos | 3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | Hasta 1024K tokens (limite del modelo original); en Apple Silicon depende de la RAM (208K en 48 GB, 426K en 64 GB, 861K en 96 GB) |
| Tipos de cuantizacion | Precision mixta oQe: 5-bit afine grupo 64 (93,023% de pesos), 6-bit (0,455%), 8-bit (6,493%), BF16 (0,028%), FP32 (trazas); promedio efectivo 5,702 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de la familia Nemotron H de NVIDIA con arquitectura Mixture-of-Experts: 31,578B parametros totales de los que 3B se activan por token, lo que reduce sustancialmente el coste de decodificacion frente a un denso equivalente. Segun el desglose de almacenamiento del checkpoint, los expertos enrutados representan el 89,7% del espacio (20,195 GB), mientras que atencion, expertos compartidos y otras capas suman el 8,6% (1,939 GB) y embeddings junto con la cabeza de salida el 1,7% (0,374 GB). La arquitectura se etiqueta como `nemotron_h`, que en la familia Nemotron corresponde a un diseno hibrido (combinacion de capas de atencion y capas de estado recurrente), aunque la model card no detalla la proporcion exacta de cada tipo.

El checkpoint aqui descrito no ha sido entrenado, sino cuantizado: se parte de los pesos bfloat16 del modelo original (revision `382ac0c782af4bf77e1648df08cbfd219b99dcf1`) y se aplica el cuantizador oQe de oMLX 0.8.9 en un Apple M5 Max con 48 GB de RAM. La calibracion uso 128 muestras de 512 tokens para la matriz de importancia; como el modelo fuente no cabe en memoria en ese equipo, la sensibilidad por capa se midio sobre una copia temporal en 4 bits uniforme (proxy automatico de oMLX) y se omitio el paso de refinamiento de oQe. El checkpoint no incluye cabeza MTP (el original tampoco la tiene) ni torre de vision o audio: es estrictamente texto.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (los idiomas concretos no estan listados en la model card).
- Razonamiento en multiples pasos con separacion entre razonamiento y respuesta final: el autor verifica que en una prueba de codigo la respuesta correcta aparece separada del razonamiento.
- Generacion de codigo: en la prueba de carga y generacion, una peticion corta de programacion devolvio una funcion correcta.
- Tool calling / function calling: se verifico un ciclo completo de llamada a herramienta, resultado de herramienta y respuesta final.
- Contexto largo de hasta 1024K tokens (limitado por la RAM disponible en Apple Silicon).
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool calling y del modo de razonamiento separado.
- Ejecucion local en Apple Silicon mediante MLX y el servidor de oMLX.
- Sin capacidades de vision ni audio en este checkpoint.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera funciones completas y soporta tool calling; en un M5 Max con 48 GB se obtuvieron unos 128 tokens/s en decodificacion, suficiente para autocompletado y refactorizacion interactiva sin enviar codigo a la nube.
- Agentes de desarrollo con herramientas: el ciclo verificado de llamada a herramienta y respuesta final permite integrar el modelo en flujos de agente que consultan APIs, ejecutan comandos o leen ficheros dentro de un entorno local.
- Analisis de repositorios y documentos extensos: con 208K tokens de contexto en 48 GB (o 426K en 64 GB y 861K en 96 GB), cabe un repositorio mediano o un conjunto de documentos tecnicos en una sola ventana, evitando troceado y recuperacion.
- Procesamiento de expedientes o contratos largos: la ventana amplia permite comparar clausulas, resumir anexos y extraer datos estructurados de documentos que exceden el contexto tipico de 32K-128K.
- Conversaciones multi-turno con memoria extendida: el modelo puede mantener hilos largos de soporte tecnico o consultoria sin perder referencias anteriores, con un coste de KV cache de aproximadamente 6,5 GiB por cada 128K tokens en fp16.
- Prototipado y evaluacion de modelos MoE en local: util para investigadores que quieran medir el comportamiento de un MoE de 30B/3B activos en hardware Apple antes de comprometer presupuesto en GPUs de datacenter.
- Servidor local de inferencia con oMLX: el checkpoint se carga en el servidor de oMLX con guardia de memoria equilibrado, lo que permite exponer una API compatible con clientes de chat y herramientas desde un Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que la prueba realizada es una comprobacion de carga y generacion, no un benchmark de calidad.

| Metrica medida | Valor | Entorno |
|---|---|---|
| Tamano cargado | 21,05 GB | oMLX 0.8.9 build 4515, Apple M5 Max 48 GB, batch 1 |
| Velocidad de decodificacion | ~128 tokens/s | Apple M5 Max 48 GB, guardia de memoria equilibrado |
| KV cache | ~6,5 GiB por 128K tokens (fp16) | Estimacion del autor |
| Contexto maximo en 48 GB | 208K tokens | Guardia de memoria equilibrado de oMLX |
| Contexto maximo en 64 GB | 426K tokens | Guardia de memoria equilibrado de oMLX |
| Contexto maximo en 96 GB | 861K tokens | Guardia de memoria equilibrado de oMLX |
| Contexto maximo en 128 GB | 1024K tokens (completo) | Guardia de memoria equilibrado de oMLX |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pesos de 22,5 GB en disco y 21,05 GB cargados en oMLX; presupuesto de pesos calculado a 1,05x el tamano de fichero. A eso se suma el KV cache, de unos 6,5 GiB por 128K tokens en fp16.
- Apple Silicon: no cabe en Macs de 24 GB ni de 36 GB con el limite por defecto de GPU (dos tercios o 75% de la RAM); en 36 GB caben aproximadamente 45K tokens al 75% de limite. En 48 GB caben 208K tokens, en 64 GB 426K, en 96 GB 861K y en 128 GB se alcanza el maximo de 1024K. Aumentar `iogpu.wired_limit_mb` amplia el margen.
- GPU dedicadas: la model card no proporciona requisitos para GPU NVIDIA, AMD u otras; el checkpoint esta en formato MLX y requiere el runtime MLX (Apple Silicon).
- Opciones de despliegue: runtime MLX 0.32.5 y servidor de oMLX; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~128 tokens/s de decodificacion en Apple M5 Max de 48 GB con batch 1; no se han publicado datos de latencia de primer token ni de throughput con batch mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-oQ5e (este) | 31,578B totales / 3B activos | Hasta 1024K (limitado por RAM) | MLX safetensors, precision mixta 5,702 bits/peso | OpenMDW 1.1 | Hugging Face, ejecucion local en Apple Silicon |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,578B totales / 3B activos | Hasta 1024K | bfloat16 | OpenMDW 1.1 | Hugging Face, pesos originales |
| Otros modelos MoE de 30B con 3B activos | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida disponible es la del modelo cuantizado frente a su modelo base: misma arquitectura, mismos parametros logicos y misma ventana de contexto, pero el checkpoint oQ5e reduce el almacenamiento a 22,5 GB y 5,702 bits/peso efectivos, a cambio de la perdida de precision inherente a la cuantizacion. No se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion; se recomienda revisar la documentacion de NVIDIA para el modelo original.
- Riesgo de alucinacion: no se ha evaluado en este checkpoint; la cuantizacion a 5 bits promedio puede degradar ligeramente tareas sensibles a precision numerica o de codigo, aunque el autor verifico un ejemplo de generacion de codigo correcto.
- El checkpoint no ha pasado el paso de refinamiento de oQe y la sensibilidad por capa se midio sobre un proxy en 4 bits uniforme, no sobre bfloat16 completo; esto puede afectar la asignacion optima de precision por capa.
- Idiomas soportados no disponibles: la model card no lista idiomas, por lo que el rendimiento multilingue no esta verificado.
- Licencia: OpenMDW 1.1 heredada del modelo base; hay que revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar tipo Apache 2.0.
- Restricciones de despliegue: el formato es MLX safetensors y requiere runtime MLX en Apple Silicon; no es directamente usable en GPUs NVIDIA sin conversion adicional.
- Limite practico de contexto en Apple Silicon: en Macs de 48 GB el contexto maximo real con guardia equilibrado es de 208K, no de 1024K, y el KV cache consume unos 6,5 GiB por 128K tokens.
- El contador de parametros de la ficha de Hugging Face no esta verificado por la plataforma; los datos de parametros utilizados aquí provienen de la distribucion de bits publicada por el autor.
- Sin cabeza MTP, por lo que no se aprovecha decodificacion especulativa nativa del modelo fuente en esta copia.
- Uso en produccion: al no haber benchmarks de calidad publicados, deberia validarse con evaluaciones propias antes de desplegar en tareas criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/Nemotron-Labs-Cascade-3-30B-A3B-oQ5e
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio del cuantizador oQ (oMLX): https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
