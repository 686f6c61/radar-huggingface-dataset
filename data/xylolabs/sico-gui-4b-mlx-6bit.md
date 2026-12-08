# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal microsoft/Sico-GUI-4B, un agente GUI especializado en Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version, publicada por Xylolabs, convierte los pesos a formato MLX con cuantizacion de 6 bits, manteniendo el codificador visual en BF16, lo que permite ejecutar el modelo en hardware Apple Silicon con una perdida de fidelidad muy reducida respecto al original.

El modelo base deriva de Qwen3.5-4B y ha sido afinado a lo largo de siete rondas de co-evolucion datos-modelo, un enfoque en el que las trayectorias de interaccion del agente alimentan la siguiente generacion de datos de entrenamiento. Con 4.539 millones de parametros y una ventana de contexto de 262.144 tokens, esta pensado para gestionar tareas de varios pasos sobre interfaces moviles con historial extenso de pantallas y resumenes de pasos previos.

La relevancia de esta ficha radica en que combina dos piezas poco habituales: un agente GUI de tamano medio (4B) con contexto muy largo y una cuantizacion de 6 bits optimizada que conserva el 96,45% de acuerdo top-1 con el modelo BF16 de referencia, con solo 4,08 GB de pesos. Esto lo hace viable en equipos de consumo con memoria unificada, algo impensable para el modelo completo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX), codificador visual en BF16; existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 4,1 GB de repositorio |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de llamada a herramienta con accion JSON etiquetada en XML |
| Desarrollador del modelo base | Microsoft Sico |
| Desarrollador de la cuantizacion | Xylolabs |
| Fecha de publicacion | 5 de diciembre de 2026 |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un codificador visual con el backbone de lenguaje de Qwen3.5-4B. Recibe como entrada la tarea en texto, la captura de pantalla actual y resumenes de los pasos anteriores, y genera primero un bloque de razonamiento con resumen del paso, seguido de una unica llamada a herramienta cuyo argumento es una accion JSON envuelta en etiquetas XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el entorno, genera trayectorias, actualiza el State Machine Graph (SMG) de cada aplicacion y produce tareas de correccion y cobertura que alimentan la siguiente iteracion.

La cuantizacion de Xylolabs aplica un esquema de 6 bits con refit OBS y Gauss-Seidel en dos pasadas sobre la matriz H completa, manteniendo el codificador visual en BF16. Segun la model card, todas las metricas se miden contra la referencia BF16 en GPU completa con un control de auto-KL de 0,000000. Esta variante de 6 bits alcanza una KL de 0,004768 en WikiText-2 y 0,005332 en el conjunto de chat, con un acuerdo top-1 del 96,45% y 96,33% respectivamente, muy por encima de las variantes de 3 y 4 bits del mismo autor.

## Capacidades

- Percepcion visual de interfaces moviles: interpreta capturas de pantalla de Android y localiza elementos interactivos.
- Generacion de acciones estructuradas: emite llamadas a herramienta con acciones JSON (tap, type, scroll, navigate, answer) etiquetadas en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y resumen de paso antes de cada accion, lo que facilita la trazabilidad.
- Soporte de tool calling / function calling: el formato de salida esta disenado explicitamente para invocar herramientas del entorno.
- Comportamiento agentico: planifica y ejecuta tareas de extremo a extremo sobre el telefono, manteniendo resumenes de pasos previos en contexto.
- Contexto largo: 262.144 tokens permiten arrastrar historial extenso de pantallas y resumenes sin truncar.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito: la salida incluye bloque de razonamiento previo a la accion.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede recibir una instruccion en lenguaje natural ("reserva una mesa en esta app") y ejecutar la secuencia de taps, scrolls y entradas de texto necesarias, gracias a su capacidad de percibir la pantalla y emitir acciones estructuradas paso a paso.
- Testing automatizado de aplicaciones moviles: integrado en pipelines de QA, el agente puede recorrer flujos de la app, verificar estados y generar trayectorias reproducibles que sirvan como casos de prueba, aprovechando el contexto de 262.144 tokens para mantener el historial completo de la sesion.
- Asistencia a usuarios con dificultades de accesibilidad: el modelo puede actuar como capa de intermediacion que traduce instrucciones verbales en acciones concretas sobre la interfaz, emitiendo resumenes de cada paso para que el usuario siga el proceso.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente sirven para alimentar el bucle de co-evolucion datos-modelo descrito en el paper de Sico, ampliando el State Machine Graph de cada aplicacion.
- Investigacion en agentes GUI: al ser una cuantizacion ligera (4,08 GB) ejecutable en Apple Silicon, permite experimentar con agentes moviles en portatiles sin acceso a GPU de datacenter.
- Prototipado rapido en local: desarrolladores que quieran validar un flujo de agente GUI antes de desplegarlo en produccion pueden usar esta variante MLX de 6 bits en un Mac con memoria unificada suficiente, con una fidelidad cercana al BF16.
- Automatizacion de tareas repetitivas en dispositivos de prueba: granjas de dispositivos Android pueden usar el agente para ejecutar rutinas de configuracion o verificacion, con la ventaja de que el modelo cabe en un solo equipo.

## Benchmarks y rendimiento

La model card de la cuantizacion incluye metricas de fidelidad frente al modelo BF16 de referencia (no benchmarks de tarea como AndroidWorld, que no se detallan en la informacion disponible):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6 bits | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs 4 bits | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs 3 bits | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| Xylolabs 8 bits | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

No se han publicado resultados de benchmarks de tarea (como AndroidWorld) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,08 GB de pesos en 6 bits, mas overhead de runtime MLX y cache KV; con contexto largo el consumo crece de forma significativa.
- GPU recomendadas: Apple Silicon con memoria unificada (M1 Pro o superior con al menos 16 GB); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas convencionales por el formato MLX.
- Opciones de despliegue: runtime MLX (libreria mlx); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-4B-MLX-6bit (esta ficha) | 4,54B | 262.144 | MLX safetensors 6 bits | MIT | Cuantizacion de Xylolabs, 96,45% top-1 vs BF16 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | safetensors BF16 | MIT | Modelo base original de Microsoft |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4,54B | 262.144 | MLX safetensors 8 bits | MIT | Mayor fidelidad (98,14% top-1), 5,14 GB |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4,54B | 262.144 | MLX safetensors 4 bits | MIT | Menor tamano (3,25 GB), 90,58% top-1 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: como agente GUI, puede emitir acciones incorrectas o inventar elementos de la pantalla; la model card no documenta tasas de fallo.
- Limitaciones de contexto o idioma: aunque el contexto es de 262.144 tokens, no se especifican los idiomas soportados; el uso en produccion con historiales muy largos incrementa el consumo de memoria.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; conviene revisar los terminos del modelo base microsoft/Sico-GUI-4B y de Qwen3.5-4B.
- Caveat de cuantizacion: la variante de 6 bits pierde aproximadamente un 3,5% de acuerdo top-1 frente al BF16; para tareas criticas puede ser preferible la variante de 8 bits.
- Dependencia de runtime: el formato MLX limita el despliegue a hardware Apple; no es portable a GPU NVIDIA sin reconversion.
- Fecha de publicacion futura: el repositorio esta fechado en diciembre de 2026, lo que puede afectar a la madurez del ecosistema de herramientas alrededor del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- AndroidWorld: https://github.com/google-research/android_world
- Publicacion Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
