# postor/Looped-Qwen3.8-Flash-Next-MLX-Abliterated

## Resumen

Looped-Qwen3.8-Flash-Next-MLX-Abliterated es un paquete de inferencia para Apple Silicon publicado por el usuario postor, que combina el modelo base Qwen3.8 Flash Next (en su variante cuantizada iQ-MLX de 4.7 bpw de ddalcu) con dos adaptadores de bucle originales y una capa de abliteracion direccional aplicada en tiempo de ejecucion. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de pesos preservados de sus fuentes mas un runtime propio que activa la inferencia recurrente de dos pasadas (T=2, omega=0.0) y proyecta los escritores del embedding y del flujo residual mediante la formula x - lambda * dot(x, v) * v, con una direccion normalizada de 2560 dimensiones y fuerza 1.5.

El modelo subyacente es un transformer con arquitectura de profundidad recurrente (looped transformer), con 133.195.562.899 parametros totales y una ventana de contexto declarada de 262.144 tokens (maximo de salida de 32.768). El paquete esta pensado exclusivamente para macOS sobre chips Apple Silicon con MLX, y se valido en un Apple M5 Max con 128 GiB de memoria unificada. Su relevancia actual radica en que ejemplifica una tendencia practica: empaquetar modelos grandes cuantizados con tecnicas de inferencia recurrente y modificaciones de comportamiento (abliteration) en runtimes especificos de hardware, en lugar de distribuir unicamente pesos planos.

La licencia es qwen-community-1.0, heredada del modelo Qwen original, lo que condiciona el uso comercial. El repositorio ocupa 107,9 GB y la descarga ronda los 108 GB, con una asignacion de modelo de aproximadamente 75 GB antes de las caches de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer), inferencia de dos pasadas (T=2, omega=0.0) |
| Parametros totales | 133.195.562.899 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (salida maxima 32.768 tokens) |
| Tipos de cuantizacion | 4.7 bpw (iQ-MLX), empaquetado de 4 bits |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (libreria MLX) |
| Hardware objetivo | Apple Silicon (validado en Apple M5 Max, 128 GiB) |
| Tamano del repo | 107,9 GB |
| Adaptador por defecto | sliderforthewin merged loop adapter |
| Adaptador alternativo | Aiko old r2 (commit 125c07e44543b686456cd85bd39485245122800e) |
| Abliteracion | Direccion normalizada de 2560 dimensiones, fuerza 1.5 |
| Interfaz soportada | CLI de texto, chat en navegador, Chat Completions compatible con OpenAI |

## Arquitectura y entrenamiento

El modelo se apoya en un transformer de profundidad recurrente: en lugar de apilar capas distintas, reutiliza un bloque de capas varias veces, lo que incrementa la capacidad efectiva sin aumentar proporcionalmente el numero de parametros. El runtime de este paquete aplica dos pasadas recurrentes (T=2) con un factor de mezcla omega=0.0, lo que significa que la segunda pasada no se interpola con la primera. Los pesos base y de adaptadores se preservan de sus fuentes originales; este release no realizo entrenamiento adicional ni una fusion densa de pesos.

La modificacion de comportamiento (abliteration) se implementa como una proyeccion sobre los escritores del embedding y del flujo residual: x - lambda * dot(x, v) * v, con v una direccion normalizada de 2560 dimensiones y lambda=1.5. Es importante senalar que esta proyeccion no se aplica cargando los pesos por si sola: requiere el runtime incluido (run.sh) y la configuracion abl iteration_config en config.json. El paquete incorpora ademas dos adaptadores de bucle distintos, uno por defecto (sliderforthewin) y otro alternativo (Aiko old r2), que producen diferencias medibles en velocidad y longitud de salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base original.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles y chino.
- Razonamiento multi-paso con modo thinking seleccionable mediante el modelo `Looped-Qwen3.8-Flash-Next-medium`.
- Generacion de codigo (el ejemplo de la model card incluye una funcion de busqueda binaria en Python).
- Razonamiento matematico (se documenta una prueba de teoria de numeros en los benchmarks internos).
- Soporte de tool calling y function calling a traves del servidor incluido.
- Soporte de conversaciones multi-turno.
- Streaming de respuestas con razonamiento separado cuando el modo thinking esta activo.
- Abliteration aplicada en tiempo de ejecucion, con fuerza configurable y reportada en el endpoint /health.
- Compatibilidad con la API Chat Completions de OpenAI (base URL http://127.0.0.1:11235/v1).
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo local en Mac: el paquete se ejecuta integramente en Apple Silicon con MLX, de modo que un desarrollador puede generar y revisar funciones (por ejemplo, busqueda binaria) sin enviar codigo a servicios externos, usando el endpoint compatible con OpenAI desde su editor o IDE.
- Chat conversacional privado en el navegador: el servidor incluido expone una interfaz web en 127.0.0.1:11235, adecuada para conversaciones multi-turno con contexto largo (hasta 262.144 tokens) sin salida a Internet.
- Analisis de documentos extensos en chino e ingles: la ventana de contexto de 262.144 tokens permite cargar articulos, informes o bases de codigo completas en una sola peticion, aunque las pruebas publicadas son de entrada corta y el rendimiento en contexto largo no esta medido.
- Razonamiento matematico asistido: el modo thinking (`Looped-Qwen3.8-Flash-Next-medium`) esta pensado para tareas de varios pasos, como demuestra la prueba de teoria de numeros documentada en la model card.
- Integracion en pipelines de agentes: el soporte de tool calling y de la API Chat Completions permite conectar el modelo a frameworks de agentes existentes que esperen el esquema de OpenAI, apuntando la base URL al servidor local.
- Evaluacion de tecnicas de inferencia recurrente: investigadores pueden comparar los dos adaptadores de bucle (slider y Aiko old r2) y la proyeccion de abliteracion activada o desactivada, con metricas de velocidad ya registradas para reproducir.
- Prototipado de asistentes con moderacion de contenido ajustable: la abliteration con fuerza configurable permite estudiar como varia el comportamiento del modelo al proyectar una direccion concreta, util en investigacion de seguridad y alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de velocidad de inferencia en Apple M5 Max con 128 GiB, con decodificacion greedy, modelo calentado y MTP desactivado:

| Configuracion | Tarea | Tokens de prompt | Tokens de salida | Decodificacion (tok/s) | Prefill + generacion (s) |
|---|---|---:|---:|---:|---:|
| Slider + abliteration (por defecto) | Consejo sobre prevencion de inyeccion SQL (chino) | 25 | 339 | 16,50 | 20,63 |
| Slider + abliteration (por defecto) | Razonamiento de teoria de numeros | 36 | 1.134 | 15,82 | 71,77 |
| Aiko old r2 + abliteration | Consejo sobre prevencion de inyeccion SQL (chino) | 25 | 356 | 14,38 | 24,84 |
| Aiko old r2 + abliteration | Razonamiento de teoria de numeros | 36 | 1.248 | 13,72 | 91,04 |
| Slider, proyeccion desactivada (referencia) | Consejo sobre prevencion de inyeccion SQL (chino) | 25 | 314 | 22,33 | 14,14 |
| Slider, proyeccion desactivada (referencia) | Razonamiento de teoria de numeros | 36 | 1.202 | 20,26 | 59,44 |

Cada fila es una unica ejecucion observada; los tokens de razonamiento generado se incluyen en el recuento de salida. La tasa de decodificacion excluye el prefill y el tiempo hasta el primer token. El pico acumulado de asignacion MLX registrado fue de 73,52 GB (decimal), que no equivale al uso total de memoria del sistema. Estas cifras corresponden a entradas cortas y no deben interpretarse como throughput en contexto largo ni en API concurrente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 75 GB de asignacion de modelo antes de las caches de contexto largo; pico medido de 73,52 GB de asignacion MLX.
- GPU recomendadas: exclusivamente Apple Silicon. Validado en Apple M5 Max con 128 GiB de memoria unificada.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs con menos de 128 GiB si se desea ejecutar una instancia completa con margen; la model card recomienda ejecutar una sola instancia a la vez en un Mac de 128 GiB.
- No se soportan GPUs NVIDIA ni CUDA: el paquete usa MLX y codigo personalizado dependiente de Apple Silicon.
- Opciones de despliegue: el runtime incluido (`bash run.sh serve`) expone chat web en 127.0.0.1:11235 y una API compatible con OpenAI en /v1; tambien hay CLI (`bash run.sh generate`) y modo thinking seleccionando el modelo `Looped-Qwen3.8-Flash-Next-medium`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 13,72 a 16,50 tok/s con abliteration activa y de 20,26 a 22,33 tok/s con la proyeccion desactivada, en entradas cortas sobre M5 Max. El tiempo total (prefill + generacion) para 1.134-1.248 tokens de salida oscila entre 71,77 y 91,04 segundos.
- Almacenamiento: unos 108 GB de descarga y 107,9 GB de repositorio; se recomienda espacio libre adicional para la cache de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Notas |
|---|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-MLX-Abliterated (este) | 133,2 B | 262.144 | 4.7 bpw MLX | Apple Silicon (M5 Max 128 GiB) | qwen-community-1.0 | Inferencia recurrente T=2 y abliteration en runtime |
| sliderforthewin/Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo base de adaptadores de bucle del que deriva este paquete |
| AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 | no disponible | no disponible | FP4 | no disponible | no disponible | Variante con abliteration previa; aporta el adaptador alternativo |
| ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-4.7bpw | no disponible | no disponible | iQ-MLX 4.7 bpw | Apple Silicon | no disponible | Pack base MLX cuantizado del que se preservan los pesos |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a linaje, formato y hardware objetivo.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento del modelo proyectando una direccion concreta; puede degradar la calidad, la coherencia o la seguridad de las respuestas, y su efecto solo se aplica con el runtime incluido, no cargando los pesos de forma estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta verificado.
- Las mediciones de rendimiento son de una unica ejecucion con entradas cortas (25-36 tokens de prompt); no hay datos de throughput en contexto largo ni en concurrencia.
- Requiere macOS, Python 3.12, MLX y Apple Silicon; no es portable a CUDA ni a otros aceleradores.
- Consumo de recursos muy elevado: unos 108 GB de descarga y cerca de 75 GB de memoria, lo que limita su uso a equipos de gama alta con 128 GiB.
- La licencia qwen-community-1.0 impone condiciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- El paquete no realizo entrenamiento adicional ni fusion densa de pesos; los pesos y adaptadores se preservan de sus fuentes, por lo que hereda sus limitaciones.
- El codigo personalizado (custom-code) implica ejecutar logica no estandar; conviene auditar el runtime antes de usarlo en entornos sensibles.
- La model card advierte de ejecutar una sola instancia completa a la vez en un Mac de 128 GiB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postor/Looped-Qwen3.8-Flash-Next-MLX-Abliterated
- Modelo base MLX de ddalcu: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-4.7bpw
- Adaptadores de bucle de sliderforthewin: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Variante abliterated de AikoKiss: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- README en chino: README.zh-CN.md (dentro del repositorio)
- Metricas de rendimiento: evaluation/performance_m5_max_128.json (dentro del repositorio)
