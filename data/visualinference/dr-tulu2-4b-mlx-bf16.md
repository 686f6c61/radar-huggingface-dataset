# VisualInference/DR-Tulu2-4B-MLX-bf16

## Resumen

DR-Tulu2-4B-MLX-bf16 es la conversion a formato MLX (Apple silicon) de los pesos bf16 sin cuantizar de DR-Tulu2-4B, un agente de investigacion profunda (deep research) de 4.200 millones de parametros desarrollado por el Allen Institute for AI (Ai2). El modelo original se entrena mediante aprendizaje por refuerzo a partir de Qwen3.5-4B y esta disenado para responder preguntas encadenando multiples turnos de busqueda, lectura de paginas web y razonamiento, en lugar de contestar de memoria. Esta version la publica el usuario VisualInference y no altera los pesos de Ai2: solo los convierte al formato que carga `mlx-lm`, lo que permite ejecutarlo de forma nativa en Macs con Apple silicon.

La relevancia de esta ficha es doble. Por un lado, documenta un agente de investigacion abierto y de tamano contenido (4B) con licencia Apache 2.0, lo que facilita su uso comercial y su experimentacion en local. Por otro, la conversion a MLX hace viable ejecutar un agente con modo de razonamiento largo en hardware de consumo Apple (a partir de 16 GB de memoria unificada), algo poco habitual en modelos de este tipo.

El repositorio incluye unicamente los pesos en bf16 (7,83 GiB) y conserva el chat template, el tokenizer y la configuracion de generacion originales de Ai2. La torre de vision de Qwen3.5 que arrastra el checkpoint no se incluye porque el modelo es solo de texto y `mlx-lm` no la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B), ajustada con RL para uso como agente |
| Parametros totales | 4.205.749.760 (4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; builds 4bit, 6bit y 8bit en repos hermanos del mismo autor |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`), bf16; 7,83 GiB de pesos, repo de 8,4 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer decoder-only de 4,2B parametros. Ai2 lo convierte en un agente de deep research mediante aprendizaje por refuerzo: el modelo aprende a emitir llamadas a herramientas de busqueda y lectura web, interpretar los resultados y encadenar varios turnos hasta construir una respuesta. No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del algoritmo de RL en la informacion proporcionada.

Esta conversion no modifica la arquitectura ni el entrenamiento: aplica `mlx_lm.convert --dtype bfloat16` sobre los pesos de Ai2 (revision upstream `bde87918a225`) y conserva intactos chat template, tokenizer y generation config. El checkpoint original incluye una torre de vision de Qwen3.5 que Ai2 no utiliza y que `mlx-lm` no carga, por lo que se ha eliminado. El modelo tiene el modo de razonamiento (thinking) activado por defecto y genera cadenas de pensamiento largas antes de responder.

## Capacidades

- Generacion de texto conversacional con chat template compatible con el formato de Qwen.
- Razonamiento multi-turno con modo thinking activado por defecto (cadenas de hasta casi 5.000 tokens en las pruebas del autor).
- Uso como agente de deep research: busqueda web, lectura de paginas y sintesis de informacion a lo largo de varios turnos, mediante el bucle de agente de Ai2 (`allenai/dr-tulu2`).
- Generacion de codigo basica (validada con una funcion de fusion de intervalos solapados).
- Aritmetica y problemas verbales sencillos (validado con un problema de coste de lapices).
- Traduccion a otros idiomas pese a estar entrenado solo en ingles (validado a espanol y chino en las pruebas del autor).
- Soporte de tool calling a traves del bucle de agente de Ai2; el autor no ha publicado aun comprobaciones especificas de llamadas a herramientas.
- Capacidades multilingues limitadas: el modelo esta pensado para ingles.

## Casos de uso

- Investigacion web automatizada: el modelo encadena busquedas, abre paginas y sintetiza respuestas citando lo leido, que es exactamente la tarea para la que fue entrenado con RL.
- Asistente de documentacion tecnica: dado un tema, busca en la web o en un corpus indexado, lee las fuentes y redacta un resumen estructurado en varios pasos.
- Prototipado de agentes en local: con `mlx-lm` y el bucle de Ai2 se puede montar un agente completo en un Mac sin GPU dedicada, util para experimentar con disenos de herramientas y prompts.
- Verificacion de hechos y respuestas aumentadas: el modelo consulta fuentes externas antes de responder, lo que reduce la dependencia de conocimiento parametrico y mitiga alucinaciones en dominios cambiantes.
- Analisis de articulos o informes largos: se le pasan URLs o texto y el modelo razona por turnos para extraer conclusiones, comparar fuentes o detectar contradicciones.
- Generacion de codigo asistida en entornos Apple: tareas acotadas como escribir funciones, scripts de automatizacion o tests, ejecutables en un MacBook con 16 GB o mas.
- Traduccion puntual de contenido ingles a espanol u otros idiomas: las pruebas del autor muestran resultados correctos, aunque no es su funcion principal.
- Servidor compatible con OpenAI en local: `mlx_lm.server` expone el modelo en `127.0.0.1:8080` para integrarlo en aplicaciones existentes que hablen la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la perdida en held-out frente al original, los conjuntos de tareas y las comprobaciones de tool calling estan pendientes.

Lo que si se ha medido es el rendimiento de inferencia en Apple silicon (decodificacion greedy, mlx 0.32.5, pregunta de 23 tokens con thinking desactivado y limite de 256 tokens):

| Build | Pesos | Bits por peso | Velocidad de decodificacion | Memoria pico | Equipo |
|---|---|---|---|---|---|
| Original (bf16, cargado tal cual) | 8,4 GiB | 16 | 28 tok/s | 8,0 GiB | Mac mini M4 Pro, 48 GB |
| 4bit | 2,24 GiB | 4,50 | 89 tok/s | 2,5 GiB | Mac mini M4 Pro, 48 GB |
| 6bit | 3,18 GiB | 6,50 | 92 tok/s | 3,4 GiB | MacBook Pro M5 Max, 36 GB |
| 8bit | 4,19 GiB | 8,50 | 51 tok/s | 4,4 GiB | Mac mini M4 Pro, 48 GB |
| bf16 (este repo) | 7,83 GiB | 16 | 46 tok/s | 8,1 GiB | MacBook Pro M5 Max, 36 GB |

El autor advierte que las filas de Mac mini y MacBook Pro no son comparables entre si porque se midieron en maquinas distintas, y que parte de las pruebas del portatil compartieron GPU con otro proceso, por lo que sus velocidades pueden estar ligeramente infravaloradas. En las pruebas de validacion, con thinking activado, el modelo genero 707, 1.788 y 4.795 tokens en tres prompts cortos.

## Requisitos de hardware

- Memoria: los pesos bf16 ocupan 7,83 GiB y el pico medido es de 8,1 GiB; se recomienda un Mac con 16 GB de memoria unificada o mas.
- Hardware: Apple silicon exclusivamente (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra). No funciona en GPU NVIDIA ni en CPU x86 con este formato.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 16 GB o mas; para mayor holgura, 24-32 GB permiten contextos mas largos y margen para el bucle de agente.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate`, API Python `load`/`generate` y servidor compatible con OpenAI via `mlx_lm.server`).
- Throughput medido: 46 tok/s en MacBook Pro M5 Max (36 GB) con bf16; 28 tok/s en Mac mini M4 Pro con los pesos originales cargados tal cual.
- Si la memoria es limitada, los builds 4bit (2,24 GiB) y 6bit (3,18 GiB) del mismo autor ofrecen velocidades superiores (89 y 92 tok/s respectivamente) con menor huella.
- Al activar thinking por defecto, conviene reservar al menos 4.096 tokens de salida por turno (6.000 para seguridad) o desactivarlo con `--chat-template-config '{"enable_thinking": false}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-MLX-bf16 (este) | 4,2B | no disponible | Agente de deep research, solo texto, formato MLX | Apache 2.0 | Hugging Face, `mlx-lm` |
| DR-Tulu2-4B (original de Ai2) | 4,2B | no disponible | Agente de deep research, solo texto, safetensors | Apache 2.0 | Hugging Face |
| DR-Tulu2-4B-MLX-4bit / 6bit / 8bit | 4,2B | no disponible | Mismas capacidades, cuantizado para MLX | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo base) | 4,2B | no disponible | LLM generalista con torre de vision | no disponible en la informacion | Hugging Face |

La comparativa con otros agentes de deep research abiertos de tamano similar no esta disponible en la informacion proporcionada. Frente al original de Ai2, este repo solo cambia el formato (MLX) y elimina la torre de vision no utilizada; frente a los builds cuantizados del mismo autor, la diferencia es memoria y velocidad.

## Limitaciones y advertencias

- El modelo esta pensado para usarse como agente de deep research con herramientas de busqueda; no es fiable para programacion abierta ni para responder solo con su conocimiento parametrico, segun las notas de Ai2.
- Solo ingles: el entrenamiento y el soporte declarado son en ingles, aunque en pruebas puntuales traduzca correctamente a espanol y chino.
- Riesgo de alucinacion: al ser un modelo pequeno y orientado a consultar fuentes, fuera del bucle de agente puede inventar datos; conviene mantener las herramientas de busqueda en produccion.
- El modo thinking esta activado por defecto y puede razonar mas de 4.000 tokens en prompts simples; sin limite de salida se disparan latencia y coste.
- No se han publicado benchmarks ni comprobaciones de tool calling; el rendimiento en tareas estandar es desconocido.
- Validacion limitada a una sola maquina (MacBook Pro M5 Max, 36 GB) y a tres prompts fijos; no hay datos de memoria pico con prompts largos.
- Exclusivo para Apple silicon: no se puede desplegar en servidores NVIDIA con este formato; para ello habria que usar los pesos originales de Ai2.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 publica unas Responsible Use Guidelines que conviene revisar antes de desplegar en produccion.
- Esta conversion no aporta garantias adicionales sobre el modelo original: cualquier sesgo o fallo de DR-Tulu2-4B se hereda intacto.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-bf16
- Modelo original de Ai2: https://huggingface.co/allenai/DR-Tulu2-4B
- Build 4bit: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-4bit
- Build 6bit: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-6bit
- Build 8bit: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-8bit
- Codigo del bucle de agente de Ai2: https://github.com/allenai/dr-tulu2
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
