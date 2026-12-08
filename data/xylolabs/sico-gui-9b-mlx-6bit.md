# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Sico-GUI-9B de Microsoft Research, convertida a formato MLX por Xylolabs para su ejecucion eficiente en hardware Apple Silicon. El modelo original es un agente de interfaz grafica (GUI) especializado en Android: observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Se trata de un modelo decoder-only multimodal de 9.409 millones de parametros, derivado de Qwen3.5-9B y afinado a lo largo de siete rondas de co-evolucion datos-modelo.

La relevancia de esta version cuantizada radica en que reduce el peso de los pesos de aproximadamente 18 GB en BF16 a 8,19 GB, manteniendo una fidelidad muy alta respecto a la referencia completa: una divergencia KL de 0,003467 en WikiText-2 y un 97,21 % de acuerdo top-1. Esto permite desplegar un agente GUI de 9B en equipos con memoria unificada moderada, algo inviable con los pesos completos en muchos entornos de desarrollo.

El modelo conserva la ventana de contexto de 262.144 tokens del original y la licencia MIT, lo que facilita su uso comercial. La cuantizacion emplea una tecnica de reconstruccion OBS con refit Gauss-Seidel en dos pasadas y mantiene el codificador visual en BF16 para preservar la calidad de la percepcion de pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 6-bit; tamano del repo 8,2 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera como salida un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-9B y fue afinado por Microsoft Sico durante octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20, con un total de 4,5 dias de computo repartidos en siete rondas.

El entrenamiento sigue el paradigma de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora y genera trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, produciendo nuevas tareas y datos de entrenamiento para la siguiente iteracion. Esta version de Xylolabs aplica una cuantizacion de 6 bits con reconstruccion OBS de dos pasadas y refit Gauss-Seidel, manteniendo el codificador visual en BF16. Las metricas de fidelidad se miden contra la referencia BF16 completa en GPU, con un control de auto-KL de 0,000000.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento y resumen de cada paso antes de la accion.
- Ejecucion de tareas de interfaz de extremo a extremo de forma autonoma (agente GUI).
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Contexto largo de 262.144 tokens para mantener el historial de pasos y resumenes previos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y scrolls sobre capturas reales, sirviendo como agente de QA que valida rutas de navegacion sin guiones escritos a mano.
- Asistencia a usuarios con movilidad reducida: dado que observa la pantalla y ejecuta acciones en su nombre, puede completar tareas cotidianas (configurar ajustes, rellenar formularios) a partir de una instruccion en lenguaje natural.
- Automatizacion de tareas repetitivas en el telefono: el contexto de 262.144 tokens permite mantener el historial completo de pasos y resumenes, de modo que tareas largas de varias pantallas no pierden el estado.
- Investigacion en agentes GUI: al estar bajo licencia MIT y en formato MLX, es adecuado para experimentar con co-evolucion datos-modelo y evaluar agentes en AndroidWorld en equipos Apple Silicon.
- Despliegue en estaciones de trabajo con memoria unificada: los 8,19 GB en 6 bits permiten ejecutar el agente en un Mac con 16-24 GB de memoria unificada, algo imposible con los pesos BF16 completos.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias etiquetadas de acciones sobre capturas, utiles para entrenar o evaluar otros agentes de interfaz.
- Prototipado rapido de automatizacion movil: la licencia MIT y el formato MLX facilitan integrar el agente en pipelines internos de desarrollo sin restricciones de uso comercial.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 completa en GPU (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (por ejemplo, tasa de exito en AndroidWorld) para esta version cuantizada; la model card del modelo base menciona evaluacion en AndroidWorld (116 tareas) pero el texto proporcionado queda truncado antes de incluir las cifras.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 8,2 GB solo para pesos; con overhead de contexto y codificador visual en BF16, prever 10-12 GB en funcion de la longitud de contexto.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M1 Pro/Max, M2 Pro/Max/Ultra, M3/M4 Pro/Max); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en equipos de consumo: si, en Mac con 16 GB o mas de memoria unificada; con 8 GB resulta ajustado por el contexto.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-6bit (este) | 9,4B | 262.144 | MLX 6-bit, 8,19 GB | MIT | Cuantizacion de Xylolabs; 97,21 % top-1 vs BF16 |
| Sico-GUI-9B-MLX-4bit | 9,4B | 262.144 | MLX 4-bit, 6,57 GB | MIT | Menor tamano, 92,18 % top-1 vs BF16 |
| Sico-GUI-9B-MLX-8bit | 9,4B | 262.144 | MLX 8-bit, 10,43 GB | MIT | Mayor fidelidad (98,39 % top-1), mas memoria |
| microsoft/Sico-GUI-9B (base) | 9B | 262.144 | safetensors BF16 | MIT | Referencia completa; requiere mucha mas memoria |

No se dispone en la informacion proporcionada de comparativas con otros agentes GUI de tamano similar (por ejemplo, de otras familias) en terminos de tasa de exito.

## Limitaciones y advertencias

- Es un modelo especializado en Android: su rendimiento fuera del dominio de interfaz movil (texto general, codigo, matematicas) no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en la identificacion de elementos de pantalla: puede emitir acciones sobre coordenadas o controles inexistentes si la captura es ambigua.
- La cuantizacion introduce una degradacion medible (KL de 0,003467 en WikiText-2, 97,21 % de acuerdo top-1); no es identica a la referencia BF16, lo que puede afectar a tareas de precision.
- Idiomas soportados no disponibles: verificar el comportamiento multilingue antes de desplegar en produccion.
- Dependencia de un runtime MLX compatible con la arquitectura Qwen3.5; no hay soporte para ecosistemas CUDA.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base Microsoft y de Qwen3.5-9B para uso comercial.
- El contexto de 262.144 tokens exige planificacion de memoria; contextos muy largos pueden superar la capacidad de equipos con 16 GB.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
