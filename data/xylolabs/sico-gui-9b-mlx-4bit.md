# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo microsoft/Sico-GUI-9B, un agente multimodal especializado en la automatizacion de interfaces graficas de Android. Lo desarrolla Xylolabs, que aplica su pipeline Tensix BFP-GPTQ sobre los pesos originales de Microsoft Sico, manteniendo el codificador visual en BF16 y cuantizando el resto del modelo. El resultado es un artefacto de 6,57 GB que puede ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo base, Sico-GUI-9B, es un transformer decoder-only multimodal (imagen + texto a texto) afinado a partir de Qwen3.5-9B por Microsoft Research. Su proposito es observar la pantalla de un telefono Android mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Cuenta con una ventana de contexto de 262.144 tokens y se entreno con un bucle de co-evolucion datos-modelo a lo largo de siete rondas.

La relevancia de esta version concreta radica en que permite desplegar un agente GUI de 9B parametros en un Mac con memoria unificada, sin GPU dedicada, a cambio de una degradacion medible pero contenida: la divergencia KL frente a la referencia BF16 es de 0,0275 en WikiText-2 y la coincidencia top-1 se mantiene en el 92,18%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 4 bits (MLX); la familia incluye variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 6,57 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un codificador visual con un LM de texto. En esta version cuantizada, el codificador visual se conserva en BF16 y el resto de los pesos se cuantiza a 4 bits mediante el pipeline Tensix BFP-GPTQ de Xylolabs, que emplea un refit de dos pasadas con OBS full-H y Gauss-Seidel. La entrada del agente esta compuesta por la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos; la salida es un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML.

El entrenamiento original de Microsoft se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas capaz explora tareas, genera trayectorias y enriquece el State Machine Graph (SMG) de cada aplicacion, lo que a su vez produce nuevas tareas y datos de entrenamiento para la siguiente iteracion. La cuantizacion de Xylolabs se valido midiendo la divergencia KL y la coincidencia top-1 frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de pensamiento y resumen de cada paso antes de la accion.
- Ejecucion de tareas de GUI de extremo a extremo de forma autonoma.
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Capacidad conversacional y de respuesta a preguntas dentro del contexto de la tarea GUI.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de pasos y resumenes acumulados.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recorre flujos de la app emitiendo taps y scrolls, y su salida estructurada permite registrar cada accion como asercion verificable en un pipeline de QA.
- Asistencia a usuarios con movilidad reducida: el modelo interpreta la pantalla y ejecuta la tarea dictada en lenguaje natural, gracias a su capacidad de percepcion visual y accion estructurada.
- RPA movil en entornos empresariales: sustitucion de scripts fragiles por un agente que se adapta a cambios de layout, apoyado en el razonamiento multi-paso y el contexto largo para tareas de muchas etapas.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente sirven para construir datasets de entrenamiento de otros modelos GUI, en linea con el enfoque de co-evolucion datos-modelo del proyecto.
- Despliegue en estaciones de trabajo Apple Silicon: la cuantizacion MLX de 4 bits permite ejecutar el agente en un Mac con memoria unificada para prototipado y demos sin GPU dedicada.
- Investigacion en agentes GUI: su licencia MIT y su tamano contenido lo hacen util para experimentar con tecnicas de planificacion y grounding visual en entornos controlados.
- Automatizacion de tareas repetitivas en el telefono: navegacion entre ajustes, rellenado de formularios o consultas de estado, con la accion answer para devolver resultados al usuario.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa (modelo base Sico-GUI-9B):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

El modelo base se evalua en AndroidWorld (116 tareas) mediante tasa de exito, con la puntuacion promediada sobre tres ejecuciones; los valores numericos concretos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 6,57 GB de pesos en 4 bits, mas overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de memoria unificada para contexto moderado.
- El formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4); no es directamente compatible con CUDA.
- En GPU NVIDIA, usar la version original microsoft/Sico-GUI-9B o cuantizaciones GGUF/AWQ equivalentes; el modelo completo en BF16 requiere del orden de 18-20 GB.
- Cabe en Mac con 16 GB o mas de memoria unificada; en configuraciones de 8 GB el margen es muy ajustado.
- Despliegue: runtime MLX (mlx-lm / mlx-vlm) para esta variante; vLLM, llama.cpp u Ollama para los pesos originales o convertidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9,4B | 262.144 | MLX safetensors | MIT | Agente GUI Android, cuantizado 4 bits |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors | MIT | Agente GUI Android, referencia BF16 |
| microsoft/Sico-GUI-4B | 4B | no disponible | safetensors | MIT | Agente GUI Android, menor tamano |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | safetensors | MIT | Agente GUI Android, edge |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: KL de 0,0275 y coincidencia top-1 del 92,18% frente a BF16, lo que puede traducirse en acciones erroneas en tareas GUI delicadas.
- El modelo esta especializado en Android; su rendimiento fuera de ese dominio (web, escritorio, otras plataformas) no esta validado.
- Riesgo de alucinacion en la interpretacion de capturas ambiguas o cambiantes, con posibilidad de emitir acciones sobre elementos incorrectos.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Dependencia de un runtime MLX que soporte la arquitectura Qwen3.5; la compatibilidad con versiones antiguas de mlx-lm/mlx-vlm no esta asegurada.
- El uso comercial esta permitido por la licencia MIT, pero la responsabilidad sobre acciones ejecutadas en dispositivos reales recae en el integrador.
- Modelo con muy pocas descargas (69) y sin likes en el momento de la ficha; tratar como artefacto reciente y validar antes de produccion.
- No se han publicado resultados de benchmarks de tareas en la informacion disponible para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Pipeline Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
