# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantización en 4 bits del modelo multimodal Sico-GUI-2B de Microsoft, empaquetada en formato MLX para su ejecución en hardware Apple Silicon. El modelo original es un agente GUI para Android que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Esta versión cuantizada reduce el peso a 1,88 GB manteniendo una fidelidad alta respecto al modelo de referencia en BF16.

El modelo base se construye sobre Qwen3.5-2B y se afina mediante siete rondas de co-evolución datos-modelo, una metodología del proyecto Sico de Microsoft Research en la que las interacciones del agente alimentan la siguiente ronda de datos de entrenamiento. Con 2.213.241.664 parámetros y una ventana de contexto de 262.144 tokens, está diseñado específicamente para razonamiento multi-paso sobre interfaces móviles.

La relevancia de esta ficha radica en que combina un agente GUI especializado con una cuantización MLX optimizada, lo que permite desplegar un agente multimodal de 2B en un Mac sin GPU dedicada. La cuantización emplea un esquema de dos pasadas con OBS full-H y refit Gauss-Seidel, con un encoder de visión mantenido en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (esta versión); el autor publica también 3-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 4-bit); encoder de visión en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está afinado a partir de Qwen3.5-2B y se entrena mediante siete rondas de co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, generando nuevas tareas y datos de corrección y cobertura para la siguiente iteración. El entrenamiento se realizó entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 días en total.

La cuantización de esta versión concreta aplica un esquema de dos pasadas con OBS full-H y refit Gauss-Seidel sobre los pesos, manteniendo el encoder de visión en BF16. Según el autor, todas las métricas se miden contra la referencia BF16 en GPU completa con un control de auto-KL de 0,000000.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre interfaces de usuario.
- Comprensión de imágenes: interpreta capturas de pantalla de Android como entrada visual.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer en formato JSON con etiquetas XML.
- Tool calling / function calling mediante bloques de llamada a herramienta.
- Comportamiento de agente autónomo: planifica y ejecuta tareas end-to-end en aplicaciones Android.
- Modo de razonamiento explícito: produce un bloque de razonamiento y un resumen de paso antes de cada acción.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario completos sobre la app bajo prueba, interpretando cada pantalla y emitiendo las acciones necesarias, lo que permite generar pruebas de regresión sin scripts manuales.
- Asistentes de accesibilidad móvil: un usuario con dificultades motoras puede delegar tareas de varios pasos (configurar ajustes, enviar mensajes, navegar menús) describiendo el objetivo en lenguaje natural, y el modelo traduce esa intención en acciones concretas sobre la pantalla.
- RPA (automatización robótica de procesos) en dispositivos móviles: integrado en pipelines de automatización empresarial, el modelo sustituye a los grabadores de macros frágiles por un agente que se adapta a cambios de layout gracias a su comprensión visual.
- Generación de datos de entrenamiento para agentes GUI: al desplegarse en un Mac con MLX, puede explorar aplicaciones y producir trayectorias que alimenten la siguiente ronda de co-evolución datos-modelo, tal como describe la metodología Sico.
- Prototipado rápido de agentes en hardware Apple Silicon: desarrolladores que trabajan en un Mac pueden cargar esta versión de 1,88 GB y validar flujos de agente sin acceso a GPU NVIDIA, reduciendo el ciclo de iteración.
- Investigación en interacción humano-ordenador: el modelo sirve como sujeto de estudio para analizar cómo los agentes interpretan y actúan sobre interfaces móviles, con la ventaja de que el contexto de 262.144 tokens permite mantener historiales largos de pasos previos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización medidas contra la referencia BF16 en GPU completa (control de auto-KL de 0,000000). No se han publicado resultados de benchmarks de tarea (AndroidWorld u otros) en la información disponible para esta versión cuantizada.

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% | - |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% | - |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% | - |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% | - |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,88 GB de pesos en 4-bit, más overhead de activaciones y del encoder de visión en BF16; el consumo real de memoria unificada dependerá del runtime MLX.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores); el modelo está empaquetado específicamente para MLX, no para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño de 1,88 GB es compatible con configuraciones de memoria unificada de 8 GB o superiores.
- Opciones de despliegue: runtime MLX que soporte `microsoft/Sico-GUI-2B`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-4bit (esta ficha) | 2,21B | 262.144 | MLX 4-bit | MIT | Hugging Face |
| Sico-GUI-2B (original) | 2B | 262.144 | BF16 | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | no disponible | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | no disponible | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento de tarea comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio (texto general, código, matemáticas) no está documentado y probablemente sea limitado.
- Al ser un agente que emite acciones sobre un dispositivo real, existe riesgo de acciones erróneas o destructivas si no se valida la salida antes de ejecutarla; conviene usar entornos sandbox o confirmación humana en pasos críticos.
- La cuantización 4-bit introduce divergencia respecto al BF16: KL de 0,044413 en WikiText-2 y 0,064657 en Chat, con top-1 del 88,77% y 89,16% respectivamente; para aplicaciones sensibles a la precisión puede ser preferible la versión 6-bit u 8-bit.
- Los idiomas soportados no están documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- El modelo se publicó en diciembre de 2026 y cuenta con 68 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del agente en producción.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Cuantización 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de código: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de cuantización Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
