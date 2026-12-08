# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-0.8B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version concreta la publica Xylolabs y esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo base se construye sobre Qwen3.5-0.8B y se afina a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las interacciones del agente alimentan la siguiente generacion de datos de entrenamiento. Con 852.985.920 parametros y una longitud de contexto de 262.144 tokens, el modelo esta disenado para mantener el estado de tareas GUI largas con multiples pasos.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y ligera (0,70 GB en 4 bits) de un agente GUI de investigacion, lo que permite experimentar con automatizacion de Android en equipos de consumo Apple sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 4-bit) |
| Codificador de vision | BF16 (sin cuantizar) |
| Tamano del repo | 0,7 GB |
| Libreria | mlx |
| Modelo base | microsoft/Sico-GUI-0.8B |
| Fecha de publicacion | 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un LM decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen seguido de un bloque de tool call con una accion JSON etiquetada en XML. Se afino desde Qwen3.5-0.8B durante septiembre-noviembre de 2026 sobre 8 NVIDIA H20 (1,5 dias en total a lo largo de 7 rondas).

El entrenamiento sigue el paradigma de co-evolucion datos-modelo del proyecto Sico: en cada ronda, un modelo mas potente explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; de ahi se derivan tareas de correccion y cobertura y datos sinteticos de capacidad para la siguiente ronda, mientras el modelo se reafina sobre los datos acumulados.

Esta version de Xylolabs aplica una cuantizacion de 4 bits con un esquema de "2-pass full-H OBS & Gauss-Seidel refit" y mantiene el codificador de vision en BF16. Segun la model card, las metricas se miden frente a una referencia BF16 en GPU completa con un control de auto-KL de 0,000000.

## Capacidades

- Percepcion visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de razonamiento y resumen de cada paso antes de la accion.
- Tool calling / function calling mediante bloques JSON etiquetados en XML.
- Ejecucion de tareas GUI de extremo a extremo (navegacion por apps, formularios, busquedas).
- Respuesta a preguntas del usuario dentro del flujo de la tarea (accion answer).
- Gestion de contexto largo (262.144 tokens) para tareas con muchos pasos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible como capacidad separada; el modelo emite bloque de razonamiento por diseno.

## Casos de uso

- Automatizacion de pruebas en Android: el modelo puede recorrer una app emitiendo taps y scrolls sobre capturas reales, lo que permite generar flujos de prueba end-to-end sin guiones manuales, aprovechando su contexto de 262.144 tokens para tareas largas.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a acciones concretas sobre la interfaz.
- RPA movil ligera: sustituir scripts fragiles de coordenadas por un agente que razona sobre el estado visual de la app, adecuado porque el modelo esta afinado especificamente en el dominio GUI de Android.
- Investigacion en agentes GUI: servir como modelo de referencia pequeno (0,8B) para comparar tecnicas de co-evolucion datos-modelo y de cuantizacion en entornos academicos.
- Prototipado en portatiles Apple: al estar en formato MLX 4-bit (0,70 GB), permite iterar sobre pipelines de agente en un Mac sin GPU dedicada, reduciendo el coste de experimentacion.
- Extraccion de datos de pantallas: usar la accion answer para leer y resumir informacion visible en una app (por ejemplo, confirmaciones de pedido o estados de cuenta) dentro de un flujo automatizado.
- Despliegue en dispositivos de borde: por su tamano reducido, puede integrarse en entornos con memoria limitada donde un modelo mayor no cabria, siempre que se acepte la perdida de precision del 4 bits.

## Benchmarks y rendimiento

La model card del autor (Xylolabs) publica metricas de fidelidad de cuantizacion frente a la referencia BF16 en GPU completa, no benchmarks de tareas GUI:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

La model card menciona evaluacion de tasa de exito en AndroidWorld (116 tareas) para la familia Sico-GUI, pero los valores concretos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 0,7 GB para los pesos en 4 bits, mas overhead de runtime y del codificador de vision en BF16; en la practica, varios GB de memoria unificada para el contexto completo.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y posteriores) mediante MLX; no es un formato para GPU NVIDIA.
- GPU recomendadas: no aplica en el sentido tradicional; para el modelo base en BF16 se usaron 8 NVIDIA H20 en entrenamiento, pero la inferencia cuantizada esta pensada para Mac.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no es compatible directamente con CUDA sin conversion de formato.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-vlm) con soporte para microsoft/Sico-GUI-0.8B; vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MLX 4-bit | MIT | Variante cuantizada para Apple Silicon |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | BF16 (original) | MIT | Modelo base de referencia |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | MLX 8-bit | MIT | Mayor fidelidad (97,57% top-1), 1,00 GB |
| microsoft/Sico-GUI-2B | 2B | no disponible | no disponible | MIT | Version mayor de la misma familia |

No se dispone de datos de benchmarks de tareas comparables entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia medible frente a BF16 (KL de 0,063494 en WikiText-2 y top-1 del 86,38%), lo que puede degradar decisiones finas en tareas GUI.
- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio (texto general, codigo, matematicas) no esta validado y probablemente sea deficiente.
- Riesgo de alucinacion en la interpretacion de pantallas y en la eleccion de acciones; en automatizacion real conviene validar cada paso y disponer de mecanismos de recuperacion.
- No hay informacion sobre sesgos demograficos, linguisticos o de accesibilidad; debe evaluarse en el contexto de despliegue.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue.
- La licencia MIT permite uso comercial, pero se hereda del modelo base; conviene revisar las condiciones de microsoft/Sico-GUI-0.8B y de Qwen3.5-0.8B.
- El formato MLX limita el despliegue a hardware Apple; para entornos CUDA seria necesaria una conversion.
- Las metricas publicadas miden fidelidad de cuantizacion, no exito en tareas; no deben interpretarse como rendimiento de agente.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
