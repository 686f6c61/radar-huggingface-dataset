# udgamlabs/alder-1.6b-mlx-4bit

## Resumen

Alder-1.6B es un modelo de lenguaje de 1.590.731.520 parametros (aproximadamente 1,59B) entrenado desde cero por Udgam Labs, laboratorio fundado por Jitesh K Prasad. Esta ficha corresponde concretamente a su cuantizacion nativa en 4 bits para MLX (`4.50 bpw`, 854 MB), pensada para inferencia en Apple Silicon. El modelo emplea la arquitectura estandar de Qwen3 (`Qwen3ForCausalLM`) con una ventana de contexto nativa de 32.768 tokens y `rope_theta = 2.000.000`.

El interes del modelo reside en su caracter abierto de principio a fin: el autor publica los 41 checkpoints (33 de preentrenamiento y 8 de postentrenamiento), el codigo de entrenamiento, el arnes de evaluacion y el desglose de gasto. Ademas, la model card documenta de forma inusualmente honesta los fallos y limitaciones del modelo, incluyendo un rendimiento bajo en GSM8K (3,34%) y una caida de 3,61 puntos en BoolQ respecto al modelo base.

Esta variante 4-bit esta pensada para desarrolladores que quieran ejecutar un modelo conversacional pequeno en Macs con chip Apple Silicon sin renunciar a la plantilla de chat integrada (`chat_template.jinja`) ni al soporte de tool calling. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura Qwen3 (`Qwen3ForCausalLM`) |
| Parametros totales | 1.590.731.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (`rope_theta = 2.000.000`) |
| Tipos de cuantizacion | 4-bit MLX nativo (`4.50 bpw`, 854 MB); existe variante 8-bit MLX (1,6 GB) y suite GGUF (`F16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q3_K_M`) en el repo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en el repo `alder-1.6b-GGUF` |
| Tamano del repo | 0,9 GB |
| Modelo base | `udgamlabs/alder-1.6b` (bf16, 3,0 GB) |
| Libreria de inferencia | `mlx-lm` |
| Fecha de creacion | 2026-11-28 |
| Descargas | 67 |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3 estandar, un transformer decoder-only con atencion causal, sin innovaciones estructurales propias segun la informacion disponible. La ventana de contexto nativa es de 32.768 tokens con `rope_theta = 2.000.000`, lo que permite extrapolar posiciones mas alla del rango visto en entrenamiento. El tokenizador y la plantilla de chat (`chat_template.jinja`) van embebidos en el repositorio.

El entrenamiento se realizo desde cero en dos fases. La fase de preentrenamiento consumio 25,4B tokens y produjo el checkpoint `step_012100` (modelo base con contexto de 2K y `0.6720 bpb` en el panel de evaluacion). La fase de postentrenamiento incluye SFT con contexto de 32K y un ciclo de RL de 400 pasos sobre tareas verificables. La model card menciona que el modelo final incorpora un modo de razonamiento controlable mediante etiquetas think, que puede desactivarse en la generacion (`enable_thinking=False` en la API de `mlx-lm`). No se detalla en la informacion proporcionada la composicion exacta del dataset ni si se emplearon tecnicas como DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat integrada.
- Modo de razonamiento controlable mediante etiquetas think (activado o desactivado en la generacion).
- Tool calling con formato propio: lee las herramientas del mensaje de sistema (bloque `Tools:` con un objeto JSON por linea) y responde con marcadores `<|tool_call|>` y `</tool_call>`. Requiere conservar los tokens especiales al decodificar. Precisión medida del 95,7% en JSON exacto, con 0% de llamadas malformadas.
- Declinacion honesta: capacidad entrenada para rechazar peticiones sin respuesta o sin herramienta adecuada (59,1% de acierto en items sin respuesta; 86,6% en declinacion de herramienta).
- QA anclado a pasajes: 86,0% de acierto en preguntas con pasaje de contexto y 93,0% en declinacion cuando falta el dato.
- Aritmetica asistida por calculadora: 73,0% de acierto usando la herramienta `calc`.
- Recuperacion en contexto largo (single-needle): 84,0% de media entre 4K y 32K tokens.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 854 MB y se ejecuta con `mlx-lm` en Apple Silicon, lo que permite desplegar un chatbot privado sin conexion a internet ni GPU dedicada, con contexto suficiente para conversaciones largas.
- Servidor compatible con OpenAI en local: `python -m mlx_lm server` expone una API compatible con el esquema de OpenAI en el puerto indicado, util para prototipar integraciones que luego migraran a un modelo mayor.
- Agente con tool calling en pipelines de automatizacion: el formato de herramientas en el mensaje de sistema y la alta tasa de JSON valido (95,7%) lo hacen adecuado para orquestar llamadas a funciones sencillas en scripts de automatizacion domestica o prototipos.
- Extraccion de respuestas sobre documentos: con 93,0% de declinacion cuando falta el dato y 86,0% de acierto en QA anclado, puede usarse para responder preguntas sobre pasajes cortos en aplicaciones de lectura asistida.
- Filtrado y clasificacion de consultas con rechazo: la capacidad de declinar honestamente (59,1%) resulta util en sistemas de triaje donde el modelo debe indicar cuando no puede responder en lugar de alucinar.
- Educacion y experimentacion: al publicarse los 41 checkpoints, el codigo de entrenamiento y el arnes de evaluacion, sirve como material didactico para estudiar el ciclo completo de entrenamiento de un LLM desde cero.
- Prototipado de interfaces de chat en navegador: existe un runner WebAssembly en la pagina del modelo que permite probarlo sin instalacion, util para demos y validacion temprana.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base (`step_012100`) con el modelo final:

| Benchmark | Metrica | Base | Final | Delta |
|---|---|---:|---:|---:|
| ARC-Easy (0-shot, n=2.376) | acc / acc_norm | 65,15% / 58,16% | 65,15% / 60,40% | +2,24 pp (norm) |
| ARC-Challenge (0-shot, n=1.172) | acc_norm | 33,28% | 35,58% | +2,30 pp |
| HellaSwag (0-shot, n=10.042) | acc_norm | 51,46% | 51,53% | +0,07 pp |
| WinoGrande (0-shot xl, n=1.267) | acc | 56,75% | 56,99% | +0,24 pp |
| MMLU (5-shot, n=14.042) | acc | 24,34% | 26,38% | +2,04 pp |
| BoolQ (0-shot, n=3.270) | acc | 62,63% | 59,02% | -3,61 pp |
| GSM8K test (0-shot think, sin herramienta, n=1.319) | exact numeric | no disponible | 3,34% (96,5% cierran el bloque think) | no disponible |

Suite de habilidades verificables (904 items retenidos):

| Habilidad | Tras SFT 32K | Tras RL (400 pasos) | Final |
|---|---:|---:|---:|
| Recompensa media RL | +0,085 | +0,389 | +0,389 |
| Declinacion honesta (items sin respuesta) | 30,2% | 48,1% | 59,1% |
| Tool calling (JSON exacto) | 93,5% | 96,8% | 95,7% (0% malformado) |
| Declinacion de herramienta | 78,4% | 87,6% | 86,6% |
| QA anclado a pasaje | 53,0% | 97,0% | 86,0% |
| Declinacion de pasaje (falta el dato) | 42,0% | 96,0% | 93,0% |
| Aritmetica con calculadora (`calc`) | 59,0% | 87,0% | 73,0% |
| Declinacion aritmetica (`calc_missing`) | 0,0% | 7,0% | 50,0% |

Recuperacion single-needle en contexto largo (modo chat, 5 profundidades): 4K: 80%, 8K: 100%, 16K: 60%, 24K: 100%, 32K: 80% (media del 84,0% entre 4K y 32K).

La model card indica que existe una comparativa contra modelos abiertos de 1,1B a 1,9B, pero los datos de los pares se marcan como externos y no se reproducen completos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 854 MB para los pesos 4-bit; pico de 1,79 GB de RAM en la variante 8-bit segun la model card (la variante 4-bit no publica pico, pero sera inferior).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; en el ecosistema NVIDIA habria que recurrir a los GGUF del repo base con llama.cpp u Ollama.
- Opciones de despliegue: `mlx-lm` (CLI, servidor compatible con OpenAI y API Python), GGUF con llama.cpp/Ollama (repo `alder-1.6b-GGUF`), y runner WebAssembly en navegador.
- Throughput: la variante 8-bit alcanza 85,8 tok/s en Apple Silicon segun la model card; la 4-bit no publica cifra explicita, aunque por tamano deberia ser igual o superior.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

La model card menciona una comparativa contra modelos abiertos de 1,1B a 1,9B, pero los datos de los pares se marcan como externos y no se detallan en la informacion proporcionada. Se ofrece una comparacion con las variantes del propio modelo y con alternativas de tamano similar cuando los datos estan disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Alder-1.6B (MLX 4-bit) | 1,59B | 32.768 | Apache-2.0 | safetensors MLX | Esta ficha; 854 MB |
| Alder-1.6B (MLX 8-bit) | 1,59B | 32.768 | Apache-2.0 | safetensors MLX | 1,6 GB, 85,8 tok/s |
| Alder-1.6B (bf16) | 1,59B | 32.768 | Apache-2.0 | safetensors | 3,0 GB, referencia completa |
| Alder-1.6B-Base | 1,59B | 2.048 | Apache-2.0 | safetensors | `step_012100`, 25,4B tokens |
| Alternativas de 1,1B-1,9B | no disponible | no disponible | no disponible | no disponible | Datos externos no reproducidos en la informacion disponible |

## Limitaciones y advertencias

- Rendimiento bajo en matematicas: GSM8K exacto del 3,34% sin herramienta; no es adecuado para tareas aritmeticas sin asistencia de calculadora.
- MMLU limitado: 26,38% en 5-shot, muy por debajo de modelos de su tamano entrenados con datasets mas amplios.
- Regresion en BoolQ: pierde 3,61 puntos respecto al modelo base, lo que sugiere que el postentrenamiento degrada cierta comprension de si/no.
- Solo ingles: la metadata declara unicamente `en`; no hay soporte multilingue verificado.
- Contexto largo irregular: la recuperacion single-needle cae al 60% a 16K y al 80% a 32K, por lo que no es fiable para tareas de recuperacion densa en ventanas muy largas.
- Tool calling con formato propietario: las herramientas deben ir en el mensaje de sistema con el bloque `Tools:`, no en el campo `tools` de la API; requiere conservar tokens especiales al decodificar o los marcadores se pierden.
- Riesgo de alucinacion: aunque entrena la declinacion honesta (59,1%), sigue respondiendo erroneamente en el 40,9% de los items sin respuesta.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo de nicho: 67 descargas y 0 likes en el momento de la ficha; ecosistema y soporte comunitario muy limitados.
- Entrenado desde cero con 25,4B tokens: el volumen de datos es reducido frente a modelos comparables, lo que explica parte de las limitaciones en conocimiento general.

## Enlaces

- Modelo en Hugging Face (esta variante): https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Modelo base bf16: https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base preentrenado: https://huggingface.co/udgamlabs/alder-1.6b-base
- Variante MLX 8-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- Suite GGUF: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- Checkpoints: https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Repositorio de codigo: https://github.com/udgamlabs/alder
- Pagina del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe tecnico: https://udgamlabs.com/research/alder
- Blog en lenguaje llano: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Web del autor: https://udgamlabs.com
- Web del fundador: https://jiteshkprasad.com
