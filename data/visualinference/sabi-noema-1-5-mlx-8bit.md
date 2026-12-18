# VisualInference/Sabi-Noema-1.5-MLX-8bit

## Resumen
Sabi-Noema 1.5 MLX 8-bit es una cuantizacion en 8 bits, en formato MLX, del modelo base sabicap/sabi-noema-1.5, publicada por VisualInference para ejecucion en Apple Silicon. El port es independiente y mantiene la arquitectura original LoopRes del modelo base, con dos pasadas sobre las capas del decoder (96 visitas a 64 capas fisicas) y estados separados de atencion y recurrentes por visita. Incluye pesos del decoder de 26,68 GiB y un codificador de vision opcional de 0,86 GiB.

El modelo esta pensado para generacion de texto conversacional con soporte de tool calling y razonamiento configurable (niveles low, medium y xhigh en la plantilla de chat). Su relevancia actual radica en que permite ejecutar en hardware Apple un modelo de gran tamano con cuantizacion de 8 bits y una divergencia KL muy baja respecto a la referencia BF16 (0,000212 nats por posicion en trazas cortas), a costa de un consumo de memoria elevado y de requerir codigo personalizado para no omitir la segunda pasada de LoopRes.

La informacion disponible no detalla el numero de parametros totales, la longitud de contexto ni los idiomas soportados; estos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoopRes (dos pasadas; 96 visitas a 64 capas fisicas), atencion y estados recurrentes separados por visita |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (grupos afines de 64); 402 matrices empaquetadas a 8 bits; proyecciones DeltaNet de decaimiento y actualizacion sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 bits); repo de 29,6 GB; pesos del decoder 26,68 GiB; vision 0,86 GiB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura LoopRes en la que el decoder ejecuta dos pasadas sobre las capas 16-47, con 96 visitas a 64 capas fisicas y estados de atencion y recurrentes distintos para cada visita. Cargar el decoder como un Qwen estandar omitiria la segunda pasada aprendida, por lo que el port requiere `trust_remote_code` y revisar `noema.py` antes de habilitar codigo personalizado. La cuantizacion usa 8 bits con grupos afines de 64, convierte los layouts de convolucion, aplica offsets de RMSNorm en FP32 y promueve 23 tensores de router desde el adaptador fijado a FP32. Las proyecciones DeltaNet de decaimiento y actualizacion permanecen sin cuantizar.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un adaptador fijado para los tensores de router, pero no detalla el proceso de entrenamiento del modelo base.

## Capacidades
- Generacion de texto conversacional con plantilla de chat propia.
- Razonamiento configurable mediante niveles low, medium y xhigh; la plantilla por defecto usa xhigh y permite desactivar el modo thinking.
- Tool calling y function calling: conserva llamadas estructuradas del asistente con argumentos en diccionario y envia los resultados como mensajes `tool`; el cliente decide que llamadas ejecutar.
- Razonamiento multi-paso y simulacion de conversaciones con multiples llamadas a herramientas (se probo una simulacion de seis turnos con 14 llamadas).
- Capacidades multilingues: la model card cita pruebas de traduccion a espanol y chino, aunque no se especifica la lista completa de idiomas.
- Vision opcional mediante un codificador separado de 0,86 GiB: soporta imagenes y fotogramas de video con muestreo por FPS, con decodificacion greedy y thinking desactivado.
- Razonamiento aritmetico y de intervalos con esfuerzo bajo.
- Dos tokens de parada del modelo original habilitados.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y niveles de razonamiento ajustables, ejecutandose integramente en Apple Silicon mediante mlx-lm.
- Agente con tool calling: integrable en flujos donde el cliente ejecuta las llamadas estructuradas y devuelve resultados como mensajes `tool`; se valido en una simulacion de seis turnos con 14 llamadas y recuperacion de un ID anterior.
- Edicion de codigo asistida: la model card documenta pruebas de dos ediciones simuladas de Python y una tarea de dos ediciones usada para medir velocidad de decodificacion (9,1 tok/s en M5 Max de 36 GiB).
- Analisis de imagenes: con el codificador de vision y `run_vision.py` se pueden describir fotografias o comparar fotogramas de video con muestreo por FPS.
- Traduccion: se citan pruebas de traduccion a espanol y chino, adecuado para tareas de traduccion puntual en local.
- Automatizacion de ficheros JSON: se documento una prueba local de API que edito y valido un fichero JSON temporal, util para pipelines de validacion de datos.
- Razonamiento aritmetico y de intervalos: con thinking desactivado y esfuerzo bajo, apropiado para calculos acotados donde se prioriza latencia.

## Benchmarks y rendimiento
La model card incluye comprobaciones locales en un M5 Max con 36 GiB comparando las seis variantes cuantizadas frente a la referencia BF16 en la misma implementacion MLX. KL mide la divergencia media de vocabulario completo en nats por posicion muestreada; se evaluaron 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversacion de herramientas de 16.522 tokens. Las preguntas son 24 sondas de cuatro opciones con thinking desactivado (BF16 obtuvo 20/24).

| Build | GiB | Bits/peso | KL corta ↓ | KL tool ↓ | Coincidencias top-1 tool | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La velocidad de decodificacion se midio en un ejercicio separado de dos ediciones en Python y excluye el procesamiento del prompt y la carga del modelo. La model card advierte que estas comprobaciones limitadas no establecen el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada. El 8-bit y el 6-bit coincidieron en todos los tokens top muestreados en ambas trazas fijas; ambos fallaron una pregunta de ordenacion que la referencia acerto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: 26,68 GiB solo de pesos del decoder en 8 bits; el repo completo ocupa 29,6 GB y el codificador de vision anade 0,86 GiB.
- En pruebas con un Mac de 36 GiB y otras aplicaciones abiertas, el uso de swap del sistema alcanzo unos 10 GiB; la model card recomienda dejar margen amplio de memoria.
- GPU recomendadas: Apple Silicon (probado en M5 Max de 36 GiB). No se documentan pruebas en A100, H100 ni RTX 4090, y el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU consumer Apple de 36 GiB o superiores con margen; en equipos de menor memoria no hay datos de viabilidad para esta variante de 8 bits.
- Opciones de despliegue: mlx-lm 0.32.2 con mlx 0.32.5, Python 3.12 y transformers 5.27.1; generacion por CLI con `mlx_lm.generate` o API Python `load`/`generate`. Para vision, `run_vision.py` con torch 2.16.0, torchvision 0.29.2 y pillow 13.0.0. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,1 tok/s de decodificacion en M5 Max de 36 GiB (excluye preprocesado del prompt y carga); `prefill_step_size` de 256 recomendado en los ejemplos.

## Comparativa con modelos similares
La model card compara las seis variantes cuantizadas del mismo modelo (3-bit Mixed, Agent Mixed, 4-bit, 5-bit, 6-bit y 8-bit), con los datos de la tabla de benchmarks. No se proporcionan comparaciones con otros modelos de la misma categoria.

| Variante | GiB | Bits/peso | KL corta ↓ | KL tool ↓ | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 19/24 | 9,1 |

## Limitaciones y advertencias
- Requiere ejecutar codigo personalizado (`trust_remote_code`); la model card recomienda revisar `noema.py` y el loader del decoder antes de habilitarlo, ya que cargar el decoder como un Qwen estandar omitiria la segunda pasada de LoopRes.
- Consumo de memoria elevado: 26,68 GiB de pesos y hasta unos 10 GiB de swap en un Mac de 36 GiB con otras aplicaciones abiertas.
- Las comprobaciones publicadas son limitadas y no establecen el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alulcinacion: no cuantificado; las pruebas locales muestran un fallo en una pregunta de ordenacion frente a la referencia BF16.
- En thinking desactivado, las variantes 3-bit Mixed y Agent Mixed devolvieron rangos correctos como objetos donde el comprobador estricto esperaba pares.
- La ruta de vision usa decodificacion greedy con thinking desactivado y requiere fotogramas de iguales dimensiones en orden cronologico.
- La licencia es Apache 2.0, que permite uso comercial; no se detallan restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un port independiente, no oficial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-8bit
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revision fijada del modelo base: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Coleccion Apple Silicon: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Codigo del loader: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-8bit/blob/main/noema.py
- Runner de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-8bit/blob/main/run_vision.py
- Directorio de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-8bit/tree/main/vision
