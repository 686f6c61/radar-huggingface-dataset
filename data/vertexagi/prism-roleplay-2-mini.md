# VertexAGI/prism-roleplay-2-mini

## Resumen
Prism Roleplay 2 Mini es un ajuste fino de Qwen3-4B orientado a roleplay de personajes, desarrollado por VertexAGI y publicado bajo licencia Apache 2.0. El modelo esta pensado para ejecutarse en portatiles de gama baja y ofrece, de forma opcional, herramientas para generar pensamientos internos privados (`inner_thoughts`) y seguimiento de estado emocional (`track_state`) mediante tool calling. Se distribuye en formatos MLX (Apple Silicon) y GGUF (llama.cpp, Ollama, LM Studio), con cuantizaciones de 4, 5 y 8 bits.

El modelo fue entrenado mediante LoRA sobre `mlx-community/Qwen3-4B-4bit` con 4.304 pasos, usando el mismo conjunto de 4.304 filas que la version Small (8B) de la familia. Segun el autor, en una evaluacion ciega con juez automatico (76 pares, neutra en longitud), el Mini supera al Qwen3-4B sin ajustar por 51-8 con 17 empates, pero pierde frente a Prism Roleplay 2 Small por 9-39 con 28 empates. Su debilidad mas marcada frente al Small es la memoria conversacional.

Es relevante ahora porque cubre un nicho concreto: roleplay de personajes con trazas de emocion y pensamiento interno en maquinas modestas, con un peso de 2,50-4,28 GB segun cuantizacion y una velocidad medida de unos 24 tokens/s en escritura y 40 tokens/s en lectura de prompt sobre un Apple M4 (solo CPU, 4 hilos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste LoRA sobre Qwen3-4B |
| Parametros totales | 4B (segun model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de hasta 3.072 tokens) |
| Tipos de cuantizacion | MLX mixta (capas ajustadas 6-bit, resto 4-bit); GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B y aplica un ajuste LoRA con rango 16, escala 20, 16 capas, learning rate 2e-5 y 4.304 pasos con batch 1, sobre secuencias de hasta 3.072 tokens. La perdida se calcula solo sobre la respuesta final en las filas de chat. El build MLX es de precision mixta: las capas ajustadas por LoRA se cuantizan a 6 bits y el resto mantiene el 4-bit original; los ficheros GGUF se generan a partir del modelo fusionado.

El conjunto de entrenamiento consta de 4.304 filas compartidas con Prism Roleplay 2 Small. Incluye roleplay de escena unica (generado con NVIDIA Nemotron 3 Super, Ultra y Nano), chats multiturno e historiales acortados (casi todos con MiniMax M3.1 Flash y StepFun Step 5 Preview), respuestas de memoria a partir de situaciones de `jihyoung/ConversationChronicles` (CC BY 4.0), anotaciones de estado emocional (Step 5 Preview, GLM 5.3) y pensamientos internos (borradores de Kimi K3, GLM 5.3 y DeepSeek V4.1 Flash, reescritos con Meta Muse Glimmer 30B y Step 5 Preview). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades
- Generacion de texto conversacional con foco en roleplay de personajes y mantenimiento de personaje en escena.
- Tool calling opcional con dos herramientas: `inner_thoughts` (pensamientos internos no visibles en la respuesta) y `track_state` (seguimiento de estado emocional).
- Razonamiento en modo think: el modelo fue entrenado con ese modo activo y la model card advierte de no desactivarlo; la salida en bruto de MLX puede empezar con un bloque think vacio que conviene eliminar.
- Soporte de conversaciones multiturno con historiales acortados.
- Capacidad de memoria conversacional: el autor la senala como el area mas debil frente al modelo Small (1 victoria, 13 derrotas y 2 empates en modo neutro en longitud).
- Multilingue: solo ingles.

## Casos de uso
- Roleplay de personajes en portatiles modestos: el modelo cabe en 2,50 GB (Q4_K_M) o 2,89 GB (Q5_K_M) y se ejecuta en llama.cpp, Ollama o LM Studio, lo que permite desplegar un chatbot de personaje en equipos sin GPU dedicada.
- Simulacion de conversaciones con estado emocional: activando la herramienta `track_state` (9/12 llamadas correctas en Q4_K_M y 12/12 en Q5_K_M y Q8_0), el modelo registra emociones del personaje a lo largo del dialogo y las incorpora en respuestas posteriores.
- Ficcion interactiva con pensamiento interno: la herramienta `inner_thoughts` (12/12 llamadas en MLX, Q5_K_M y Q8_0) genera monologo interno del personaje que no se muestra al usuario final, util en juegos de rol por texto.
- Prototipado rapido de asistentes conversacionales en ingles: con una ventana de entrenamiento de hasta 3.072 tokens, sirve para validar flujos de personaje y formato de chat antes de migrar a un modelo mayor.
- Evaluacion de tecnicas de memoria en investigacion: al estar disponible junto a la version Small (8B) con datos de comparacion ciega, permite estudiar el efecto del tamano de modelo en roleplay coherente y memoria.
- Integracion en pipelines ligeros de generacion de dialogo: los GGUF Q5_K_M y Q8_0 responden de forma coherente con las herramientas y pueden exponerse via `llama-server --jinja` para servicios de chat de baja carga.

## Benchmarks y rendimiento
Resultados de evaluacion ciega del autor con juez unico (`nvidia/nemotron-3.5-super-vl-120b-a12b`, modo think activado), 76 pares de 38 prompts escritos a mano, dos muestras por prompt y doble orden de juicio; los conteos son victorias / derrotas / empates (Mini frente al rival):

| Rival | Estandar | Neutro en longitud |
|---|---|---|
| Qwen3-4B sin ajustar | 52 / 7 / 17 | 51 / 8 / 17 |
| Prism Roleplay 2 Small (8B) | 12 / 41 / 23 | 9 / 39 / 28 |

Ademas, el autor indica que en el area de memoria frente al Small obtiene 1 / 13 / 2 (neutro en longitud) y que no se realizo evaluacion humana.

Llamadas a herramientas ejecutadas sobre 12 escenas por herramienta (temperatura 0,7, top-p 0,95):

| Build | `inner_thoughts` | `track_state` |
|---|---|---|
| MLX | 12/12 | 12/12 |
| GGUF Q8_0 | 12/12 | 12/12 |
| GGUF Q5_K_M | 12/12 | 12/12 |
| GGUF Q4_K_M | 0/12 | 9/12 |

Perdida en datos apartados (80 filas): Qwen3-4B sin ajustar en 4-bit 4,057; adaptador sin fusionar 2,195; build MLX 2,197.

Velocidad medida con `llama-bench` en un Apple M4, solo CPU (4 hilos), con Q4_K_M: aproximadamente 24 tokens/s en escritura y 40 tokens/s en lectura de prompt.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra oficial; segun el tamano de los ficheros publicados, aproximadamente 2,50 GB para Q4_K_M, 2,89 GB para Q5_K_M, 4,28 GB para Q8_0 y 2,67 GB para el build MLX, mas el overhead del runtime y la cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. El caso de uso declarado es un portatil de gama baja mediante llama.cpp o MLX en Apple Silicon.
- Encaje en GPU consumer: cabe en GPU consumer con al menos 4 GB de memoria libre usando Q4_K_M o Q5_K_M; Q8_0 requiere alrededor de 5 GB libres. No se especifican modelos concretos.
- Opciones de despliegue: mlx-lm / MLX (Apple Silicon), llama.cpp, Ollama y LM Studio; ejemplo oficial `llama-server -hf VertexAGI/prism-roleplay-2-mini:Q4_K_M --jinja`.
- Latencia y throughput: 24 tokens/s de escritura y 40 tokens/s de lectura de prompt en Apple M4 con CPU (4 hilos), Q4_K_M. El autor no ha medido el rendimiento en un portatil de gama baja real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente al Mini | Licencia | Formatos |
|---|---|---|---|---|---|
| Prism Roleplay 2 Mini (este) | 4B | no disponible | — | Apache 2.0 | MLX, GGUF |
| Prism Roleplay 2 Small | 8B (no verificado en la informacion) | no disponible | Gana al Mini 39-9 (28 empates, neutro en longitud); en memoria 13-1 (2 empates) | no disponible | no disponible |
| Qwen3-4B sin ajustar | 4B | no disponible | Pierde frente al Mini 8-51 (17 empates, neutro en longitud) | no disponible | no disponible |
| Ling 3.0 tiny (MoE con KDA, probado por el autor) | no disponible | no disponible | El Mini gana 35-23 (18 empates) en pruebas internas; Ling generaba mas rapido en Mac y estaba algo mejor en prompts de memoria | no disponible | no disponible |

## Limitaciones y advertencias
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion y perdida de coherencia con la escena: el autor descarto un ajuste sobre Ling porque sus respuestas perdian el hilo de la escena, lo que indica la sensibilidad de la tarea.
- Memoria conversacional debil: frente al Small pierde 13-1 (2 empates) en el bloque de memoria, lo que limita conversaciones largas con hechos persistentes.
- Q4_K_M no es fiable con las herramientas: `inner_thoughts` se invoco 0/12 veces y `track_state` 9/12. Para usar tool calling hay que emplear Q5_K_M, Q8_0 o MLX.
- La evaluacion del autor es automatica con un unico juez y no incluye evaluacion humana; los resultados deben tomarse con cautela.
- No se ejecuto la evaluacion ciega sobre ningun fichero GGUF; los resultados corresponden al adaptador sin fusionar sobre la base de 4 bits.
- No se debe desactivar el modo think: el modelo no fue entrenado para funcionar sin el, y en MLX puede aparecer un bloque think vacio al inicio de la salida que hay que limpiar.
- Terminos de licencia: el modelo se publica bajo Apache 2.0, pero la model card menciona condiciones de profesores y la MiniMax Community License para parte de los datos de entrenamiento, lo que debe revisarse antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-2-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Base cuantizada para el ajuste LoRA: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Prism Roleplay 2 Small (definiciones de las herramientas): https://huggingface.co/VertexAGI/prism-roleplay-2-small
- Discusion con la sugerencia de Ashwin097: https://huggingface.co/Ashwin097
- Discusion en el repositorio Small: https://huggingface.co/VertexAGI/prism-roleplay-2-small/discussions/2
- Dataset ConversationChronicles: https://huggingface.co/datasets/jihyoung/ConversationChronicles
- MiniMax Community License: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE
- Juez usado en la evaluacion: `nvidia/nemotron-3.5-super-vl-120b-a12b`
