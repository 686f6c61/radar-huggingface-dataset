# tetu-AI/Tetu-Code-3

## Resumen

Tetu-Code-3 es un modelo de lenguaje decoder-only de 1.154 millones de parámetros totales (475 millones de cómputo activo por token) desarrollado por tetu-AI, un proyecto independiente. Está entrenado desde cero, sin pesos de ningún modelo preentrenado externo, y se especializa en generación de código Python y en tareas de agente de programación. Es la tercera iteración de la familia Tetu Code, tras Tetu Code 1 y Tetu Code 2, y mantiene la misma arquitectura propietaria que su predecesor inmediato.

La propuesta diferencial del modelo no es su tamaño, sino un conjunto de mecanismos externos que acompañan a los pesos base: una memoria exacta de API de Python (`cles-exact2.pt`, 38 MB) que inyecta un mapa clave → delta tras la capa 9 para 5.096 nombres de API de librerías como scipy, sympy o torch, y un árbitro opcional en Python que verifica candidatos generados contra ejemplos de entrada/salida. Además, una edición de pesos sin gradiente sobre `blocks.27.mlp.w2` eleva la tasa de razonamiento previo a llamadas de herramienta del 33 % al 96 %.

Con 65.536 tokens de contexto, vocabulario de 32.768 tokens, licencia Apache 2.0 y un servidor compatible con la API de OpenAI, el modelo se posiciona como una opción ligera y desplegable en GPU de consumo para asistentes de código y flujos de agente. Su relevancia actual radica en demostrar que un modelo pequeño entrenado desde cero, con memorias externas y verificación simbólica, puede mejorar sustancialmente sus resultados en EvalPlus sin reentrenar los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only con arquitectura propia (Engram + atención deslizante/global) |
| Parametros totales | 1.154.480.427 |
| Parametros activos | 475M de cómputo por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; float32 en GPU sin bfloat16 nativo) |
| Idiomas soportados | Python (principal), HTML, CSS, JavaScript; instrucciones en inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura decoder-only propia que combina mecanismos Engram con atención deslizante y global. Los multiplicadores de hash Engram del entrenamiento se recalculan en Python puro al construir el modelo, de modo que la carga es exacta en cualquier versión de PyTorch (el sorteo del Mersenne Twister de PyTorch ≥ 2.7 difiere del de PyTorch ≤ 2.6); el archivo `tc/engram_mult_torch2.11.pt` contiene los mismos valores y se verifica contra ellos. Los pesos se distribuyen en bfloat16, con la cabeza de duda en fp32, y el vocabulario es de 32.768 tokens.

El entrenamiento se realizó desde cero, sin pesos de modelos preentrenados externos, sobre ejercicios de programación en Python verificados y conversaciones de agente. El ajuste fino de esta tercera versión elevó el total en EvalPlus de 140/542 a 158/542. Como innovaciones destacables, incorpora una edición de pesos sin gradiente sobre `blocks.27.mlp.w2` (73.728 pesos) que restaura el razonamiento con etiquetas think antes de las llamadas a las herramientas `write`/`edit`, y una memoria externa de API por clave exacta inyectada tras la capa 9 que no modifica los pesos base. El número de tokens de entrenamiento y la composición detallada del dataset no están disponibles.

## Capacidades

- Generación de código, con Python como lenguaje principal y soporte de HTML, CSS y JavaScript.
- Razonamiento previo a la acción: genera etiquetas think antes de invocar las herramientas `write`/`edit` en el 96 % de los casos.
- Uso de herramientas y function calling mediante un servidor compatible con la API de OpenAI, con nombres de herramientas y argumentos restringidos a los que declara el cliente.
- Respeto de `tool_choice` (`required`, `none` o función concreta) y conservación del system prompt del cliente en su propio idioma.
- Memoria externa de API de Python: 5.096 nombres de API (scipy, sympy, torch, etc.) con un 79 % de imports correctos en prompts de forma libre.
- Árbitro opcional en Python: genera 4 candidatos en un solo lote y conserva el verificado contra los ejemplos de entrada/salida del prompt.
- Soporte de agentes multi-paso y conversaciones de seguimiento (benchmark de seguimiento de agente: 10/40).
- Instrucciones en inglés y francés.
- Compatibilidad con OpenCode y con cualquier cliente OpenAI que use herramientas.
- Órganos de herramientas (LoRA exportados con `organ.py`), con activación selectiva para clientes distintos de OpenCode.

## Casos de uso

- Asistente de código en el terminal: el modelo puede integrarse en un flujo de chat local (`chat.py`) para resolver dudas de programación y generar fragmentos de Python, aprovechando sus 65.536 tokens de contexto para mantener el historial de la sesión.
- Agente de programación con OpenCode: mediante el servidor compatible con OpenAI (`python -m tetu_code.serve`), el modelo ejecuta llamadas a herramientas `write`/`edit` con razonamiento previo en el 96 % de los casos, lo que reduce ediciones erróneas en el repositorio.
- Autocompletado y generación de imports en proyectos Python: la memoria `cles-exact2.pt` permite resolver nombres de API de scipy, sympy o torch en prompts de forma libre con un 79 % de acierto, útil en entornos de análisis de datos y computación científica.
- Verificación de soluciones en pipelines de evaluación: el árbitro opcional (`--arbitre 4`) dibuja cuatro candidatos y conserva el que valida Python contra ejemplos de entrada/salida, lo que eleva HumanEval+ a 26,2 % y MBPP+ a 45,0 %; encaja en tareas de generación con tests disponibles.
- Despliegue en estaciones de trabajo con GPU de consumo: con 6 GB de VRAM recomendados y un rendimiento de 132–145 tokens/s en una RTX 5070, sirve para prototipos de asistentes de código sin infraestructura dedicada.
- Integración en clientes OpenAI genéricos: cualquier cliente que declare herramientas puede usar el modelo, ya que el servidor restringe nombres y argumentos y describe cada parámetro de herramientas no OpenCode.
- Generación de código frontend: el soporte de HTML, CSS y JavaScript permite usarlo en tareas de maquetación y scripting web dentro de un agente.

## Benchmarks y rendimiento

Resultados declarados por el autor con EvalPlus 0.3.1 (chat prompt, decodificación greedy salvo indicación):

| Modelo | Cómputo activo | HumanEval+ | MBPP+ | Total (/542) |
|---|---|---|---|---|
| Tetu Code 1 | 193M | 18,3 % | 27,5 % | no disponible |
| Tetu Code 2 | 475M | 15,9 % | 30,7 % | 140 |
| Tetu Code 3 (greedy, sin árbitro) | 475M | 19,5 % (32/164) | 33,3 % (126/378) | 158 |
| Tetu Code 3 (con árbitro Python) | 475M | 26,2 % (43/164) | 45,0 % (170/378) | 213 |

Métricas adicionales declaradas:

| Métrica | Valor |
|---|---|
| Razonamiento antes de `write`/`edit` | 96 % |
| Imports de API de Python en forma libre (con `cles-exact2.pt`) | 79 % |
| Benchmark de seguimiento de agente | 10/40 |
| Velocidad en RTX 5070 (CUDA graphs) | ~132–145 tokens/s greedy |

## Requisitos de hardware

- VRAM estimada: 6 GB o más recomendados para inferencia en bfloat16; los pesos ocupan aproximadamente 2,3 GB en el repositorio.
- GPU recomendadas: RTX 5070 (medición oficial de velocidad), y en general GPU consumer con al menos 6 GB de VRAM; en GPU sin bfloat16 nativo como T4 o V100 el modelo carga en float32 (`--dtype auto`).
- Cabe en GPU de consumo: sí, con 6 GB o más de VRAM.
- Sin GPU, la inferencia cae a CPU con rendimiento lento.
- Opciones de despliegue: servidor propio compatible con OpenAI incluido en el repositorio (`python -m tetu_code.serve`), chat de terminal (`chat.py`) y cliente OpenCode mediante `opencode-tetu.json`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~132–145 tokens/s en greedy sobre RTX 5070 con CUDA graphs; no se publican latencias para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tetu-Code-3 | 1,15B totales (475M activos) | 65.536 | 19,5 % (26,2 % con árbitro) | 33,3 % (45,0 % con árbitro) | Apache 2.0 | Hugging Face |
| Tetu-Code-2 | 1,15B (475M activos) | 65.536 | 15,9 % | 30,7 % | no disponible | Hugging Face |
| Tetu-Code-1 | no disponible (193M activos) | no disponible | 18,3 % | 27,5 % | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de modelos externos de tamaño comparable para una comparación directa.

## Limitaciones y advertencias

- Modelo pequeño: a pesar de las mejoras en generación de código y tasa de razonamiento, sigue teniendo dificultades con tareas complejas de múltiples pasos; la model card trunca la descripción de esta limitación.
- Riesgo de alucinación en código y en nombres de API fuera de los 5.096 cubiertos por la memoria externa.
- El rendimiento en EvalPlus es modesto en términos absolutos (19,5 % en HumanEval+ sin árbitro), por lo que no es adecuado para tareas de programación de alta complejidad sin verificación humana o simbólica.
- El árbitro Python está desactivado por defecto y solo funciona cuando el prompt incluye ejemplos de entrada/salida.
- La cobertura de idiomas naturales se limita a inglés y francés para instrucciones; el resto de idiomas no está soportado de forma declarada.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- La memoria de API y los órganos de herramientas son componentes externos que deben cargarse explícitamente; sin ellos el comportamiento del modelo cambia.
- La UI web de revisiones anteriores ya no forma parte del repositorio del modelo (solo disponible en el historial, revisión `737850c`).
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías sobre el comportamiento en producción; conviene evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetu-AI/Tetu-Code-3
- Modelo predecesor Tetu Code 2: https://huggingface.co/tetu-AI/Tetu-Code-2
- OpenCode: https://opencode.ai
- EvalPlus: https://github.com/evalplus/evalplus
- Resultados de la búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden al magazine francés Têtu y no guardan relación con tetu-AI).
