# VertexAGI/prism-roleplay-2-mini

## Resumen

Prism Roleplay 2 Mini es un modelo de generacion de texto para roleplay de personajes desarrollado por VertexAGI, obtenido mediante ajuste LoRA sobre Qwen3-4B (4.000 millones de parametros). Su objetivo es ofrecer interacciones de personaje coherentes en equipos modestos, incluidos portatiles de gama baja, con soporte opcional de pensamientos internos privados y seguimiento del estado emocional mediante herramientas (tool calling).

El modelo se distribuye en tres formatos dentro del mismo repositorio: MLX en precision mixta (2,67 GB), GGUF Q4_K_M (2,50 GB) y GGUF Q8_0 (4,28 GB). En una evaluacion ciega con juez automatico sobre 76 pares, supera a Qwen3-4B sin ajustar (51-8-17 en modalidad neutral en longitud) y pierde frente a Prism Roleplay 2 Small de 8B (9-39-28), que es claramente superior.

Es relevante porque demuestra que un ajuste LoRA de rango 16 sobre una base de 4B puede mejorar de forma medible el comportamiento conversacional de personaje con un coste de hardware muy bajo, aunque con limitaciones importantes en memoria y en el formato Q4_K_M para herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B base, ajuste LoRA) |
| Parametros totales | 4B (según model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de hasta 3.072 tokens) |
| Tipos de cuantizacion | MLX mixta (capas ajustadas 6-bit, resto 4-bit), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-4B-4bit` y se ajusta con LoRA de rango 16, escala 20, sobre 16 capas, con tasa de aprendizaje 2e-5, durante 4.304 pasos con tamano de lote 1 y secuencias de hasta 3.072 tokens. La perdida se calcula unicamente sobre la respuesta final en las filas de conversacion. Para el formato MLX se mantienen las capas ajustadas en 6 bits y el resto en 4 bits; los GGUF se generan a partir del modelo fusionado.

Los datos de entrenamiento son las mismas 4.304 filas que Prism Roleplay 2 Small e incluyen escenas de roleplay individuales generadas con modelos NVIDIA Nemotron 3 Super, Ultra y Nano; conversaciones multiturno y historiales abreviados creados con MiniMax M3.1 Flash y StepFun Step 5 Preview; respuestas de memoria basadas en `jihyoung/ConversationChronicles` (CC BY 4.0); anotaciones de estado emocional con Step 5 Preview y GLM 5.3; pensamientos internos reescritos con Meta Muse Glimmer 30B y Step 5 Preview; y chats de personajes de dominio publico de `practical-dreamer/RPGPT_PublicDomain-ShareGPT` (MIT). La perdida en datos retenidos (80 filas) pasa de 4,057 en la base 4-bit sin ajustar a 2,195 con el adaptador sin fusionar y 2,197 en la build MLX.

## Capacidades

- Generacion de texto conversacional orientada a roleplay de personajes en ingles.
- Soporte de tool calling con dos herramientas opcionales: `inner_thoughts` (pensamientos internos privados) y `track_state` (seguimiento de estado emocional).
- Razonamiento en modo pensamiento: el modelo usa etiquetas think por defecto y no debe desactivarse el razonamiento.
- Coherencia multiturno en escenas de personaje con historiales abreviados.
- Respuestas de memoria a partir de contextos conversacionales.
- Generacion de codigo, matematicas y otras capacidades heredadas de Qwen3-4B no evaluadas especificamente en el repositorio.

## Casos de uso

- Roleplay de personajes en portatiles modestos: con 2,50 GB en Q4_K_M o 2,67 GB en MLX, puede ejecutarse en CPU o Apple Silicon para sesiones conversacionales de un solo usuario.
- Aplicaciones de ficcion interactiva y novelas visuales: el soporte de `inner_thoughts` permite separar pensamientos privados del dialogo visible, util en motores de narrativa.
- Simuladores de conversacion con estado emocional: la herramienta `track_state` registra emociones del personaje a lo largo de la escena, util en videojuegos o entrenamiento conversacional.
- Evaluacion y prototipado de tecnicas de roleplay: al ser un ajuste LoRA pequeno sobre Qwen3-4B, sirve como base para experimentos academicos con bajo coste computacional.
- Asistentes de escritura creativa: generacion de dialogos y respuestas de personaje en ingles dentro de herramientas de escritura con backend llama.cpp u Ollama.
- Pruebas de integracion de tool calling en pipelines propios: las builds MLX y GGUF Q8_0 invocan correctamente `inner_thoughts` (12/12) y `track_state` (12/12) en 12 escenas por herramienta, a temperatura 0,7 y top-p 0,95.
- Despliegue local en Mac: con `mlx-lm` se obtienen aproximadamente 24 tokens/s de generacion y 40 tokens/s de lectura de prompt en un Apple M4 a 4 hilos con Q4_K_M.

## Benchmarks y rendimiento

Evaluacion ciega con un juez (`nvidia/nemotron-3.5-super-vl-120b-a12b`, modo pensamiento activado), 76 pares procedentes de 38 prompts escritos a mano, dos muestras por prompt y evaluacion en ambos ordenes. Los recuentos son victorias de Mini / victorias del otro / empates.

| Mini comparado con | Estandar | Neutral en longitud |
|---|---|---|
| Qwen3-4B sin ajustar | 52 / 7 / 17 | 51 / 8 / 17 |
| Prism Roleplay 2 Small (8B) | 12 / 41 / 23 | 9 / 39 / 28 |

En el area de memoria frente a Small el resultado neutral en longitud es de 1 victoria, 13 derrotas y 2 empates. No se realizo evaluacion humana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Perdida en datos retenidos (80 filas): base 4-bit sin ajustar 4,057; adaptador sin fusionar 2,195; build MLX 2,197.

Invocaciones de herramientas correctas sobre 12 escenas por herramienta:

| Build | `inner_thoughts` | `track_state` |
|---|---|---|
| MLX | 12/12 | 12/12 |
| GGUF Q8_0 | 12/12 | 12/12 |
| GGUF Q4_K_M | 0/12 | 9/12 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB en Q4_K_M, 2,7 GB en MLX mixta y 4,3 GB en Q8_0, mas el overhead del runtime y la cache KV.
- Cabe en GPU de consumo: cualquier GPU con 6 GB o mas (RTX 2060, RTX 3060, RTX 4060, entre otras) y en Apple Silicon con memoria unificada.
- Ejecucion en CPU: viable gracias a los 4B de parametros; medido en Apple M4 a 4 hilos con Q4_K_M, unos 24 tokens/s de generacion y 40 tokens/s de lectura de prompt.
- No se han medido prestaciones en portatiles de gama baja reales; el autor advierte que seran mas lentos.
- Opciones de despliegue: `mlx-lm` en Apple Silicon, `llama.cpp` (por ejemplo `llama-server -hf VertexAGI/prism-roleplay-2-mini:Q4_K_M --jinja`), Ollama y LM Studio con los GGUF.
- GPU de datacenter (A100, H100) no son necesarias para este modelo; la latencia y el throughput en esas plataformas no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a Mini | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Roleplay 2 Mini | 4B | No disponible | Referencia | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3-4B sin ajustar | 4B | No disponible | Mini gana 51-8-17 (neutral en longitud) | Apache 2.0 | Hugging Face |
| Prism Roleplay 2 Small | 8B | No disponible | Small gana 39-9-28 (neutral en longitud) | Apache 2.0 | Hugging Face |
| Ajuste LoRA sobre Ling 3.0 tiny (MoE con KDA) | No disponible | No disponible | Mini gana 35-23-18 en evaluacion ciega previa | No disponible | No publicado por el autor |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion y perdida del hilo de la escena en conversaciones largas: la memoria es el area mas debil frente a Small (1 victoria, 13 derrotas, 2 empates).
- La build GGUF Q4_K_M no invoca `inner_thoughts` (0/12) y falla en `track_state` en 3 de 12 escenas; si se necesitan herramientas, usar MLX o GGUF Q8_0.
- No se ejecuto el juez ciego sobre ninguno de los ficheros GGUF; las evaluaciones se hicieron con el adaptador sin fusionar sobre la base 4-bit.
- No debe desactivarse el razonamiento: el modelo se entreno con las etiquetas think activas. La salida MLX en bruto puede comenzar con un bloque think vacio que conviene eliminar.
- La licencia Apache 2.0 es permisiva, pero los datos derivados de modelos docentes (MiniMax M3.1 Flash, NVIDIA Nemotron y otros) pueden estar sujetos a los terminos de dichos modelos docentes, segun indica la propia model card.
- El recuento de parametros de Hugging Face no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo no tiene descargas ni likes en el momento de la consulta y esta recien publicado, por lo que no existe validacion comunitaria independiente.
- No se ha medido su rendimiento en portatiles de gama baja ni en GPU de datacenter.

## Enlaces

- Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-2-mini
- Prism Roleplay 2 Small: https://huggingface.co/VertexAGI/prism-roleplay-2-small
- Discusion mencionada en la model card: https://huggingface.co/VertexAGI/prism-roleplay-2-small/discussions/2
- Perfil del autor citado: https://huggingface.co/Ashwin097
- Base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Base cuantizada MLX: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Dataset ConversationChronicles: https://huggingface.co/datasets/jihyoung/ConversationChronicles
- Dataset RPGPT_PublicDomain-ShareGPT: https://huggingface.co/datasets/practical-dreamer/RPGPT_PublicDomain-ShareGPT
- Licencia de MiniMax M3.1 Flash: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE
