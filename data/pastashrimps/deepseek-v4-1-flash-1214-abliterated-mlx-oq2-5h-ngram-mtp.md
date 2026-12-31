# pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp es una cuantizacion comunitaria en formato oMLX del modelo DeepSeek-V4.1-Flash-1214, preparada por el usuario pastashrimps para ejecutarse en Apple Silicon. Parte del checkpoint oQ2.5h de Jundot, al que se le aplica una edicion de reduccion de rechazos ("abliterated") procedente de OpenUncensored, todo empaquetado con pesos en safetensors y disenado para el runtime oMLX de Jundot.

El modelo es un transformer de mezcla de expertos (MoE) con vision (pipeline image-text-to-text), 253.431.104.546 parametros totales y un tamano de repositorio de 421,9 GB. Incorpora tablas N-gram en FP8 (Engram) con offload a SSD, un modelo borrador MTP embebido (DSpark) para decodificacion especulativa y cuantizacion mixta oQh v2 con kernels trellis. Su relevancia actual reside en que permite ejecutar un modelo de 253.000 millones de parametros en un Mac de 256 GB de memoria unificada, con tasas medidas de 102,5 a 150,0 tok/s en generacion.

La ficha describe unicamente los datos publicados en la informacion disponible; los apartados sin datos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con vision (deepseek_v41) |
| Parametros totales | 253.431.104.546 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido pruebas con prompts de hasta 200.000 tokens) |
| Tipos de cuantizacion | oQ2.5h (preset de precision mixta oQh v2, kernels trellis); 3,094 bits por peso excluyendo Engram; 4,422 bits por peso en el total de tensores; tablas Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (26 shards, libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con capacidad de vision, identificado en los metadatos como deepseek_v41. El checkpoint incorpora tablas N-gram (Engram) almacenadas en FP8 y un modelo borrador MTP (multi-token prediction) embebido de 112 tensores, con tres etapas de prediccion DSpark, que habilita decodificacion especulativa con profundidad adaptativa de hasta cinco posiciones de borrador. La cuantizacion es oQ2.5h, un preset de precision mixta oQh v2 con kernels trellis (oqh-trellis) y mxfp8, que reduce los pesos fuera de Engram a 204,07 GiB frente a los 287,92 GiB de la variante oQ4e, manteniendo 188,83 GiB de tablas FP8.

La edicion "abliterated" se reconstruyo desde los pesos FP8 originales del checkpoint de DeepSeek: se reconstruyeron 62 proyecciones, se aplico una edicion de rango dos en alta precision y el resultado se codifico directamente en oMLX T6. Solo cambiaron 62 pesos empaquetados y sus 62 tensores de escala por fila; los 2.410 tensores restantes de 2.534 coinciden byte a byte con el checkpoint de Jundot, incluidos los expertos enrutados, los signos de rotacion, la pila de vision y las tres etapas de prediccion DSpark. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento de multiples pasos y contexto largo: se han medido pruebas con prompts de 65.536 y 200.000 tokens.
- Generacion de codigo: los benchmarks publicados se ejecutaron en tarea Code (Python).
- Decodificacion especulativa mediante Lightning MTP con modelo borrador DSpark embebido.
- Reduccion de rechazos mediante edicion abliterated en los pesos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: el modelo se ejecuta en oMLX con Lightning MTP y CED Prefill, alcanzando 150,0 tok/s con 65.536 tokens de entrada en una tarea de Python, lo que lo hace adecuado para asistencia de programacion interactiva sin salida a la nube.
- Analisis de documentos extensos: con prompts de hasta 200.000 tokens y un prefill de 3.746,2 tok/s, permite resumir o consultar repositorios y documentacion muy largos en una sola pasada.
- Asistentes de investigacion con vision: el pipeline image-text-to-text permite incorporar imagenes junto a texto en flujos de analisis de articulos, capturas o figuras.
- Prototipado de agentes con contexto largo: la combinacion de ventana amplia y decodificacion especulativa reduce el tiempo de respuesta en cadenas de razonamiento multi-paso, aunque el soporte de tool calling no esta documentado.
- Evaluacion de modelos sin censura en entornos controlados: la edicion abliterated esta pensada para casos donde las politicas de rechazo del modelo base interfieren con la tarea, siempre bajo la responsabilidad del operador.
- Investigacion sobre cuantizacion mixta y offload: las tablas Engram en FP8 con lectura bajo demanda desde SSD permiten estudiar el equilibrio entre memoria unificada y almacenamiento en modelos MoE de gran tamano.
- Despliegue en estaciones de trabajo Mac de 256 GB: permite servir el modelo en local sin GPUs dedicadas, con un pico de asignacion MLX de 207,80 GiB medido en la prueba de 200.000 tokens.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia en un M5 Ultra con 64 nucleos de GPU y 256 GB de memoria unificada, con oMLX y Lightning MTP mas CED Prefill activados, generando 128 tokens por peticion y sin tokens de prompt en cache.

| Metrica | 65.536 tokens de entrada | 200.000 tokens de entrada |
|---|---|---|
| Decode (31 dic 2026) | 150,0 tok/s | 140,4 tok/s |
| Decode (28 dic 2026) | 96,4 tok/s | 105,8 tok/s |
| Prefill (31 dic 2026) | 3.875,7 tok/s | 3.746,2 tok/s |
| Time to first token | 16,91 s | 53,39 s (antes 72,09 s) |
| Tiempo total de peticion | no disponible | 54,30 s |
| Pico de asignacion MLX | no disponible | 207,80 GiB |

En el rango de ocho longitudes de prompt probadas, la generacion se mantuvo entre 102,5 y 150,0 tok/s en peticiones individuales. El autor advierte que cada fecha tiene una sola observacion por longitud, que ambas builds de oMLX estaban modificadas localmente y que las condiciones de warmup y la aceptacion de borradores difirieron, por lo que los resultados muestran el cambio entre ejecuciones y no aislar el efecto de la actualizacion de oMLX. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 204,07 GiB para los pesos fuera de Engram antes de KV cache, buffers de trabajo, macOS y otras aplicaciones; 188,83 GiB adicionales de tablas FP8 Engram que se mantienen en SSD con SSD N-gram Offload. Pico de asignacion MLX medido: 207,80 GiB.
- Almacenamiento: 421,88 GB para los shards de pesos en un SSD rapido, mas espacio libre para la descarga y la cache.
- GPU recomendadas: Apple M5 Ultra con 64 nucleos de GPU y 256 GB de memoria unificada (unico hardware con mediciones publicadas).
- Cabe en GPU consumer: no; requiere un Mac de 256 GB de memoria unificada y no hay datos de ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior con soporte de oQh v2 (las mediciones usaron una build local modificada 0.8.10.dev2 y una 0.8.9 parcheada); los ejemplos genericos de carga con MLX pueden carecer de los kernels trellis necesarios.
- Configuracion: activar SSD N-gram Offload y dejar MoE Expert Offload desactivado; activar Lightning MTP con profundidad adaptativa y hasta cinco posiciones de borrador; para el setup de benchmark, CED Prefill activado y TurboQuant KV desactivado.
- Latencia y throughput: 150,0 tok/s de decode y 16,91 s hasta el primer token con 65.536 tokens de entrada; 140,4 tok/s y 53,39 s hasta el primer token con 200.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp | 253.431.104.546 | no disponible (probado hasta 200.000) | 102,5-150,0 tok/s en M5 Ultra 256 GB | MIT | Hugging Face, 120 descargas |
| pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint original FP8) |

La variante oQ4e conserva las mismas tablas FP8 y los mismos 112 tensores MTP, pero ocupa un 29,1% mas de almacenamiento fuera de Engram (287,92 GiB frente a 204,07 GiB). No hay datos publicados de benchmarks para las otras variantes en la informacion disponible.

## Limitaciones y advertencias

- La edicion abliterated reduce los rechazos del modelo; puede producir contenido que el modelo original bloquearia, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o tasas de alucinacion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- La licencia MIT cubre este checkpoint, pero el modelo base de DeepSeek y el checkpoint intermedio de Jundot tienen condiciones propias que deben verificarse antes de uso comercial.
- Requiere hardware muy especifico (Mac de 256 GB con Apple Silicon) y una build de oMLX con soporte oQh v2; el cargador generico de MLX puede fallar por falta de kernels trellis.
- Los benchmarks son de una unica observacion por longitud, con builds modificadas localmente y condiciones de warmup distintas; no permiten aislar el efecto de la actualizacion de oMLX.
- El offload de las tablas Engram a SSD depende de la velocidad del almacenamiento y anade latencia de lectura.
- No hay informacion sobre tool calling, modo de razonamiento explicito ni parametros activos del MoE.
- El repositorio tiene solo 120 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp
- Modelo base: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp
- Checkpoint original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edicion OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Variante abliterated oQ4e: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Release oMLX 0.8.10.dev2: https://github.com/jundot/omlx/releases/tag/v0.8.10.dev2
- Benchmark 65.536 tokens: https://omlx.ai/benchmarks/performance/8umm0aqy
- Benchmark 200.000 tokens: https://omlx.ai/benchmarks/performance/6whqno52
- Benchmark 65.536 tokens (28 dic): https://omlx.ai/benchmarks/performance/wp1ipu7l
- Benchmark 200.000 tokens (28 dic): https://omlx.ai/benchmarks/performance/ni403ci3
- Checksums SHA-256: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp/blob/main/SHA256SUMS
