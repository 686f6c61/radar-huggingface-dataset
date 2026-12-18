# Shaikwasif/UI-TARS-1.5-7B

## Resumen
UI-TARS-1.5-7B es un agente multimodal de codigo abierto orientado a la interaccion con interfaces graficas (GUI), videojuegos y entornos virtuales. Desarrollado por ByteDance (proyecto UI-TARS, Seed), el modelo se construye sobre un modelo de lenguaje y vision de 8.292.166.656 parametros y se distribuye en este repositorio bajo el identificador Shaikwasif/UI-TARS-1.5-7B con licencia Apache 2.0.

El modelo resuelve la tarea de percepcion y actuacion sobre pantallas: recibe una captura de imagen junto con instrucciones en lenguaje natural y produce acciones (clics, escritura, desplazamiento) razonadas. Su principal innovacion es la integracion de razonamiento habilitado por aprendizaje por refuerzo (RL), de modo que el modelo razona antes de actuar, lo que mejora el rendimiento en escalado en tiempo de inferencia.

Es relevante ahora porque la version 1.5 reporta resultados de estado del arte en benchmarks de uso de ordenador, navegador y telefono (OSWorld, Windows Agent Arena, WebVoyager, Android World) y en capacidades de grounding visual (ScreenSpot-V2, ScreenSpotPro), superando a sistemas propietarios como OpenAI CUA y Claude 3.7 en varias de estas pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen2.5-VL (tag `qwen2_5_vl`), con razonamiento mediante RL |
| Parametros totales | 8.292.166.656 (~8,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 33,2 GB) |

## Arquitectura y entrenamiento
UI-TARS-1.5 se presenta como un agente multimodal construido sobre un modelo de vision y lenguaje. Segun la model card, se apoya en la arquitectura fundacional descrita en el paper arXiv:2501.12326 e integra razonamiento avanzado habilitado por aprendizaje por refuerzo, lo que permite al modelo razonar sus pensamientos antes de ejecutar una accion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas como RLHF o DPO mas alla de la mencion al RL.

El modelo se distribuye en formato transformers con pesos safetensors y esta etiquetado como compatible con text-generation-inference y endpoints. La model card menciona explicitamente el escalado en tiempo de inferencia (inference-time scaling) como mecanismo para mejorar el rendimiento, y compara variantes con y sin razonamiento (thought) en tareas de Minecraft. No se proporcionan detalles adicionales sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Percepcion visual de capturas de pantalla y generacion de acciones sobre interfaces graficas (clics, escritura, navegacion).
- Razonamiento previo a la accion (modo con pensamiento) habilitado por RL, con escalado en tiempo de inferencia.
- Grounding visual: localizacion de elementos de interfaz en imagenes (evaluado en ScreenSpot-V2 y ScreenSpotPro).
- Uso de ordenador (computer use), navegador web y telefono movil (Android).
- Interaccion con videojuegos y entornos virtuales (Poki, Minecraft).
- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: si, orientado a tareas GUI multi-paso (los benchmarks se evaluan con 50 y 100 pasos).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso
- Automatizacion de escritorio y tareas de computer use: el modelo puede recibir capturas de pantalla y ejecutar secuencias de acciones sobre aplicaciones de escritorio; es adecuado porque su evaluacion en OSWorld (42,5 con 100 pasos) y Windows Agent Arena (42,1 con 50 pasos) demuestra competencia en entornos reales de escritorio.
- Agentes de navegacion web: puede operar sitios web de forma autonoma; su resultado en WebVoyager (84,8) y Online-Mind2Web (75,8) lo respalda para tareas de rellenado de formularios, busqueda y extraccion de informacion.
- Automatizacion de moviles Android: con 64,2 en Android World, es adecuado para pruebas de aplicaciones moviles y automatizacion de flujos en dispositivos.
- Testing de interfaces de usuario en CI/CD: el modelo puede actuar como agente de pruebas exploratorias sobre builds de aplicaciones, detectando elementos mediante grounding visual (94,2 en ScreenSpot-V2).
- Agentes para videojuegos y entornos simulados: su rendimiento en tareas de Poki y Minecraft lo hace util para investigacion en agentes que juegan y para generacion de datos de interaccion.
- Asistentes de accesibilidad: puede interpretar la pantalla y ejecutar acciones guiadas por instrucciones en lenguaje natural para usuarios con dificultades motoras.
- Investigacion en agentes multimodales: como modelo abierto Apache 2.0, sirve de base para experimentar con razonamiento en tiempo de inferencia y RL aplicado a agentes.

## Benchmarks y rendimiento

**Evaluacion de benchmarks online**

| Tipo | Benchmark | UI-TARS-1.5 | OpenAI CUA | Claude 3.7 | SOTA previo |
|---|---|---|---|---|---|
| Computer Use | OSWorld (100 pasos) | 42,5 | 36,4 | 28 | 38,1 (200 pasos) |
| Computer Use | Windows Agent Arena (50 pasos) | 42,1 | - | - | 29,8 |
| Browser Use | WebVoyager | 84,8 | 87 | 84,1 | 87 |
| Browser Use | Online-Mind2Web | 75,8 | 71 | 62,9 | 71 |
| Phone Use | Android World | 64,2 | - | - | 59,5 |

**Evaluacion de capacidad de grounding**

| Benchmark | UI-TARS-1.5 | OpenAI CUA | Claude 3.7 | SOTA previo |
|---|---|---|---|---|
| ScreenSpot-V2 | 94,2 | 87,9 | 87,6 | 91,6 |
| ScreenSpotPro | 61,6 | 23,4 | 27,7 | 43,6 |

**Poki Game**

La model card reporta una tabla comparativa en 14 juegos de Poki. UI-TARS-1.5 obtiene 100,00 en todos los juegos listados (2048, cubinko, energy, free-the-key, Gem-11, hex-frvr, Infinity-Loop, Maze:Path-of-Light, shapes, snake-solver, wood-blocks-3d, yarn-untangle, laser-maze-puzzle, tiles-master), frente a valores inferiores de OpenAI CUA y Claude 3.7 (por ejemplo, 31,04 y 43,05 en 2048, respectivamente). Esta tabla debe interpretarse con cautela porque los resultados perfectos en todos los juegos son inusuales y no se acompana de metodologia detallada.

**Minecraft**

La model card incluye una tabla comparativa con VPT y DreamerV3 para tareas como Mine Blocks (oak_log), pero el contenido proporcionado esta truncado y no permite extraer todos los valores. Se indica que el modelo se evalua en variantes con y sin razonamiento (thought).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 8,3 mil millones de parametros, la inferencia en precision completa (bf16/fp16) requiere aproximadamente 16-17 GB solo para pesos, mas memoria para el procesador de vision y el contexto; en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano, cabria en GPUs con 24 GB (por ejemplo, RTX 3090/4090) en bf16, y en GPUs de 8-12 GB con cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles segun los tags del repositorio. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-TARS-1.5-7B | ~8,3 B | no disponible | OSWorld 42,5; ScreenSpotPro 61,6 | Apache 2.0 | Hugging Face |
| OpenAI CUA | no disponible | no disponible | OSWorld 36,4; WebVoyager 87 | propietaria | API de OpenAI |
| Claude 3.7 | no disponible | no disponible | OSWorld 28; WebVoyager 84,1 | propietaria | API de Anthropic |

Los modelos comparables en la misma categoria (agentes de computer use) son en su mayoria propietarios y no publican numero de parametros ni contexto. No se dispone de datos de otros agentes GUI abiertos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo de vision y lenguaje aplicado a acciones GUI, puede producir coordenadas o acciones incorrectas ante capturas ambiguas.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto original UI-TARS de ByteDance y de los modelos base (Qwen2.5-VL) antes de desplegar en produccion.
- Caveats para produccion: los resultados de la tabla de Poki (100,00 en todos los juegos) y el truncado de la tabla de Minecraft sugieren que la evaluacion publicada puede no ser exhaustiva; se recomienda validacion propia. El repositorio aparece con 0 descargas y 0 likes y fue creado en 2026-12-18, por lo que se trata de una copia o redistribucion de terceros (Shaikwasif) y no del repositorio oficial de ByteDance; conviene contrastar con la fuente original.
- El tamano del repositorio (33,2 GB) es muy superior al esperado para pesos de 8,3 B en bf16, lo que puede indicar la presencia de checkpoints adicionales o ficheros no documentados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Shaikwasif/UI-TARS-1.5-7B
- Blog oficial UI-TARS-1.5: https://seed-tars.com/1.5/
- Paper fundacional: https://arxiv.org/abs/2501.12326
- Codigo: https://github.com/bytedance/UI-TARS
- Aplicacion de escritorio: https://github.com/bytedance/UI-TARS-desktop
- Papers de benchmarks citados: https://arxiv.org/abs/2404.07972, https://arxiv.org/abs/2409.08264, https://arxiv.org/abs/2401.13919, https://arxiv.org/abs/2504.01382, https://arxiv.org/abs/2405.14573, https://arxiv.org/abs/2410.23218, https://arxiv.org/abs/2504.07981
- Video de demostracion GUI: https://huggingface.co/datasets/JjjFangg/Demo_video/resolve/main/GUI_demo.mp4
- Video de demostracion de juego: https://huggingface.co/datasets/JjjFangg/Demo_video/resolve/main/Game_demo.mp4
