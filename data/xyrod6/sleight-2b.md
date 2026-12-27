# xyrod6/Sleight-2B

## Resumen

Sleight-2B es un modelo de vision-lenguaje de 2.000 millones de parametros afinado por el usuario xyrod6 sobre Qwen3.5-2B, disenado como agente de uso de ordenador (computer use) para macOS y Windows. Su tarea es leer el estado de la pantalla —bien como lista de controles obtenida de la API de accesibilidad, bien como captura de imagen— y decidir el siguiente paso de una tarea: que control pulsar, donde escribir texto o que atajo de teclado usar.

El modelo destaca por su eficiencia: el autor reporta 42 ms por paso en un Apple M5 Max y versiones cuantizadas desde 1,3 GB (GGUF Q4_K_M). Una caracteristica diferencial es que emite una senal de confianza que permite delegar los pasos dudosos en un modelo mayor ("planner"), lo que facilita montar un sistema en cascada local.

Es relevante ahora porque propone una alternativa open source y ligera (licencia Apache 2.0) a los agentes GUI propietarios, ejecutable en hardware de consumo. No obstante, en el momento de redactar esta ficha los pesos todavia no estan publicados: la model card indica que los archivos llegaran el 28 de diciembre de 2026, mientras que la pagina y el codigo de ejemplo ya estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (afinado sobre Qwen3.5-2B, modelo de vision-lenguaje; detalles de la arquitectura base no disponibles) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (2,7 GB), MLX 6-bit (2,2 GB, recomendada), MLX 4-bit (1,7 GB), GGUF Q8_0 (2,1 GB), GGUF Q4_K_M (1,3 GB); pesos completos en la carpeta principal |
| Idiomas soportados | ingles unicamente (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos), MLX, GGUF (con archivo mmproj de 0,7 GB para vision) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-2B, una base multimodal de tipo image-text-to-text. La model card no detalla la arquitectura interna del transformer, el numero de capas ni la longitud de contexto efectiva. El pipeline declarado en Hugging Face es image-text-to-text, por lo que el modelo acepta texto e imagen como entrada.

El entrenamiento se realizo sobre tres conjuntos de datos de macpaw-research: Screen2AX-Tree, Screen2AX-Task y UiPad. El autor indica que las preguntas de evaluacion se mantuvieron fuera del entrenamiento, aunque las 14 aplicaciones usadas en las pruebas si formaron parte de los datos. No se especifica el numero de tokens, el uso de RLHF, DPO u otras tecnicas de alineacion.

La innovacion mas destacable es el mecanismo de "pass": el modelo informa de su nivel de confianza y, por debajo del umbral (95 % por defecto, configurable), puede devolver la accion `planner` para que un modelo mayor resuelva ese paso. Ademas, el modelo trabaja en dos modos de lectura: estructura de accesibilidad (AXUIElement en macOS, UI Automation en Windows, traducida al esquema AX) y captura de pantalla.

## Capacidades

- Lectura de pantalla en dos modalidades: lista de controles de accesibilidad (rol y nombre) o captura de imagen.
- Prediccion de acciones discretas: click sobre un control, escritura de texto, pulsacion de atajo de teclado, marcado de tarea finalizada o derivacion a planner.
- Agente de GUI de un solo paso: el bucle multi-paso lo implementa el codigo del usuario (funcion `hand.run`).
- Estimacion de confianza por paso para enrutamiento entre modelos.
- Localizacion de elementos en capturas de pantalla (`hand.look`).
- Soporte nativo de ejecucion local en Apple silicon (MLX) y en Windows/Linux con NVIDIA (transformers).
- No se documentan capacidades de tool calling general, razonamiento matematico ni otros dominios fuera del control de interfaz.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el codigo lee los controles via AXUIElement, llama a `hand.next` y ejecuta clicks o atajos; con 42 ms por paso en Apple silicon cabe en el bucle interactivo.
- Automatizacion de escritorio en Windows: mediante UI Automation y el diccionario `WINDOWS` que traduce tipos de control al esquema AX, el modelo decide acciones sobre ventanas nativas.
- Asistencia de accesibilidad: como planificador de acciones para usuarios con movilidad reducida, traduciendo peticiones en lenguaje natural a clicks y atajos sobre la aplicacion activa.
- Enrutamiento en cascada con modelo planner: pasos con confianza inferior al 95 % se derivan a un LLM mayor, recortando coste y latencia en escritorios con hardware modesto.
- Agentes de prueba RPA sobre aplicaciones de escritorio: automatico de flujos internos (abrir notas, rellenar formularios) en entornos controlados, sustituyendo scripts fragiles por seleccion semantica de controles.
- Operacion de escritorio sin conexion: al ser un modelo de 1,3 GB en GGUF Q4_K_M, puede ejecutarse en portatiles sin GPU, lo que encaja en escenarios de privacidad donde no se puede salir a la nube.
- Investigacion en agentes GUI: linea base pequeña y abierta para comparar estrategias de lectura (arbol de accesibilidad frente a pixeles) con un modelo de 2B.

## Benchmarks y rendimiento

Datos publicados por el autor en su model card, medidos en formato de paso unico (no tarea completa):

| Metrica | Sleight-2B | Qwen3.5-2B (base) |
|---|---|---|
| Siguiente paso de tarea, 14 apps cotidianas | 92 % | 1 % |
| Elemento correcto en captura, mismas 14 apps | 93 % | no probado |
| Elemento correcto en captura, otras apps de macOS | 64 % | 48 % |
| Elemento correcto en captura, 10 programas, principalmente Windows | 69 % | no probado |

Ademas, con el mecanismo de confianza activo (umbral 95 %), sobre 700 pasos: 608 correctos, 27 incorrectos y 65 derivados al planner.

Rendimiento por version, segun el autor:

| Version | Tamano | Pasos correctos de 700 | Tiempo por paso |
|---|---|---|---|
| mlx-8bit | 2,7 GB | 651 | 42 ms |
| mlx-6bit (recomendada) | 2,2 GB | 652 | 42 ms |
| mlx-4bit | 1,7 GB | 655 | 45 ms |
| GGUF Q8_0 | 2,1 GB | 652 | 62 ms |
| GGUF Q4_K_M | 1,3 GB | 650 | 64 ms |

En la comparativa de localizacion de boton (1.469 peticiones en pantallas de apps reales de macOS) la model card cita Sleight-2B con 93 %, Skyfall 1.1 con 70 % y Qwen3.5-2B con 32 %.

## Requisitos de hardware

- VRAM estimada: no inferior a 1,3 GB para GGUF Q4_K_M; 2,2 GB para MLX 6-bit; 2,7 GB para MLX 8-bit. En capturas de imagen, anadir el mmproj de 0,7 GB en los GGUF.
- GPU recomendadas: Apple silicon (M5 Max medido por el autor, 42 ms/paso); tarjetas NVIDIA con pesos completos via transformers. No se publican cifras para A100, H100 ni RTX 4090.
- Compatibilidad con tarjetas de consumo: el tamano (1,3-2,7 GB) lo hace apto para GPUs de consumo de 4 GB o mas, aunque solo se publican tiempos de MLX en M5 Max.
- Despliegue: MLX-VLM en Mac; PyTorch + transformers + pillow en Windows/Linux con NVIDIA; llama.cpp para GGUF; Ollama y vLLM no estan documentados.
- Latencia y throughput: 42-45 ms por paso en MLX (8/6/4 bits) y 62-64 ms por paso en GGUF (Q8_0/Q4_K_M) segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI | Licencia |
|---|---|---|---|---|
| Sleight-2B | 2B | no disponible | 92 % siguiente paso / 93 % localizacion en 14 apps | Apache 2.0 |
| Qwen3.5-2B (base) | 2B | no disponible | 1 % siguiente paso / 32-48 % localizacion | Apache 2.0 |
| Skyfall 1.1 | no disponible | no disponible | 70 % localizacion segun la model card | no disponible |

No se dispone de datos publicados sobre otras alternativas (CogAgent, UI-TARS u otras) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles; cualquier instruccion o UI en otro idioma queda fuera del alcance documentado.
- Windows: las metricas proceden de capturas de programas de Windows, no de ejecuciones reales en un PC con Windows.
- Rendimiento inferior en aplicaciones no vistas durante el entrenamiento (64 % en capturas de apps desconocidas de macOS) y con objetivos pequenos en la pantalla.
- Puede declarar el paso como seguro y estar equivocado: 27 pasos incorrectos de 700 cuando se combina con el mecanismo de confianza.
- No pide confirmacion antes de enviar, pagar o borrar: el control y los limites de seguridad deben implementarse en el codigo del usuario.
- Los pesos no estaban publicados en el momento de escribir la ficha (previstos para el 28 de diciembre de 2026); las cifras proceden exclusivamente de las pruebas del autor y no son verificables de forma independiente.
- No se documenta longitud de contexto ni calidad del razonamiento multi-paso; el modelo solo decide un paso cada vez.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia, sin clausulas de uso aceptable adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyrod6/Sleight-2B
- Video de demostracion: https://huggingface.co/xyrod6/Sleight-2B/resolve/main/video/sleight-2b.mp4
- Imagen explicativa del flujo: https://huggingface.co/xyrod6/Sleight-2B/resolve/main/images/how-it-works.png
- Grafico de benchmarks: https://huggingface.co/xyrod6/Sleight-2B/resolve/main/images/one-click.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Dataset Screen2AX-Task: https://huggingface.co/datasets/macpaw-research/Screen2AX-Task
- Dataset UiPad: https://huggingface.co/datasets/macpaw-research/UiPad
