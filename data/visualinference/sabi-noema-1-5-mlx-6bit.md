# VisualInference/Sabi-Noema-1.5-MLX-6bit

## Resumen

Sabi-Noema 1.5 MLX 6-bit es una cuantizacion en 6 bits, en formato MLX, del modelo base sabicap/sabi-noema-1.5, realizada de forma independiente por VisualInference para ejecucion en Apple silicon. El modelo emplea una arquitectura hibrida con dos pasadas LoopRes: el cargador ejecuta 96 visitas sobre 64 capas fisicas, con estados separados de atencion y recurrentes en cada visita, de modo que cargar el decoder como un Qwen convencional omitiria la segunda pasada aprendida sobre las capas 16-47.

La cuantizacion deja 20,43 GiB de pesos del decoder, con todas las 402 matrices empaquetadas a 6 bits y grupos afines de 64. Segun las comprobaciones del autor en un M5 Max de 36 GiB, esta version coincide con BF16 en el token mas probable en las 520 posiciones muestreadas, con una divergencia KL de 0,000525 nats por posicion en respuestas cortas y 0,000090 en una conversacion de herramientas de 16.522 tokens.

Es relevante porque ofrece una alternativa de alta fidelidad para equipos Apple silicon con memoria suficiente, manteniendo el soporte de tool calling, modo de razonamiento configurable y, mediante un encoder de vision separado de 0,86 GiB, entrada de imagenes y fotogramas de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer hibrido con LoopRes (dos pasadas, 96 visitas sobre 64 capas fisicas; atencion y estado recurrente separados por visita) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card no especifica la longitud configurada) |
| Tipos de cuantizacion | 6 bits, grupos afines de 64; proyecciones DeltaNet de decaimiento y actualizacion sin cuantizar; 23 tensores de router en FP32 |
| Idiomas soportados | No disponible (las pruebas locales mencionan traduccion a espanol y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con codigo personalizado (`noema.py`) |

## Arquitectura y entrenamiento

El modelo base es sabicap/sabi-noema-1.5, un decoder con innovaciones de tipo LoopRes que repite el paso por las capas 16-47, sumando 96 visitas sobre 64 capas fisicas. Cada visita mantiene estados de atencion y recurrentes propios. La cuantizacion MLX de VisualInference convierte los layouts de convolucion, aplica los offsets de RMSNorm en FP32 y promueve a FP32 los 23 tensores de router procedentes del adaptador fijado. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La model card advierte de que es necesario revisar `noema.py` antes de habilitar codigo personalizado, ya que cargar el decoder como un Qwen estandar saltaria la segunda pasada aprendida. El encoder de vision es un componente separado de 0,86 GiB que anade pesos al repositorio; la generacion de texto estandar con MLX-LM usa solo el decoder.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Modo de razonamiento configurable: por defecto `xhigh`, con soporte para `low` y `medium`, y opcion de desactivar el razonamiento (`enable_thinking=False`).
- Tool calling y function calling: llamadas estructuradas del asistente con argumentos en diccionario y resultados enviados como mensajes `tool`; el cliente decide que llamadas ejecutar.
- Razonamiento multi-paso y simulaciones de varios turnos con llamadas a herramientas (la model card reporta una simulacion de seis turnos con 14 llamadas a herramientas).
- Capacidades multilingues: las pruebas locales incluyen traduccion a espanol y chino.
- Entrada multimodal opcional (imagenes y fotogramas de video) mediante el encoder de vision separado, con preprocesado y indexado de posiciones en Transformers y ejecucion del encoder, merger, embedding rotatorio multimodal y decoder en MLX; esta ruta usa decodificacion greedy con razonamiento desactivado.
- Aritmetica y razonamiento de intervalos en esfuerzo bajo (verificado en las pruebas locales del autor).

## Casos de uso

- Asistente local en Apple silicon: el modelo se ejecuta con `mlx_lm.generate` en un M5 Max de 36 GiB con 9,8 tok/s de decodificacion en la version 6-bit, adecuado para uso interactivo en escritorio sin GPU dedicada.
- Agentes con herramientas en local: el soporte de tool calling con llamadas estructuradas y mensajes `tool` permite integrarlo en flujos de agente que editan ficheros o consultan APIs; la model card reporta una prueba local de edicion y validacion de un fichero JSON temporal.
- Automatizacion de edicion de codigo: las pruebas locales incluyen dos ediciones simuladas de Python y un ejercicio de dos ediciones; el modelo puede usarse en pipelines locales de asistencia a programacion.
- Analisis de imagenes y video en local: con el encoder de vision de 0,86 GiB y `run_vision.py`, se pueden describir imagenes o detectar cambios entre fotogramas de video (`--frames --fps 2`), util para revision de capturas o inspeccion visual sin subir datos a la nube.
- Traduccion y tareas multilingues: las pruebas locales verifican traduccion a espanol y chino, por lo que es adecuado para tareas de traduccion en escritorio con requisitos de privacidad.
- Razonamiento con esfuerzo ajustable: la plantilla de chat permite elegir `low`, `medium` o `xhigh`, lo que facilita equilibrar latencia y calidad en tareas de razonamiento de intervalos o aritmetica.
- Recuperacion de estado en conversaciones con herramientas: la model card reporta recuperacion de un fichero movido y recuerdo de un ID anterior en una simulacion de seis turnos, util en flujos de agente con estado persistente.

## Benchmarks y rendimiento

La model card incluye comprobaciones locales del autor en un M5 Max con 36 GiB, no benchmarks publicos estandar:

| Build | GiB | Bits/peso | KL corto (↓) | KL herramientas (↓) | Top-1 herramientas | Preguntas | Decodificacion (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La referencia fue el decoder BF16 original en la misma implementacion MLX, transmitido capa a capa. La KL mide la divergencia media sobre todo el vocabulario en nats por posicion muestreada: 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversacion de herramientas de 16.522 tokens con continuaciones fijas. Las preguntas son 24 sondas de cuatro opciones con razonamiento desactivado; BF16 obtuvo 20/24. La velocidad de decodificacion proviene de un ejercicio Python separado de dos ediciones y excluye el procesado del prompt y la carga del modelo. El propio autor advierte de que estas comprobaciones limitadas no establecen el rendimiento en los benchmarks originales ni en toda la longitud de contexto configurada.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 20,43 GiB de pesos del decoder en 6 bits; el repositorio ocupa 22,9 GB. El encoder de vision anade 0,86 GiB. Hay que dejar margen para la cache del prompt, buffers temporales, macOS y otras aplicaciones.
- GPU recomendadas: Apple silicon; las pruebas del autor se hicieron en un M5 Max con 36 GiB. No hay datos para GPU NVIDIA.
- Cabe en consumer: si, en equipos Apple silicon con memoria unificada suficiente (36 GiB probados); las variantes 3-bit Mixed (11,83 GiB) y 4-bit (14,17 GiB) del mismo repositorio reducen el requisito.
- Despliegue: MLX y MLX-LM (probado con Python 3.12, `mlx==0.32.5`, `mlx-lm==0.32.2`, `transformers==5.27.1`), con `--trust-remote-code`; para vision, `run_vision.py` con `torch==2.16.0`, `torchvision==0.29.2` y `pillow==13.0.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,8 tok/s de decodificacion en 6-bit en un M5 Max de 36 GiB, excluyendo procesado de prompt y carga; 9,1 tok/s en 8-bit y 16,5 tok/s en 3-bit Mixed. Se recomienda empezar con una sola secuencia y `--prefill-step-size 256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema 1.5 MLX 6-bit | No disponible (20,43 GiB en 6 bits) | No disponible | KL 0,000525 corto; 384/384 top-1 en herramientas; 9,8 tok/s en M5 Max | Apache 2.0 | Hugging Face, MLX |
| Sabi-Noema 1.5 MLX 8-bit | No disponible (26,68 GiB en 8 bits) | No disponible | KL 0,000212 corto; 384/384 top-1; 9,1 tok/s | Apache 2.0 | Hugging Face, MLX |
| Sabi-Noema 1.5 MLX 4-bit | No disponible (14,17 GiB en 4 bits) | No disponible | KL 0,007019 corto; 383/384 top-1; 15,7 tok/s | Apache 2.0 | Hugging Face, MLX |
| sabicap/sabi-noema-1.5 (BF16) | No disponible | No disponible | Referencia de las comprobaciones locales (20/24 en sondas) | No disponible en la informacion proporcionada | Hugging Face |

No hay datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 6-bit introduce una divergencia pequena pero no nula frente a BF16 (KL de 0,000525 nats por posicion en respuestas cortas) y fallo una pregunta de ordenacion que la referencia acerto.
- Las comprobaciones del autor son limitadas y no establecen el rendimiento en los benchmarks originales ni en toda la longitud de contexto configurada.
- Requiere `--trust-remote-code` y revisar `noema.py` antes de ejecutar codigo personalizado; cargar el decoder como un Qwen estandar omite la segunda pasada LoopRes.
- La ruta de vision usa decodificacion greedy con razonamiento desactivado; los fotogramas deben tener dimensiones iguales y estar en orden cronologico.
- La longitud de contexto, los idiomas soportados y los parametros totales no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no hay datos publicados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia; no se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-6bit
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revision fijada del modelo base: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Coleccion Apple silicon: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Codigo del decoder: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-6bit/blob/main/noema.py
- Runner de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-6bit/blob/main/run_vision.py
- Directorio del encoder de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-6bit/tree/main/vision
