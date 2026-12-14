# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal Sico-GUI-0.8B desarrollado por Microsoft Research. El modelo original es un agente de GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version concreta, publicada por Xylolabs, reduce el peso a 0,66 GB para su uso en `mlx-lm` y `mlx-vlm` sobre hardware Apple Silicon.

El modelo base se construye sobre Qwen3.5-0.8B mediante un proceso de co-evolucion datos-modelo a lo largo de siete rondas de entrenamiento, en el que las trayectorias generadas por el agente alimentan la siguiente iteracion de datos. La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) y esta pensada para ejecutar tareas de automatizacion movil de extremo a extremo.

La relevancia de esta ficha radica en que combina dos tendencias: los agentes GUI multimodales de bajo coste y las cuantizaciones agresivas para inferencia local. Con 262.144 tokens de contexto y licencia MIT, es un candidato para prototipado de automatizacion Android en equipos de desarrollo con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 0,8B (modelo base); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), vision encoder en BF16 |
| Tamano del repo | 0,7 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-0.8B (a su vez fine-tune de Qwen/Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento del modelo original se realizo entre septiembre y noviembre de 2026 sobre 8 NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas potente explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y producen nuevas tareas y datos de correccion y cobertura para la siguiente iteracion.

Esta version concreta ha sido cuantizada por Xylolabs con el metodo OBS (Optimal Brain Surgeon) a 3 bits, manteniendo el codificador de vision en BF16. Segun la model card, las mediciones de precision se realizaron en una NVIDIA H200 con `mlx-lm` comparando contra BF16 sobre WikiText-2, datos de chat y texto reservado. No se detalla la composicion exacta del dataset de entrenamiento original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento multi-paso con resumen de pasos previos para mantener el estado de la tarea.
- Emision de llamadas a herramienta en formato JSON etiquetado en XML, apta para integracion con harness de ejecucion.
- Procesamiento conjunto de imagen y texto (image-text-to-text).
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona un bloque de razonamiento previo a la accion, con etiquetas think.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el agente observa la pantalla y ejecuta secuencias de tap, type y scroll para completar flujos como rellenar formularios o navegar menus, aprovechando su contexto de 262.144 tokens para mantener el estado entre pasos.
- Pruebas de regresion de aplicaciones moviles: integrado en un harness de CI, el modelo puede recorrer rutas de la app y verificar que las pantallas y acciones esperadas se alcanzan, emitiendo acciones estructuradas verificables.
- Prototipado de asistentes de accesibilidad: el modelo traduce una tarea en lenguaje natural a acciones concretas sobre la interfaz, util para construir asistentes que operen el telefono por el usuario.
- Investigacion en agentes GUI: al ser un modelo de 0,8B con licencia MIT y pesos MLX, sirve como banco de pruebas de bajo coste para experimentar con co-evolucion datos-modelo y evaluacion en AndroidWorld.
- Inferencia local en Mac: gracias a la cuantizacion a 3 bits (0,66 GB) y a `mlx-lm`/`mlx-vlm`, se puede ejecutar en portatiles Apple Silicon para demos y desarrollo sin GPU dedicada.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias etiquetadas que alimenten pipelines de entrenamiento de agentes mayores dentro del paradigma Sico.
- Extraccion de informacion de pantallas: dado que responde con un bloque de resumen y otro de accion, puede emplearse para describir el estado de una UI y decidir el siguiente paso en sistemas de automatizacion RPA.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (AndroidWorld u otros) para esta cuantizacion concreta; la model card del modelo base menciona evaluacion en AndroidWorld con 116 tareas, pero los valores numericos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,7 GB; en inferencia MLX el consumo es aproximadamente el tamano de los pesos mas overhead, por lo que cabe en menos de 2 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; las mediciones de precision se hicieron en NVIDIA H200 con `mlx-lm`, aunque el destino natural es hardware Apple.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-MLX-3bit (esta ficha) | 0,8B | 262.144 | MIT | MLX 3-bit | Cuantizacion agresiva, 0,66 GB |
| Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MIT | MLX 4-bit | Mejor fidelidad (86,38% top-1), 0,70 GB |
| Sico-GUI-0.8B (original) | 0,8B | 262.144 | MIT | safetensors BF16 | Referencia sin cuantizar |
| Sico-GUI-2B | 2B | no disponible | MIT | no disponible | Mayor capacidad, mas coste |

No se dispone de datos de benchmarks de tarea comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: la divergencia KL en WikiText-2 es 0,179535 frente a 0,001632 del 8-bit, y la coincidencia top-1 cae al 78,05%, lo que puede afectar a la precision de las acciones GUI.
- El modelo esta especializado en Android; su uso fuera de ese dominio (escritorio, web, otras plataformas) no esta validado en la informacion disponible.
- Riesgo de alucinacion en la generacion de acciones: una accion JSON mal formada o un tap sobre un elemento inexistente puede romper el flujo de automatizacion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin evaluacion adicional.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base Qwen3.5-0.8B y del dataset de entrenamiento original antes de un uso comercial.
- No se han publicado resultados de benchmarks de tarea para esta cuantizacion concreta, por lo que la idoneidad en produccion debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
