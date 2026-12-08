# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es una cuantización en 8 bits para MLX del modelo multimodal Sico-GUI-9B desarrollado por Microsoft Research. El modelo original es un agente de interfaz grafica (GUI agent) especializado en Android: observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Esta version concreta la publica Xylolabs, un tercero que aplica su propio pipeline de cuantizacion (encoder de vision en BF16 con refinamiento OBS y Gauss-Seidel en dos pasadas) para hacer el modelo ejecutable en hardware Apple Silicon mediante la libreria MLX.

El modelo base se construye sobre Qwen3.5-9B y se entrena mediante un bucle de co-evolucion datos-modelo a lo largo de siete rondas, en el que las trayectorias de interaccion del agente alimentan la generacion de nuevas tareas y datos de entrenamiento. Con 9.400 millones de parametros y una ventana de contexto de 262.144 tokens, esta pensado para razonamiento multi-paso sobre secuencias largas de interaccion con la interfaz.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada (10,43 GB) que mantiene una fidelidad muy alta respecto al modelo de referencia en BF16 (KL de 0,001109 sobre WikiText-2 y 98,39 % de acuerdo top-1), lo que permite desplegar un agente GUI de 9B en equipos con memoria unificada de gama alta en lugar de requerir GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto); base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Libreria de inferencia | MLX |
| Tamano del repositorio | 10,4 GB |
| Fecha de publicacion | 5 de diciembre de 2026 |
| Modelo base | microsoft/Sico-GUI-9B (commit 39b3cf47132f) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se inicializa desde Qwen3.5-9B y se afina durante siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas potente explora el entorno, produce trayectorias que enriquecen el grafo de maquinas de estado (SMG) de cada aplicacion y generan nuevas tareas de cobertura y correccion para la siguiente iteracion. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total.

Esta version cuantizada la produce Xylolabs con su pipeline Tensix: el encoder de vision se mantiene en BF16 y el resto de pesos se cuantiza a 8 bits mediante optimizacion OBS (Optimal Brain Surgeon) con refinamiento Gauss-Seidel en dos pasadas. El autor reporta metricas de divergencia KL medidas contra la referencia completa en BF16 con un control de auto-KL de 0,000000, lo que da una medida fiable de la perdida de fidelidad introducida por la cuantizacion.

## Capacidades

- Control de interfaz grafica en Android: emite acciones estructuradas de tap, type, scroll, navigate y answer sobre capturas de pantalla.
- Razonamiento multi-paso: genera un bloque de razonamiento y resumen de cada paso antes de la accion, lo que permite trazas auditables.
- Llamada a herramientas: la salida se estructura como un bloque de tool-call con JSON etiquetado en XML.
- Procesamiento de contexto largo: ventana de 262.144 tokens para mantener el historial completo de interacciones y resumenes de pasos previos.
- Comprension de imagen: encoder de vision en BF16 que interpreta capturas de pantalla de aplicaciones moviles.
- Capacidades de agente: ejecucion end-to-end de tareas de usuario sobre aplicaciones reales.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba definidos en lenguaje natural sobre la interfaz real, generando trazas de razonamiento y acciones que sirven como registro de la prueba.
- Agente de accesibilidad: para usuarios con dificultades motoras o visuales, el modelo puede interpretar la pantalla y ejecutar tareas como rellenar formularios, navegar menus o responder mensajes a partir de una instruccion en texto.
- Automatizacion de tareas repetitivas en movil: tareas como configurar ajustes, gestionar notificaciones o completar compras guiadas se pueden delegar al agente, que mantiene el contexto de la sesion gracias a la ventana de 262.144 tokens.
- Investigacion en agentes GUI: como modelo de referencia cuantizado para reproducir experimentos de co-evolucion datos-modelo en hardware Apple Silicon sin necesidad de GPU de datacenter.
- Generacion de datos sinteticos de interaccion: el modelo puede explorar aplicaciones y producir trayectorias que alimenten pipelines de entrenamiento de agentes, dado su diseno orientado a la recoleccion de experiencia.
- Prototipado en local para desarrolladores: con 10,43 GB de pesos en 8 bits, permite iterar sobre prompts y flujos de agente en un Mac con memoria unificada suficiente antes de escalar a despliegues mayores.
- Asistencia en soporte tecnico movil: el agente puede reproducir los pasos que describe un usuario para diagnosticar problemas en la interfaz de una aplicacion.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion reportadas por Xylolabs contra la referencia completa en BF16 (control de auto-KL de 0,000000):

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8 bits | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |
| Xylolabs 6 bits | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs 4 bits | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs 3 bits | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |

El modelo base reporta tasa de exito en AndroidWorld (116 tareas) como media de tres ejecuciones, pero el valor numerico no esta disponible en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: aproximadamente 10,4 GB solo para los pesos en 8 bits; anadir margen para el encoder de vision en BF16, cache KV y overhead del runtime MLX. Se recomienda un minimo de 16 GB de memoria unificada.
- Hardware objetivo: equipos Apple Silicon con MLX (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; en GPU NVIDIA de consumo requeriria conversion de formato previa.
- Opciones de despliegue: runtime MLX (mlx-lm y mlx-vlm); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-8bit (esta ficha) | 9,4B | 262.144 | Agente GUI Android, cuantizado MLX 8 bits | MIT | Hugging Face |
| Sico-GUI-9B (Microsoft) | 9B | 262.144 | Agente GUI Android, pesos completos | MIT | Hugging Face |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | Agente GUI Android, menor tamano | MIT | Hugging Face |
| Sico-GUI-2B (Microsoft) | 2B | no disponible | Agente GUI Android, despliegue ligero | MIT | Hugging Face |

La familia Sico-GUI incluye tambien una variante de 0,8B. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en control de interfaz Android; su uso fuera de ese dominio no esta validado y probablemente produzca resultados pobres.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir acciones JSON mal formadas o razonamientos que no se correspondan con el estado real de la pantalla, lo que en un agente GUI puede provocar acciones erroneas.
- Dependencia del runtime MLX: el formato de pesos no es portable directamente a ecosistemas CUDA; requiere conversion para otros backends.
- Idiomas: no se especifican los idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B del que deriva.
- Cuantizacion: aunque la perdida de fidelidad en 8 bits es muy baja (KL de 0,001109), en tareas de agente con acciones discretas un 1,6 % de desacuerdo top-1 puede traducirse en fallos de ejecucion; para produccion critica conviene validar contra la referencia BF16.
- Fecha de publicacion futura respecto a la mayoria de runtimes estables: verificar que la version de MLX instalada soporte la arquitectura de Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit/blob/main/BENCHMARKS.md
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Repositorio del pipeline de cuantizacion Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
