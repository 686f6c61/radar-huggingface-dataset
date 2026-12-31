# sinamsv00/Luna-1-lite-3b-test-1

## Resumen

Luna 1 Lite 3B (Test 1) es un adaptador LoRA experimental publicado por el usuario sinamsv00 sobre el modelo base Qwen2.5-Coder-3B-Instruct de Alibaba. Su objetivo es especializar un modelo de 3.000 millones de parámetros en tareas de codificación agéntica: leer la salida de un entorno, elegir una herramienta y emitir la llamada correspondiente en el formato de un conjunto de herramientas al estilo OpenHands. El autor lo presenta explícitamente como una versión de prueba ("not a finished model"), no como un modelo listo para producción.

El adaptador se entrena con LoRA de rango 16 sobre el modelo base cuantizado en 4 bits con Unsloth, en una GPU Colab T4 gratuita, durante 600 pasos (aproximadamente 0,32 épocas) sobre 2.000 trayectorias de CoderForge-Preview divididas en 7.494 ventanas. La loss de validación final reportada es de 0,537, calculada únicamente sobre los turnos del asistente.

Su relevancia es acotada pero interesante para quien investiga: demuestra el coste mínimo computacional con el que se puede obtener una mejora mensurable en la tasa de llamadas a herramienta parseables (de 24/40 a 34/40 en una muestra de validación de 40 ventanas), si bien no hay evaluación end-to-end de éxito de tarea. La licencia Qwen Research restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA, rango 16, sobre Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | Adaptador LoRA; modelo base de 3B (parámetros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento de hasta 6.144 tokens; ventana nativa del base no disponible en la ficha |
| Tipos de cuantizacion | Modelo base entrenado en 4 bits (Unsloth); despliegue de inferencia en float16 segun el ejemplo de la model card |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | Safetensors (librería `peft`); tamaño del repositorio 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer causal de 3.000 millones de parámetros orientado a código y con soporte de chat con herramientas. El ajuste consiste en un LoRA de rango 16 entrenado sobre el base cuantizado en 4 bits mediante Unsloth, con un único entrenamiento de 600 pasos (en torno a 0,32 épocas) en una T4 de Colab.

Los datos provienen del split `filtered_reward1` del dataset CoderForge-Preview de Together AI, filtrado a repositorios de código abierto con licencias permisivas. El dataset contiene 2.000 trayectorias que se fragmentan en 7.494 ventanas, y la loss se calcula solo en los turnos del asistente. La innovación relevante no es arquitectónica sino de formato: el adaptador emite llamadas a herramienta envueltas en etiquetas `<tools>` en lugar de las etiquetas estándar de Qwen, lo que obliga a sustituir las etiquetas `tool_call` del chat template del modelo base antes de la inferencia. El conjunto de herramientas sigue el estilo de OpenHands (por ejemplo, `execute_bash`), y las salidas largas de herramientas se truncan para ajustarse a ventanas de 6.144 tokens.

## Capacidades

- Generación de texto orientada a código y tareas de agente.
- Llamada a herramientas (tool calling) en formato estilo OpenHands, con etiquetas `<tools>`.
- Razonamiento agéntico de un turno centrado en la selección de herramienta y la generación de argumentos de llamada.
- Codificación asistida en tareas de repositorio que implican ejecutar comandos, leer salidas y decidir el siguiente paso.
- Conversación en inglés.

## Casos de uso

- Agente de depuración en un repositorio: el modelo recibe una tarea del tipo "las pruebas en /testbed fallan" y un conjunto de herramientas reducido (por ejemplo, `execute_bash`), elige la herramienta adecuada y emite la llamada con argumentos. Es el escenario para el que fue entrenado, con trayectorias de repositorios reales.
- Benchmark interno de agentes de código: como baseline experimental de bajo coste (adaptador de 0,1 GB sobre base 3B) para comparar tasa de llamadas parseables frente al modelo base antes de invertir en fine-tunes mayores.
- Elaboración de componentes de tool calling en pipelines propios: el adaptador sirve como referencia para construir y validar un parser de etiquetas `<tools>` y del formato OpenHands en un entorno de evaluación.
- Automatización de tareas de terminal en sandbox: generación de comandos bash sugeridos para operaciones concretas (leer archivos, ejecutar tests) que después se ejecutan en un contenedor aislado bajo revisión humana.
- Investigación académica sobre costes de fine-tuning: el modelo documenta una configuración reproducible (Unsloth, LoRA rango 16, 4 bits, T4 gratuita, 600 pasos) para experimentos de adaptación de modelos de 3B para agentes.
- Prototipado de flujos multi-turno con herramientas en entornos educativos o de prueba: aunque el autor advierte que las peticiones cortas de chat puro pueden comportarse mal, puede servir para demostrar el ciclo observación-decisión-acción en contextos de aprendizaje.

## Benchmarks y rendimiento

Evaluación publicada en la model card: un turno del asistente sobre 40 ventanas de validación, comparado con el turno de referencia del dataset.

| Métrica | Base Qwen2.5-Coder-3B-Instruct | Test 1 |
|---|---|---|
| Llamó a una herramienta | 29/40 | 34/40 |
| Llamada a herramienta parseable | 24/40 | 34/40 |
| Misma herramienta que la referencia | 10/40 | 17/40 |

La muestra es pequeña (40 ventanas), no se comprobaron los argumentos de las llamadas, no se ejecutaron las herramientas y no se midió el éxito de tarea end-to-end. Como referencia adicional, la loss de validación final del entrenamiento fue de 0,537 (calculada solo sobre turnos del asistente). No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con el base en float16 (ejemplo de la model card), en torno a 6-7 GB de VRAM para los pesos de 3B más overhead de activaciones y KV cache; en cuantización 4 bits, aproximadamente 2-3 GB.
- GPU recomendadas: el autor indica que una T4 de Colab gratuita es suficiente; también caben GPUs consumer como RTX 3060 (12 GB), RTX 4070 o superiores. No hay datos publicados de latencia o throughput en GPU de gama alta.
- Cabe en GPU consumer: sí, en RTX 3060/3070/4060 (8-12 GB) y superiores, especialmente con cuantización de 4 bits.
- Opciones de despliegue: `transformers` + `peft` con `accelerate` es la ruta documentada; el adaptador puede fusionarse con el base para usarse con vLLM, llama.cpp u Ollama siempre que se respete el formato de etiquetas `<tools>` en el prompt. No hay guías oficiales publicadas para estos runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna 1 Lite 3B Test 1 | 3B (adaptador LoRA) | Ventanas de entrenamiento de 6.144 tokens | Tool calling agéntico estilo OpenHands | Qwen Research (no comercial) | Hugging Face, repo de 0,1 GB |
| Qwen2.5-Coder-3B-Instruct | 3B | Ventana nativa de Qwen2.5 (no detallada en la ficha) | Chat y código con soporte de herramientas estándar | Qwen (base del adaptador) | Hugging Face, ampliamente disponible |
| Modelos de código de 3B comparables | 3B | No disponible en la información | Generación de código y chat | Variadas | No disponible en la información |

La comparativa directa más pertinente es frente al propio modelo base: el adaptador mejora la tasa de llamadas parseables (24/40 a 34/40) y la coincidencia de herramienta (10/40 a 17/40) en la muestra de validación, a cambio de licencia no comercial y de un formato de etiquetas no estándar.

## Limitaciones y advertencias

- Es una versión de prueba explícita del autor, no un modelo terminado; no debe usarse en producción sin evaluación propia.
- Licencia Qwen Research: uso no comercial únicamente; derivado de Qwen2.5-Coder-3B-Instruct (Alibaba Cloud).
- Solo inglés; no se declaran otros idiomas.
- Solo escribe llamadas a herramienta; el código del usuario debe ejecutarlas, en un sandbox porque los comandos pueden ser erróneos o destructivos.
- Las llamadas usan etiquetas `<tools>` / `</tools>` en lugar de las etiquetas estándar de tool call; si no se sustituyen en el prompt, el modelo puede fallar.
- Entrenado sobre tareas largas de repositorio; las peticiones cortas de chat pueden comportarse mal.
- Ventanas de entrenamiento de hasta 6.144 tokens con salidas de herramienta truncadas; no hay garantía de manejo de contextos más largos.
- El código generado puede contener errores o vulnerabilidades de seguridad; revisarlo antes de ejecutarlo.
- La evaluación es sobre 40 ventanas, sin verificación de argumentos ni medición de éxito de tarea; puede haber sesgos derivados del dataset CoderForge-Preview y de los repositorios filtrados.
- El dataset fuente no declara licencia a nivel de dataset; cada fila lista la licencia de su repositorio origen, y los datos no se redistribuyen con el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinamsv00/Luna-1-lite-3b-test-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset CoderForge-Preview: https://huggingface.co/datasets/togethercomputer/CoderForge-Preview
- Licencia: archivo LICENSE en el repositorio del modelo (enlace "LICENSE" en la model card)
