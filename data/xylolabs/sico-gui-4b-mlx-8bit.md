# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo multimodal Sico-GUI-4B de Microsoft Research. Se trata de un agente GUI para Android que recibe como entrada texto (la tarea del usuario), una captura de pantalla y resumenes de pasos previos, y emite razonamiento mas una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer). La version original deriva de Qwen3.5-4B y se ha afinado durante siete rondas de un proceso de co-evolucion datos-modelo propio del proyecto Sico.

El modelo base tiene 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, lo que permite mantener en memoria historiales largos de interaccion con la interfaz movil. Esta variante concreta esta publicada por Xylolabs, cuantizada con el metodo OBS dejando el codificador de vision en BF16, y pensada para ejecutarse con `mlx-lm` y `mlx-vlm` sobre hardware Apple Silicon.

Su relevancia actual radica en que permite desplegar un agente GUI multimodal de 4B en equipos locales con Apple Silicon, con una perdida de fidelidad muy reducida respecto a BF16 segun las metricas KL publicadas por el cuantizador, y con licencia MIT, lo que facilita su integracion en prototipos y productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-4B |
| Parametros totales | 4B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (OBS) sobre pesos; codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (formato cuantizado MLX) |

Datos adicionales de la ficha: tamano del repositorio de 5,2 GB, biblioteca `mlx`, pipeline `image-text-to-text`, 273 descargas y 0 likes en el momento de redactar. El modelo base es `microsoft/Sico-GUI-4B` (revision `4761338ce00b`).

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un LM decoder-only multimodal que combina un codificador de vision con un decodificador de texto, afinado desde Qwen/Qwen3.5-4B. Su entrenamiento se enmarca en el proyecto Sico de Microsoft Research, que propone un bucle cerrado de co-evolucion datos-modelo: en cada ronda, un modelo mas fuerte genera trayectorias que alimentan un grafo de estados por aplicacion (State Machine Graph, SMG), y ese grafo produce nuevas tareas de correccion y cobertura, ademas de datos sinteticos de capacidades. El resultado se usa para afinar el modelo en la siguiente ronda.

El proceso consta de siete rondas realizadas entre octubre y noviembre de 2026, con 3,4 dias totales de computo en 8 x NVIDIA H20. La salida del modelo sigue un esquema estructurado: primero un bloque de razonamiento y un resumen de paso, y despues exactamente una llamada a herramienta con la accion en JSON etiquetada en XML.

La cuantizacion disponible aqui es responsabilidad de Xylolabs: pesos MLX de 8 bits generados con OBS a partir del checkpoint original. El codificador de vision se mantiene en BF16 sin cuantizar. Segun las mediciones publicadas por el autor de la cuantizacion, el fichero ocupa 5,14 GB y obtiene una KL de 0,001266 frente a BF16 en WikiText-2 con un 98,14 % de coincidencia top-1, y una KL de 0,001087 con un 98,24 % de top-1 en texto reservado (held-out).

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y decide acciones sobre la interfaz.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer, serializadas como JSON etiquetado en XML.
- Razonamiento explicito: produce un bloque de razonamiento y un resumen de paso antes de la llamada a herramienta.
- Comprension de imagen mas texto (image-text-to-text) con historial de pasos previos resumido.
- Llamada a herramientas (*tool calling*) como mecanismo principal de actuacion.
- Planificacion multi-paso: mantiene el estado de la tarea a traves de los resumenes de pasos anteriores.
- Contexto largo de hasta 262.144 tokens para trazas extensas de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrerse una app a partir de capturas y emitir acciones tap/type/scroll para completar flujos de prueba sin necesidad de scripts fragiles basados en selectores.
- Asistente de accesibilidad en el movil: dado un objetivo en texto, el agente observa la pantalla y ejecuta la secuencia de acciones para completar tareas repetitivas de navegacion.
- Agente de automatizacion local en macOS con Apple Silicon: gracias a la version MLX 8 bits se puede ejecutar en un Mac sin GPU dedicada y sin salida a la nube, lo que sirve para prototipado y evaluacion de agentes GUI.
- Generacion de trazas de entrenamiento: las interacciones del agente pueden almacenarse y reutilizarse como datos para reentrenamiento o para construir un SMG de la aplicacion, encajando con el enfoque de co-evolucion datos-modelo del proyecto Sico.
- Evaluacion de frameworks de agentes GUI: el modelo proporciona un punto de partida ligero (4B) y con licencia MIT para probar harness de agentes, estrategias de reintento y politicas de resumen de pasos.
- Automatizacion de tareas administrativas en el navegador movil: rellenar formularios, buscar informacion y responder con un resultado usando la accion `answer` al final del flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (AndroidWorld u otros) en la informacion disponible; la model card menciona la evaluacion sobre AndroidWorld (116 tareas) pero no muestra la tabla de resultados en el texto proporcionado. Si se incluyen las metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8 bits (este modelo) | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |
| Xylolabs MLX 6 bits | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 4 bits | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3 bits | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |

Las mediciones se realizaron en NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando con BF16. La columna Ans7 figura como vacia en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 5,2 GB y el fichero cuantizado de referencia 5,14 GB, por lo que el espacio en disco es de al menos ~5,2 GB.
- Al ser un formato MLX, la via de despliegue principal es Apple Silicon (chips M-series con memoria unificada); no es ejecutable por `llama.cpp` ni vLLM sin conversion previa.
- Conviene reservar memoria unificada suficiente para los 5,14 GB de pesos mas el estado KV para 262.144 tokens de contexto; el valor exacto de VRAM/RAM no esta disponible en la informacion proporcionada.
- Opciones de despliegue documentadas: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-8bit --prompt "Hello"`). Existe una guia de ejecucion en el Model Zoo de Xylolabs y el repositorio `Neywa-Labs/mlx-vlm`.
- Latencia y throughput no disponibles.
- No se proporciona informacion sobre ejecucion en GPUs NVIDIA o AMD consumidoras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-8bit (este) | 4B | 262.144 | MIT | MLX safetensors 8 bits | Cuantizacion de Sico-GUI-4B para Apple Silicon |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | no disponible | Modelo base en BF16, agente GUI Android |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MIT | MLX safetensors 6 bits | Menor tamano (4,08 GB), algo peor fidelidad |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MIT | MLX safetensors 4 bits | Menor tamano (3,25 GB), perdida mayor (90,58 % top-1) |

No hay datos de modelos no pertenecientes a la familia Sico-GuI en la informacion proporcionada para comparar rendimiento en tareas GUI.

## Limitaciones y advertencias

- La evaluacion completa de tareas (AndroidWorld) no aparece en la informacion disponible; el rendimiento real en tareas GUI debe medirse por el usuario.
- Al ser una cuantizacion de 8 bits, se introduce una deriva menor pero no nula respecto a BF16 (KL de 0,0013 en WikiText-2); en tareas sensibles a acciones estructuradas conviene verificar la tasa de acierto de acciones.
- El codificador de vision permanece en BF16, por lo que parte del espacio y parte del coste computacional no se reduce con la cuantizacion.
- Formato MLX: no es directamente portable a entornos CUDA ni a ecosistemas como vLLM o llama.cpp sin conversion.
- El modelo esta especializado en GUI de Android; no se recomienda para tareas generales de texto o vision fuera de ese dominio.
- No se especifican los idiomas soportados, lo que limita las garantias multilingues.
- No se documentan sesgos conocidos ni politica de mitigacion de alucinaciones en la informacion disponible.
- La licencia MIT permite uso comercial, pero el usuario debe evaluar de forma independiente la idoneidad para produccion (automatizacion de acciones en dispositivos reales conlleva riesgos de seguridad).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit)
- [Modelo base microsoft/Sico-GUI-4B](https://huggingface.co/microsoft/Sico-GUI-4B)
- [Coleccion de modelos Sico-GUI](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
- [Sico-GUI-0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B)
- [Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B)
- [Sico-GUI-9B](https://huggingface.co/microsoft/Sico-GUI-9B)
- [Model Zoo run guide (Xylolabs)](https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-8bit/)
- [Repositorio Neywa-Labs/mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Paper Sico-GUI (PDF)](https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf)
- [Harness Sico-GUI (GitHub)](https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui)
- [Repositorio Sico (GitHub)](https://github.com/microsoft/Sico)
- [Publicacion Microsoft Research sobre agentic evolution](https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/)
- [AndroidWorld (benchmark)](https://github.com/google-research/android_world)
- [Xylolabs Sico-GUI-4B-MLX-3bit](https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit)
- [Xylolabs Sico-GUI-4B-MLX-4bit](https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit)
- [Xylolabs Sico-GUI-4B-MLX-6bit](https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit)
