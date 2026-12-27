# trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark

## Resumen

Este repositorio no contiene un modelo nuevo, sino una receta de despliegue (`serving-recipe`) publicada por el usuario trinadin para ejecutar el checkpoint MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored en tres nodos NVIDIA DGX Spark (GB10) con paralelismo tensorial TP=3. El objetivo es servir el modelo completo con una ventana de contexto de 1.048.576 tokens y 64 secuencias concurrentes sobre hardware de serie, sin modificaciones de kernel, paginas de 4 KiB, ni swap, THP o MOK.

La receta se apoya en el proyecto `spark-ds41f` de christopherowen, que aporta la compilacion de vLLM 0.35 con 24 parches ligeros y kernels TileLang; este repositorio solo anade la configuracion de sitio, una capa de gestion de memoria dentro del contenedor, una valvula de page-cache y el registro de validacion. La version actual es la v2.14.0, que eleva el suelo de admision de 1200 a 1500 MiB tras dos muertes por guardia de memoria en trafico real.

Es relevante para quienes necesitan servir modelos de contexto extremo en clústeres pequenos de hardware de consumo profesional, con cifras medidas de prefill, decodificacion y concurrencia en lugar de valores por defecto del fabricante. El repositorio ocupa 0.0 GB, no tiene descargas ni likes y se publico el 22 de noviembre de 2026, con ultima actualizacion el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer de atencion completa por el uso de vLLM y pool KV, sin confirmacion en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (implicito en vLLM; no confirmado explicitamente en la informacion) |

Especificaciones adicionales de la receta:

| Parametro | Valor |
|---|---|
| Paralelismo | TP=3 sobre tres nodos DGX Spark GB10 (NVIDIA GB10) |
| Secuencias concurrentes | 64 |
| Pool KV | 5.49M tokens (en la pila v2.11 sin full-head) |
| Reserva de memoria por cuerpo de peticion | 80 MiB por MiB de cuerpo (desde v2.11) |
| Cap de reserva | 1024 MiB |
| Suelo de admision | 1500 MiB (v2.14.0) |
| Tamano de pagina | 4 KiB, sin cambios |
| Runtime | vLLM 0.35 con 24 parches y kernels TileLang |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored. La receta indica que el stack referencia vLLM 0.35 con 24 parches ligeros y kernels TileLang, lo que es coherente con una arquitectura transformer con atencion kernelizada, pero no especifica si existe mezcla de expertos, atencion lineal o decodificacion especulativa.

En el plano del despliegue, la innovacion tecnica documentada es la gestion de memoria: reserva en vuelo proporcional al cuerpo de la peticion (ajustada de 200 a 80 MiB/MiB en varias versiones), cap de 1024 MiB, suelo de admision configurable, graph96, batch4096, threshold3072 y un mecanismo `waiter-triggered trim` que ejecuta `malloc_trim(0)` cuando una peticion espera admision, limitado a una vez cada 5 s mediante `DS41_TRIM_WAIT_S`. La version v2.12.0, que intentaba full-head prefill, se retiro por consumir 4.03 GB de KV y dejar solo ~1.9 GiB de memoria libre en reposo, con dos muertes por guardia de memoria en trafico real.

## Capacidades

- Generacion de texto con ventana de contexto muy larga (1.048.576 tokens).
- Servicio concurrente de hasta 64 secuencias.
- Protocolo de validacion propio de la receta: comprobaciones de calidad, protocolo, NaN, fingerprint, memoria, identidad y capas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Analisis de repositorios y corpus documentales de cientos de miles de tokens: el pool KV de 5.49M tokens y la ventana de 1M permiten cargar un codebase completo o una coleccion de informes en una sola sesion; la receta gestiona la admision para no agotar la memoria del nodo.
- Atencion al cliente con historial largo: hasta 64 secuencias concurrentes con contexto compartido de 1M tokens permiten mantener conversaciones multi-turno con trazas extensas sin truncar.
- Procesado de contratos y expedientes legales: el gate de la receta valida 5×1M needle y una bateria de 16×335K, util para verificar que el modelo recupera informacion en posiciones profundas del contexto.
- Evaluacion de recuperacion en contexto (needle-in-a-haystack) a escala: el registro de validacion incluye pruebas especificas de recuperacion a 1M, lo que permite usar la receta como banco de pruebas de modelos de contexto largo.
- Servicio por lotes de chats de 410K tokens: la validacion mide la admision simultanea de nueve chats de 410K (trough MemAvailable 2118,8 MiB en el soak de seis oleadas), adecuado para pipelines de analisis masivo.
- Investigacion sobre decodificacion en contexto extremo: la receta registra latencia de prefill (8,5K tok/s a 64K y 8,0K tok/s a 940K) y decodificacion a 1M (80,3 tok/s tras 158,1 s de prefill), datos utiles para planificar cargas de trabajo en contextos de un millon de tokens.
- Despliegue en clústeres pequenos de DGX Spark: sirve como configuracion reproducible para equipos que ya disponen de tres nodos GB10 y no quieren modificar el sistema operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos publicados son de rendimiento del stack de servicio, procedentes de las tarjetas de validacion:

| Metrica | Valor |
|---|---|
| Prefill a 64K | 8,5K tok/s |
| Prefill a 940K | 8,0K tok/s |
| Decodificacion a 1M (v2.14.0) | 80,3 tok/s tras 158,1 s de prefill |
| Concurrencia c1..c64 (v2.14.0) | 64,9 / 224,7 / 411,9 / 527,1 / 648,3 / 772,6 / 969,0 tok/s |
| Tarjeta de validacion v2.14.0 | 56/0 |
| Soak sostenido de seis oleadas | 24/24, trough MemAvailable 2118,8 MiB, cero timeouts |
| Chats de 410K admitidos simultaneamente | nueve |
| Memoria libre en reposo (pila v2.11) | ~3,2 GiB |
| Suelo de MemAvailable | >= 2 GiB (medido 2146 MiB en v2.14.0) |

## Requisitos de hardware

- Tres nodos NVIDIA DGX Spark con GPU GB10 y paralelismo tensorial TP=3.
- Memoria del sistema: el registro de validacion exige un suelo de MemAvailable de 2 GiB; la receta fija un suelo de admision de 1500 MiB y reserva 80 MiB por MiB de cuerpo de peticion (hasta 1024 MiB).
- No caben en GPU de consumo convencional (RTX 4090 y similares): la configuracion esta disenada para DGX Spark con TP=3 y un pool KV de 5.49M tokens.
- Despliegue: vLLM 0.35 con 24 parches y kernels TileLang del proyecto `spark-ds41f`. No se mencionan llama.cpp, Ollama ni TGI.
- Ninguna modificacion de kernel o driver es necesaria: paginas de 4 KiB de serie, sin swap, sin THP ni MOK.
- Latencia y throughput medidos: 8,0K tok/s de prefill a 940K; 80,3 tok/s de decodificacion a 1M tras 158,1 s; escalado concurrente de 64,9 a 969,0 tok/s entre c1 y c64.

## Comparativa con modelos similares

No disponible. El repositorio es una receta de despliegue, no un modelo, y la informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored frente a alternativas.

## Limitaciones y advertencias

- El repositorio es una configuracion y no un modelo: no aporta pesos (tamano 0.0 GB) y depende del checkpoint base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored y del proyecto `spark-ds41f`.
- La v2.12.0 con full-head prefill fue retirada tras dos muertes por guardia de memoria en trafico real; la tarjeta individual de validacion no detecto la falta de margen.
- La v2.14.0 eleva el suelo de admision a 1500 MiB para evitar muertes por memoria bajo carga sostenida; los valores anteriores de validacion corresponden a configuraciones distintas.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni capacidades funcionales del modelo base.
- El nombre del checkpoint base incluye "uncensored", pero no se documentan restricciones ni comportamiento de contenido.
- La licencia MIT figura en los metadatos del repositorio; no se especifica la licencia del modelo base ni restricciones para uso comercial del mismo.
- El proyecto depende de vLLM 0.35 con 24 parches y kernels TileLang, lo que ancla la receta a una version concreta y complica su mantenimiento.
- No se publican datos de calidad del modelo ni de latencia p95/per-peticion; las cifras son medias de ejecucion del stack.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark)
- [Modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored](https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored)
- [Proyecto spark-ds41f](https://github.com/christopherowen/spark-ds41f)
