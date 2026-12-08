# postor/Looped-Qwen3.8-Flash-Next-MLX-Abliterated

## Resumen
Looped-Qwen3.8-Flash-Next-MLX-Abliterated es un paquete de inferencia para Apple Silicon que combina un transformer recurrente de dos pasadas (recurrent-depth, T=2) con una ablación direccional aplicada en tiempo de ejecución sobre Qwen3.8 Flash Next. Lo publica el usuario postor como adaptación a MLX del trabajo previo de sliderforthewin y AikoKiss, partiendo del pack cuantizado a 4.7 bits por peso de ddalcu. No es un modelo entrenado desde cero: preserva los pesos base y de los adaptadores, y añade un runtime propio que activa el bucle y proyecta las escrituras de embedding y residual stream mediante `x - lambda * dot(x, v) * v`.

El interés práctico está en que empaqueta en un solo repositorio el modelo base cuantizado, dos adaptadores de bucle originales, la configuración de proyección fija y el servidor compatible con la API de Chat Completions de OpenAI, todo validado en un Mac con chip M5 Max y 128 GiB de memoria unificada. Con 133.195.562.899 parámetros reales en safetensors y un contexto declarado de 262.144 tokens (salida máxima de 32.768), está pensado para ejecución local en hardware Apple, no para despliegue en GPU NVIDIA.

La relevancia es doble: por un lado explora arquitecturas recurrentes en profundidad sobre un modelo Qwen de gran tamaño; por otro, incorpora ablación de rechazos como configuración de runtime, lo que permite ajustar la intensidad sin reentrenar. La licencia declarada es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped-transformer, recurrent-depth), T=2 pasadas, omega=0.0 |
| Parametros totales | 133.195.562.899 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens; salida máxima 32.768 tokens |
| Tipos de cuantizacion | 4.7 bits por peso (pack iQ-MLX del base); pesos en safetensors MLX |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (MLX), 100 shards; ngram_table.bin auxiliar |
| Libreria | mlx |
| Tamano del repo | 107,9 GB |
| Hardware validado | Apple M5 Max, 128 GiB memoria unificada |
| Memoria de modelo | ~75 GB antes de caches de contexto largo |

## Arquitectura y entrenamiento
El modelo se apoya en Qwen3.8 Flash Next y aplica un esquema de transformer con recurrencia en profundidad: el tronco de texto se ejecuta en dos pasadas (T=2) con un factor de mezcla omega=0.0, de modo que la segunda pasada reprocesa representaciones internas para refinar el cálculo. Sobre esa base se cargan dos adaptadores de bucle: el de sliderforthewin (por defecto, fusionado) y el antiguo r2 de AikoKiss fijado a la revisión `125c07e44543b686456cd85bd39485245122800e`. La carga estricta del tronco de texto implica 2.762 tensores repartidos en 100 shards.

No se ha realizado entrenamiento adicional ni fusión densa de pesos en esta release: el autor lo indica explícitamente. La ablación se implementa como proyección direccional normalizada de 2560 dimensiones con fuerza 1.5, aplicada en runtime mediante `x - lambda * dot(x, v) * v` sobre embedding y residual stream; la entrada `abliteration_config` de `config.json` solo tiene efecto con el runtime incluido, no con una carga de pesos convencional. La validación reportada incluye comprobación aritmética de la proyección en FP32, FP16 y BF16 contra una referencia NumPy independiente, y la carga de 863 tensores de adaptador con nombres, formas y dtypes coincidentes.

## Capacidades
- Generación de texto conversacional multi-turno con contexto largo declarado de 262.144 tokens.
- Modo thinking (razonamiento separado en streaming) seleccionable mediante el modelo `Looped-Qwen3.8-Flash-Next-medium` o el comando `/think`.
- Tool calling y function calling soportados por el servidor incluido, junto con mensajes multi-turno y completions de texto.
- Compatibilidad con la API de Chat Completions de OpenAI en `http://127.0.0.1:11235/v1`, con streaming, logprobs y listado de modelos.
- Interfaz de chat en navegador y CLI de terminal (`run.sh generate`, `run.sh chat`, `run.sh serve`).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Ajuste de la fuerza de ablación en tiempo de ejecución (`--abliteration-strength`) y del contexto (`--context`).

## Casos de uso
- Asistente local en Mac de gama alta: con 128 GiB de memoria unificada se puede servir una instancia completa y atender chat multi-turno con contexto largo sin salir del equipo, útil para equipos que no quieren enviar datos a la nube.
- Generación de código en flujos de desarrollo: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en editores o scripts que ya hablan ese protocolo, por ejemplo para autocompletar funciones o redactar tests.
- Análisis de documentos extensos: el contexto de 262.144 tokens y la prueba de recuperación de un marcador exacto en un prompt de 32.774 tokens lo hacen apto para resumir o consultar contratos, informes o bases de código de tamaño medio.
- Investigación en arquitecturas recurrentes: los dos adaptadores de bucle y el parámetro T permiten experimentar con profundidad recurrente sin reentrenar, comparando el adaptador slider frente al r2.
- Estudio de ablación y alineación: la proyección direccional configurable con fuerza ajustable sirve para analizar cómo varía el comportamiento de rechazo en función de lambda, con fines de investigación.
- Prototipado de agentes: el servidor expone `/v1/models`, streaming y razonamiento separado, lo que facilita construir bucles de agente multi-paso en local antes de migrar a infraestructura mayor.
- Evaluación comparativa de cuantizaciones: al conservar el pack iQ-MLX de 4.7 bpw, permite medir calidad frente al base sin cuantizar en el mismo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge comprobaciones de ingeniería locales: aritmética de proyección verificada en FP32, FP16 y BF16; carga de 863 tensores de adaptador; carga estricta de 2.762 tensores del tronco desde 100 shards; seis pruebas de regresión del runtime, incluidas prefill por chunks y contabilidad de caché; pruebas de la API HTTP (streaming UTF-8, thinking, multi-turno, logprobs); y recuperación de un marcador exacto en un prompt de 32.774 tokens. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM/memoria: aproximadamente 75 GB de asignación de modelo antes de caches de contexto largo; descarga de unos 108 GB, con espacio adicional para la caché de Hugging Face.
- GPU: validado en Apple M5 Max con 128 GiB de memoria unificada. No se documenta soporte para A100, H100 ni RTX 4090, ya que el runtime es MLX y depende de Apple Silicon.
- GPU de consumo: no cabe en tarjetas consumer convencionales por el tamaño del pack; en Mac se recomienda una sola instancia a la vez en equipos de 128 GiB.
- Despliegue: runtime propio basado en MLX con `run.sh` (modos serve, generate y chat), servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entorno: Python 3.12 en macOS con GPU Apple Silicon y las versiones de `requirements.txt`; se puede reutilizar un pack base ddalcu ya descargado mediante `LOOPED_BASE_MODEL`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-MLX-Abliterated | 133,2 B | 262.144 | MLX safetensors 4.7 bpw | qwen-community-1.0 | Bucle T=2 y ablación en runtime; solo Apple Silicon |
| sliderforthewin/Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Origen del adaptador de bucle por defecto |
| AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 | no disponible | no disponible | FP4, abliterated | no disponible | Origen del adaptador r2 y referencia de ablación |
| ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-4.7bpw | no disponible | no disponible | MLX iQ 4.7 bpw | no disponible | Pack base cuantizado sin bucle ni ablación |

## Limitaciones y advertencias
- Solo inglés y chino según la model card; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La ablación direccional reduce rechazos por diseño, lo que puede aumentar la probabilidad de contenido dañino o inexacto; la fuerza por defecto es 1.5 y conviene revisarla antes de producción.
- Riesgo de alucinación propio de un modelo generativo de este tamaño; no hay evaluación publicada de fidelidad factual.
- El contexto declarado de 262.144 tokens no está respaldado por benchmarks de recuperación a esa longitud; la única prueba reportada usa 32.774 tokens.
- Dependencia estricta de Apple Silicon y MLX: no es desplegable en GPU NVIDIA ni en CPU convencional con este runtime.
- La licencia qwen-community-1.0 impone condiciones al uso comercial; hay que revisar el archivo LICENSE antes de integrarlo en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la release no incluye entrenamiento ni evaluación adicional, por lo que la validación es fundamentalmente de ingeniería.
- La configuración de ablación solo se aplica con el runtime incluido; cargar los pesos con otra herramienta no reproduce el comportamiento declarado.
- Uso de memoria elevado (~75 GB más caches): en equipos de 128 GiB se recomienda una sola instancia simultánea.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/postor/Looped-Qwen3.8-Flash-Next-MLX-Abliterated
- Modelo base cuantizado: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-4.7bpw
- Adaptador de bucle por defecto: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Adaptador r2 con ablación: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- README en chino: README.zh-CN.md (incluido en el repositorio)
- Servidor local de chat: http://127.0.0.1:11235 (tras ejecutar `bash run.sh serve`)
