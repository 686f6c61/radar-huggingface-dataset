# VisualInference/Sabi-Noema-1.5-MLX-5bit

## Resumen

Sabi-Noema 1.5 MLX 5-bit es una cuantización en 5 bits del modelo base `sabicap/sabi-noema-1.5`, publicada por VisualInference como port independiente para Apple Silicon mediante la librería MLX. El modelo emplea una arquitectura híbrida denominada LoopRes, que ejecuta dos pasadas sobre un conjunto de capas recurrentes: el cargador realiza 96 visitas a 64 capas físicas, manteniendo estados de atención y recurrentes separados en cada visita. Esta segunda pasada aprendida por las capas 16 a 47 es la innovación principal del modelo y se pierde si se carga como un transformer Qwen convencional.

La versión 5-bit ocupa 17,30 GiB de pesos de decodificador y está pensada como punto de partida para equipos Mac con 36 GiB de memoria unificada. En las pruebas del autor, completó una simulación de herramientas de 19.347 tokens a 11,9 tokens/s con un pico de memoria MLX de 20,51 GiB, y retuvo 21 de 24 respuestas correctas en un conjunto de sondas de opción múltiple con el modo de razonamiento desactivado. Incluye además un codificador de visión opcional de 0,86 GiB para entrada de imágenes y fotogramas de vídeo.

Su relevancia radica en que ofrece inferencia local de un modelo conversacional con soporte de tool calling y razonamiento configurable en hardware de consumo Apple, con una cuantización de 5 bits que mantiene una divergencia KL de 0,001830 nats por posición respecto al decodificador BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida LoopRes (atención + capas recurrentes DeltaNet), 64 capas físicas con 96 visitas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una simulación de 19.347 tokens, sin confirmar contexto máximo) |
| Tipos de cuantizacion | 5 bits (402 matrices empaquetadas, grupos afines de 64); el repo incluye variantes de 3, 4, 6 y 8 bits en la colección del autor |
| Idiomas soportados | no disponible (las pruebas locales incluyen traducción español y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería mlx, mlx-lm) |

## Arquitectura y entrenamiento

El modelo base `sabicap/sabi-noema-1.5` utiliza una arquitectura LoopRes que combina atención con capas recurrentes DeltaNet. El decodificador consta de 64 capas físicas que se visitan 96 veces en dos pasadas: una pasada inicial y una segunda pasada aprendida sobre las capas 16 a 47. Cada visita mantiene estados de atención y recurrentes independientes. Las proyecciones de decaimiento y actualización de DeltaNet permanecen sin cuantizar, y las 23 matrices de enrutador se promovieron a FP32 desde el adaptador fijado.

La cuantización 5-bit aplica grupos afines de 64 sobre 402 matrices empaquetadas, con conversión de los layouts de convolución y aplicación de offsets RMSNorm en FP32. El port incluye código personalizado (`noema.py`) que implementa el bucle de dos pasadas; cargar el modelo como un Qwen estándar omitiría la segunda pasada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento configurable mediante `reasoning_effort` con niveles `xhigh` (por defecto), `high`, `medium` y `low`, además de la opción de desactivar el pensamiento (`enable_thinking=False`).
- Tool calling y function calling con llamadas estructuradas del asistente y argumentos en forma de diccionario; los resultados se envían como mensajes `tool`.
- Razonamiento multi-paso y recuperación de estado en conversaciones con herramientas (las pruebas incluyen una simulación de seis turnos con 14 llamadas a herramientas).
- Capacidades multilingües parciales: las pruebas locales verifican traducción español y chino.
- Visión opcional mediante un codificador separado de 0,86 GiB para imágenes y fotogramas de vídeo, con decodificación voraz y pensamiento desactivado en esa ruta.
- Aritmética y razonamiento de intervalos en modo de bajo esfuerzo.

## Casos de uso

- Asistente local de programación en Mac: el modelo puede generar y editar código Python en ejercicios de dos ediciones, con soporte de tool calling para validar cambios en ficheros temporales, aprovechando que cabe en 36 GiB de memoria unificada.
- Automatización de agentes con herramientas: la simulación de 19.347 tokens y 14 llamadas a herramientas demuestra que puede mantener el estado de una conversación larga con llamadas estructuradas y recuperar identificadores de turnos anteriores.
- Atención al cliente multi-turno en local: la plantilla de chat y los niveles de razonamiento permiten ajustar el coste computacional por consulta, usando `low` para respuestas rápidas y `xhigh` para casos complejos.
- Procesamiento de documentos con imágenes: el codificador de visión opcional permite describir fotografías o analizar fotogramas de vídeo con un muestreo configurable (por ejemplo, 2 fps) para tareas de inspección visual.
- Traducción y asistencia multilingüe: las pruebas verifican traducción español-chino, lo que permite usarlo en flujos de traducción técnica con revisión humana.
- Prototipado de pipelines de CI/CD: la integración con `mlx_lm` y el formato safetensors facilitan ejecutar comprobaciones de generación de código o validación de JSON en entornos Apple antes de desplegar en producción.
- Investigación sobre arquitecturas recurrentes: el código `noema.py` y las variantes de cuantización de 3 a 8 bits permiten estudiar el impacto de la segunda pasada LoopRes y de la precisión en la divergencia KL.

## Benchmarks y rendimiento

Resultados locales publicados por el autor en un M5 Max con 36 GiB de memoria unificada:

| Build | GiB | Bits/peso | Short KL ↓ | Tool KL ↓ | Coincidencias top-1 en herramientas | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La referencia BF16 obtuvo 20/24 en las sondas de opción múltiple. La KL mide la divergencia media sobre el vocabulario completo en nats por posición muestreada, evaluada sobre 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversación de herramientas de 16.522 tokens. La velocidad de decodificación se midió en un ejercicio Python de dos ediciones, excluyendo el procesamiento de prompt y la carga del modelo. El autor advierte que estas comprobaciones limitadas no establecen el rendimiento en los benchmarks oficiales del modelo base ni en toda la longitud de contexto configurada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,30 GiB de pesos del decodificador en 5 bits; pico medido de 20,51 GiB en MLX durante una simulación de herramientas. El codificador de visión añade 0,86 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada, probado en un M5 Max con 36 GiB; el autor lo describe como punto de partida para un Mac de 36 GiB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 36 GiB de memoria unificada recomendados; no se proporcionan datos para GPUs NVIDIA.
- Opciones de despliegue: `mlx_lm.generate` y la API Python de `mlx_lm` (versiones probadas: mlx 0.32.5, mlx-lm 0.32.2, transformers 5.27.1, Python 3.12). Para visión, `run_vision.py` con torch 2.16.0, torchvision 0.29.2 y pillow 13.0.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,4 tokens/s en decodificación para el build 5-bit en un M5 Max de 36 GiB (ejercicio Python de dos ediciones); 11,9 tokens/s en la simulación de herramientas de 19.347 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema 1.5 MLX 5-bit | no disponible | no disponible | 21/24 sondas; KL 0,001830; 12,4 tok/s | Apache 2.0 | Hugging Face, solo MLX/Apple Silicon |
| Sabi-Noema 1.5 (base BF16) | no disponible | no disponible | 20/24 sondas (referencia) | Apache 2.0 | Hugging Face (`sabicap/sabi-noema-1.5`) |
| Variantes 3-bit a 8-bit del mismo port | no disponible | no disponible | 19-21/24 sondas; KL de 0,020368 a 0,000212 | Apache 2.0 | Colección Apple Silicon de VisualInference |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo requiere `trust_remote_code=True` y revisar `noema.py` antes de habilitar código personalizado; cargarlo como un Qwen estándar omite la segunda pasada aprendida de las capas 16 a 47 y degrada el comportamiento.
- Las pruebas publicadas son limitadas (24 sondas de opción múltiple, trazas fijas y ejercicios cortos) y no establecen el rendimiento en benchmarks oficiales ni en toda la longitud de contexto configurada.
- El build 5-bit falló una pregunta de ordenamiento que la referencia BF16 respondió correctamente; el 6-bit y el 8-bit también fallaron esa pregunta.
- Con el pensamiento desactivado, los builds 3-bit Mixed y Agent Mixed devolvieron rangos como objetos donde el comprobador estricto esperaba pares.
- La ruta de visión usa decodificación voraz con pensamiento desactivado y requiere fotogramas de dimensiones iguales en orden cronológico; la generación de texto estándar de MLX-LM usa solo el decodificador.
- La plantilla de chat original usa por defecto `xhigh` de razonamiento, lo que incrementa el coste computacional si no se ajusta.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación medido ni idiomas soportados oficialmente.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de código personalizado y de la librería MLX limita el despliegue a entornos Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-5bit
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revisión fijada del modelo base: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Colección Apple Silicon: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Código del bucle LoopRes: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-5bit/blob/main/noema.py
- Runner de visión: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-5bit/blob/main/run_vision.py
- Directorio del codificador de visión: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-5bit/tree/main/vision
