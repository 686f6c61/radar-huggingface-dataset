# tetu-AI/Tetu-Code-3

## Resumen

Tetu-Code-3 es un modelo de lenguaje decoder-only de 1.154.480.427 parámetros totales desarrollado por tetu-AI, un proyecto independiente. Está entrenado desde cero (sin pesos de ningún modelo preentrenado externo) y orientado específicamente a la generación de código y a su uso como agente de programación. Emplea una arquitectura propia denominada Engram combinada con atención deslizante y global, y dispone de una ventana de contexto de 65.536 tokens.

El modelo se presenta como una evolución de Tetu-Code 2, manteniendo la misma arquitectura y los mismos 475 millones de parámetros de cómputo activo por token, pero mejorando la generación de código mediante ajuste fino sobre ejercicios de Python verificados y conversaciones de agente. Incorpora además mecanismos externos opcionales, como una memoria exacta de API de Python (`cles-exact2.pt`) y un árbitro de Python que selecciona candidatos verificados.

Su relevancia radica en que demuestra que un modelo de escala reducida, entrenado íntegramente desde cero y con innovaciones de bajo coste (edición de pesos sin gradiente, memoria externa por clave exacta, servidor compatible con OpenAI), puede cubrir tareas de agente de código en entornos con recursos limitados. La licencia Apache 2.0 facilita su uso comercial y su integración en herramientas como OpenCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, arquitectura propia (Engram + atención deslizante/global) |
| Parametros totales | 1.154.480.427 |
| Parametros activos | 475M de cómputo por token (no es MoE; el dato se refiere al cómputo efectivo) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el servidor admite float32 en GPUs sin bfloat16 nativo) |
| Idiomas soportados | Python (principal), HTML, CSS, JavaScript, etc.; instrucciones en inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más artefactos auxiliares `.pt` (`cles-exact2.pt`, `tc/engram_mult_torch2.11.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura personalizada que combina un mecanismo denominado Engram con capas de atención deslizante y global. Cuenta con 32.768 tokens de vocabulario y se distribuye en bfloat16, con la cabeza de duda (doubt head) en fp32. Los pesos se entrenaron desde cero, sin inicialización a partir de ningún modelo preentrenado externo, y el ajuste fino se realizó sobre ejercicios de Python verificados y conversaciones de agente.

Entre las innovaciones técnicas destacan: una edición de pesos sin gradiente sobre `blocks.27.mlp.w2` (73.728 pesos) que restauró la emisión de etiquetas think antes de las llamadas a herramientas `write`/`edit` del 33 % al 96 %; una memoria externa de clave exacta (`cles-exact2.pt`, 38 MB) inyectada tras la capa 9 que cubre 5.096 nombres de API de Python (scipy, sympy, torch, etc.) sin modificar los pesos base; un árbitro opcional de Python que genera 4 candidatos en un lote y conserva el verificado; y la recomputación en Python puro de los multiplicadores hash de Engram para garantizar una carga exacta en cualquier versión de PyTorch. El servidor es compatible con clientes OpenAI y respeta `tool_choice`, restringe nombres de herramientas y argumentos a los declarados por el cliente y conserva el system prompt del cliente en su idioma.

## Capacidades

- Generación de código en Python como lenguaje principal, con soporte adicional de HTML, CSS y JavaScript.
- Razonamiento previo a la acción: emite etiquetas think antes de las llamadas a herramientas `write`/`edit` en el 96 % de los casos.
- Uso de herramientas (tool calling / function calling) mediante servidor compatible con OpenAI, con soporte de `tool_choice` (`required`, `none` o función concreta).
- Comportamiento de agente de programación multi-paso, integrable con OpenCode.
- Memoria exacta de API de Python: 79 % de importaciones correctas en prompts libres gracias a `cles-exact2.pt`.
- Árbitro opcional de Python que verifica candidatos contra ejemplos de entrada/salida.
- Instrucciones multilingües en inglés y francés.
- Carga de "órganos" LoRA (`--organs`) para especializar el uso de herramientas por cliente.

## Casos de uso

- Agente de código en OpenCode: el modelo se sirve con `python -m tetu_code.serve --model . --port 8070 --memo cles-exact2.pt --arbitre 4` y responde a llamadas de herramienta con razonamiento previo, lo que encaja en flujos de edición de ficheros y escritura de parches.
- Asistente de terminal para programación: mediante `chat.py` se puede usar sin herramientas para consultas de código y explicaciones, con contexto de hasta 65.536 tokens para volcar ficheros completos.
- Generación de código con verificación automática: el árbitro de Python (`--arbitre 4`) dibuja cuatro candidatos y conserva el que pasa los ejemplos, útil en pipelines de generación de funciones con tests.
- Integración en pipelines de CI/CD: al exponer una API compatible con OpenAI, puede conectarse a herramientas internas que declaren funciones y argumentos, restringiendo la salida a las herramientas disponibles.
- Autocompletado y resolución de imports en proyectos Python: la memoria de API cubre 5.096 nombres de scipy, sympy, torch y otros, reduciendo errores de importación en código generado.
- Despliegue en hardware modesto: con 6 GB o más de VRAM recomendados y velocidades de 132–145 tokens/s en una RTX 5070, sirve para entornos de desarrollo locales o estaciones de trabajo sin GPU de datacenter.
- Prototipado de agentes de código en francés e inglés: las instrucciones en ambos idiomas permiten usarlo en equipos bilingües sin reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (EvalPlus 0.3.1, prompt de chat, decodificación greedy salvo indicación):

| Modelo | Cómputo activo | HumanEval+ | MBPP+ | Total (/542) |
|---|---|---|---|---|
| Tetu Code 1 | 193M | 18,3 % | 27,5 % | no disponible |
| Tetu Code 2 | 475M | 15,9 % | 30,7 % | 140 |
| Tetu Code 3 (greedy, sin árbitro) | 475M | 19,5 % (32/164) | 33,3 % (126/378) | 158 |
| Tetu Code 3 (con árbitro de Python) | 475M | 26,2 % (43/164) | 45,0 % (170/378) | 213 |

Métricas adicionales declaradas: razonamiento antes de `write`/`edit` del 96 %; importaciones libres de API de Python del 79 % con `cles-exact2.pt`; benchmark de agente de seguimiento 10/40; velocidad de ~132–145 tokens/s greedy en una RTX 5070 con CUDA graphs. Los resultados del model-index figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada: 6 GB o más recomendados según la model card; los pesos en bfloat16 ocupan aproximadamente 2,3 GB, más overhead de contexto y artefactos auxiliares.
- GPU recomendadas: RTX 5070 (referencia de velocidad del autor, ~132–145 tokens/s greedy); GPUs sin bfloat16 nativo como T4 o V100 funcionan en float32 mediante `--dtype auto`.
- Cabe en GPU de consumo: sí, con 6 GB o más de VRAM; sin GPU todo cae a CPU con rendimiento lento.
- Opciones de despliegue: servidor propio compatible con OpenAI incluido en el repositorio (`python -m tetu_code.serve`), chat de terminal (`chat.py`) y configuración de ejemplo para OpenCode (`opencode-tetu.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~132–145 tokens/s greedy en RTX 5070 con CUDA graphs; no se publican datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ / MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetu-Code-3 | 1,15B totales (475M de cómputo) | 65.536 | 19,5 % / 33,3 % (greedy) | Apache 2.0 | Hugging Face |
| Tetu-Code-2 | 1,15B totales (475M de cómputo) | 65.536 | 15,9 % / 30,7 % | Apache 2.0 | Hugging Face |
| Tetu-Code-1 | 193M de cómputo | no disponible | 18,3 % / 27,5 % | no disponible | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en benchmarks de código: 19,5 % en HumanEval+ y 33,3 % en MBPP+ en modo greedy, lejos de modelos de mayor escala; el 45,0 % de MBPP+ solo se alcanza con el árbitro de Python activado.
- Los resultados del model-index están marcados como no verificados por el autor.
- Benchmark de agente de seguimiento de solo 10/40, lo que indica fragilidad en tareas multi-paso.
- Idiomas de instrucción limitados a inglés y francés; el resto de idiomas no está garantizado.
- El modelo está entrenado desde cero y con un vocabulario de 32.768 tokens, lo que puede limitar la cobertura de código y texto fuera de Python.
- La memoria de API y el árbitro son artefactos externos opcionales; sin ellos el rendimiento cae (0 % de regresión en EvalPlus con la memoria, pero su beneficio depende de cargarla).
- Riesgo de alucinación inherente a modelos de esta escala; no se documentan sesgos específicos.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías ni soporte del autor.
- El despliegue sin GPU cae a CPU con rendimiento lento; no se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetu-AI/Tetu-Code-3
- Tetu-Code-2 (modelo predecesor): https://huggingface.co/tetu-AI/Tetu-Code-2
- OpenCode: https://opencode.ai
- EvalPlus: https://github.com/evalplus/evalplus
- No se han encontrado en la búsqueda web otros enlaces relevantes al modelo (los resultados corresponden al magazine Têtu, sin relación).
