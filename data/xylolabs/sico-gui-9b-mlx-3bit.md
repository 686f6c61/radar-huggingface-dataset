# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal Sico-GUI-9B de Microsoft Research, publicada por Xylolabs. El modelo original es un agente de interfaz gráfica (GUI) para Android que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Esta versión cuantizada reduce el peso de los pesos a 5,89 GB, lo que permite ejecutar el modelo en hardware Apple Silicon con memoria unificada limitada.

El modelo base deriva de Qwen3.5-9B y se ha afinado mediante siete rondas de co-evolución datos-modelo, un enfoque en el que las interacciones del agente generan nuevos datos de entrenamiento que refinan el modelo en la siguiente iteración. Con 9.409.813.744 parámetros y una ventana de contexto de 262.144 tokens, el modelo está diseñado específicamente para el dominio de automatización de interfaces Android, no como un modelo de propósito general.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un agente GUI especializado, una cuantización agresiva a 3 bits con métricas de fidelidad publicadas frente a la referencia BF16, y un formato MLX optimizado para Apple Silicon. La licencia MIT facilita su uso comercial, aunque las capacidades del modelo están acotadas al dominio GUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX), con encoder de visión en BF16; disponibles también 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 5,9 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer decoder-only multimodal que procesa tres entradas: la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. La salida se estructura en un bloque de razonamiento y resumen del paso, seguido de un bloque de tool-call con una acción JSON etiquetada en XML. Deriva de Qwen3.5-9B y se afinó durante siete rondas de co-evolución datos-modelo entre octubre y noviembre de 2026, con un cómputo total de 8 × NVIDIA H20 durante 4,5 días.

El proceso de co-evolución combina dos bucles: la evolución del modelo (ejecutar tareas, recoger trayectorias, extraer ejemplos y afinar sobre los datos acumulados) y la evolución de los datos (actualizar el State Machine Graph de cada aplicación a partir de las trayectorias, generar tareas de corrección y cobertura, y sintetizar datos de capacidad para la siguiente ronda). Esta cuantización concreta aplica un esquema de 3 bits con encoder de visión en BF16, usando OBS de segundo paso completo en H y refit Gauss-Seidel, según declara el autor.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de pensamiento y resumen de cada paso antes de la acción.
- Tool calling mediante bloques JSON etiquetados en XML.
- Ejecución de tareas de extremo a extremo en aplicaciones Android.
- Gestión de contexto largo gracias a la ventana de 262.144 tokens, útil para tareas con muchas interacciones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recorrer flujos de usuario de extremo a extremo sobre emuladores o dispositivos reales, emitiendo taps y entradas de texto, y registrar trayectorias reutilizables para suites de regresión.
- Asistente de accesibilidad en movilidad: interpretar la pantalla y ejecutar acciones dictadas por el usuario para personas con dificultades motoras, aprovechando la salida estructurada de acciones.
- Automatización de tareas repetitivas en apps de productividad: rellenar formularios, navegar entre pantallas y responder mensajes siguiendo instrucciones en lenguaje natural.
- Agente de atención al cliente dentro de apps: gestionar conversaciones multi-turno y ejecutar acciones en la interfaz (buscar pedidos, cambiar ajustes) con contexto largo para hilos extensos.
- Investigación en agentes GUI: servir como modelo de referencia cuantizado para experimentar con planificación y ejecución en AndroidWorld sin necesidad de GPUs de datacenter.
- Prototipado en Apple Silicon: desarrollar y validar pipelines de agentes GUI en portátiles Mac con memoria unificada, gracias al formato MLX de 3 bits y 5,89 GB.
- Generación de datos sintéticos de interacción: usar las trayectorias del agente para construir datasets de entrenamiento o ampliar grafos de estados de aplicaciones.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa (control self-KL 0,000000), publicadas por el autor:

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3bit | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

El modelo base reporta tasa de éxito de tareas en AndroidWorld (116 tareas), pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,89 GB de pesos en 3 bits, más overhead de activaciones y contexto; conviene reservar al menos 8-10 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (M1/M2/M3/M4 con 16 GB o más de memoria unificada recomendable).
- GPU NVIDIA: no es el formato nativo; para A100, H100 o RTX 4090 habría que usar la versión original en transformers o convertir los pesos.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; en GPUs consumer NVIDIA requeriría otra cuantización (GGUF/AWQ).
- Despliegue: runtime MLX con soporte para la arquitectura de Sico-GUI-9B/Qwen3.5; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-9B-MLX-3bit (este) | 9,4B | 262.144 | MLX safetensors 3 bits | MIT | Cuantización de 3 bits para Apple Silicon |
| Sico-GUI-9B (Microsoft) | 9B | 262.144 | safetensors | MIT | Modelo base multimodal para GUI Android |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | safetensors | MIT | Variante menor de la misma familia |
| Qwen3.5-9B (Qwen) | 9B | no disponible | safetensors | no disponible | Modelo base del que deriva Sico-GUI |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para GUI Android; su rendimiento fuera de ese dominio no está caracterizado.
- Degradación por cuantización: la versión de 3 bits pierde aproximadamente 13 puntos de top-1 frente a BF16 (86,85% en WikiText-2), lo que puede afectar a tareas sensibles a pequeños errores de decisión.
- Riesgo de alucinación de acciones: puede emitir taps o entradas de texto incorrectas si la captura de pantalla es ambigua o la app cambia de diseño.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe en producción.
- Dependencia del runtime MLX: no es portable directamente a ecosistemas CUDA sin conversión.
- Uso comercial permitido por licencia MIT, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento originales.
- El repo tiene pocas descargas (67) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de código: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
