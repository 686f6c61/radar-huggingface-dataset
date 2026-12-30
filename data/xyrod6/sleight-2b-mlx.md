# xyrod6/Sleight-2B-MLX

## Resumen

Sleight-2B-MLX es la version cuantizada en MLX de Sleight-2B, un modelo de vision-lenguaje orientado a computer use desarrollado por xyrod6. El modelo recibe una captura de pantalla junto con el arbol de accesibilidad de la interfaz y decide la siguiente accion: que control pulsar, donde escribir o que atajo de teclado ejecutar. Esta pensado para automatizacion de escritorio en macOS y Windows y se distribuye en tres cuantizaciones (8, 6 y 4 bits) para Apple silicon.

El modelo se apoya en a arquitectura Qwen3.5 (segun el tag `qwen3_5`), con alrededor de 2.000 millones de parametros y licencia Apache 2.0. Su propuesta es un agente de GUI de baja latencia: el autor reporta medianas de 31-32 ms por paso y entre 650 y 652 aciertos sobre 700 pasos en su propia prueba de un solo paso, segun la version cuantizada.

Su relevancia radica en el encaje de recreacional de tamaños: al ocupar entre 1,7 y 2,7 GB de pesos, puede ejecutarse localmente en portatiles Apple sin GPU dedicada, lo que reduce el coste y las preocupaciones de privacidad respecto a soluciones basadas en APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer de vision-lenguaje, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | No disponible (el ID indica 2B; el autor no publica recuento verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX de 8 bits (2,7 GB), 6 bits (2,2 GB, recomendada) y 4 bits (1,7 GB); version GGUF para llama.cpp en repositorio separado |
| Idiomas soportados | En (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX); GGUF disponible en `xyrod6/Sleight-2B-GGUF` |

## Arquitectura y entrenamiento

La model card solo identifica la arquitectura como Qwen3.5 en la etiqueta `qwen3_5`, sin detallar si es transformer denso u otra variante experimental. El pipeline declarado es `image-text-to-text`, coherente con un modelo que procesa a la vez imagen (captura de pantalla) y texto (arbol de accesibilidad o etiquetas de controles) para producir una accion estructurada. No se indica informacion sobre datos de entrenamiento, presupuesto de tokens, composicion del dataset ni metodos de alineacion como RLHF o DPO.

La innovacion mas destacada en la documentacion disponible es la aplicacion concreta a computer use: el modelo no genera texto libre, sino un paso de accion tipificado (`step.kind`, `step.control`) a partir de la lista de controles accesibles (`AXButton`, `AXRow`, etc.) y del nombre de la app. La cuantizacion se hace en MLX para Apple silicon, con repositorio GHUF paralelo para llama.cpp.

## Capacidades

- Generacion de acciones de computer use: seleccionar botones, filas, campos de texto y atajos de teclado a partir de captura de pantalla y arbol de accesibilidad.
- Comprension de interfaces graficas de macOS y Windows, mediada por el arbol de accesibilidad que expone el sistema operativo.
- Decisiones de un solo paso en bucle de agente: el autor mide aciertos por paso sobre 700 pasos.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Conversacion y formatos de chat (tags `conversational`).
- No se documenta soporte de tool calling, uso general de codigo, matematicas, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Automatizacion de tareas repetitivas en escritorio: el agente recibe la captura y los controles accesibles de la app y decide el siguiente clic o campo a rellenar, con latencias de decenas de milisegundos por paso que permiten bucles interactivos sin cuello de botella.
- Testing end-to-end de aplicaciones de escritorio: sustituye o complementa scripts fragiles de coordenadas por decisiones basadas en el arbol de accesibilidad, lo que hace la prueba robusta frente a cambios de layout.
- Soporte a usuarios con limitaciones motoras: al trabajar sobre roles de accesibilidad (`AXButton`, `AXRow`), puede emitir ordenes sobre controles nombrados sin depender de la posicion en pantalla.
- Asistentes de escritorio locales en Apple silicon: al pesar 1,7-2,7 GB, se puede embarcar en un portatil con M-series sin mover datos de pantalla a la nube, util cuando la informacion mostrada es sensible.
- Investigacion sobre agentes GUI: el paquete incluye `hand.py`, con un objeto `Hand` que expone `next(objetivo, controles, app=...)`, lo que facilita integrar el modelo en bancos de pruebas propios y reproducir la metrica de 700 pasos.
- Prototipado de agentes de accesibilidad en Windows: aunque la documentacion se centra en MLX/Apple, los tags incluyen Windows y la version GGUF habilita despliegue con llama.cpp en otras plataformas.

## Benchmarks y rendimiento

La model card solo reporta una prueba propia de un solo paso: aciertos sobre 700 y tiempo mediano por paso en un Apple M5 Max.

| Version | Tamano (GB) | Aciertos (de 700) | Tiempo por paso |
|---|---|---|---|
| 8 bits | 2,7 | 652 | 31 ms |
| 6 bits (recomendada) | 2,2 | 652 | 32 ms |
| 4 bits | 1,7 | 650 | 31 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, OSWorld, ScreenSpot, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 1,7 GB (4 bits), 2,2 GB (6 bits) y 2,7 GB (8 bits), segun la model card.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita; por los pesos, la 4 bits deberia caber en un Mac con 8 GB de memoria unificada y las versiones 6 y 8 bits en configuraciones de 16 GB o mas; son estimaciones, no datos del autor.
- GPU recomendadas: Apple silicon con MLX (el autor midio en Apple M5 Max). Para el repositorio GGUF, GPU Nvidia o CPU con llama.cpp; no se dan modelos concretos.
- Cabe en GPU de consumo: si, en Macs con Apple silicon; no hay datos de despliegue en RTX 4090, A100 o H100.
- Opciones de despliegue: MLX-VLM (`pip install mlx-vlm`) con el script `hand.py` del repositorio; llama.cpp mediante el repositorio `xyrod6/Sleight-2B-GGUF`. No se mencionan vLLM, TGI ni Ollama.
- Latencia: 31-32 ms por paso (mediana, un paso, Apple M5 Max). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Sleight-2B-MLX | ~2B (indicado en nombre, sin recuento verificado) | No disponible | 650-652/700 pasos (prueba propia) | Apache 2.0 | Safetensors MLX; GGUF |
| Sleight-2B (base) | ~2B | No disponible | Referenciado en la tarjeta principal, no disponible aqui | Apache 2.0 | No disponible |
| Modelos de computer use con VLM de 7B+ (p.ej. Qwen2.5-VL) | 7B+ | No disponible | No disponible | Segun modelo | Safetensors, GGUF |

No hay datos suficientes en la informacion proporcionada para fijar una comparativa con modelos de la misma categoria; los parametros y el contexto de los alternativos no estan en la fuente.

## Limitaciones y advertencias

- Solo esta disponible en ingles (`en`); la descripcion en castellano no esta cubierta.
- El modelo es especifico para computer use y decisiones de un paso; no es un modelo general de generacion de texto ni de razonamiento libre.
- La metrica de 700 pasos es una prueba propia del autor, sin protocolo publicado ni comparacion con benchmarks estandar; debe interpretarse con cautela.
- No hay informacion sobre sesgos, riesgo de alucinacion especifico en interfaces o comportamiento ante ventanas no reconocibles.
- Depende del arbol de accesibilidad del sistema operativo: aplicaciones sin arbol accesible o con controles personalizados pueden degradar su calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como cuantizacion de un base model del mismo autor; no se detallan obligaciones adicionales.
- Descargas y likes a 0 en el momento de la consulta: es un modelo recien publicado (creado y actualizado el 2026-12-29), sin validacion externa.
- No se especifica la longitud de contexto ni los parametros exactos; no conviene asumir valores.

## Enlaces

- Repositorio principal: https://huggingface.co/xyrod6/Sleight-2B-MLX
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Version 8 bits: https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/8-bit
- Version 4 bits: https://huggingface.co/xyrod6/Sleight-2B-MLX/tree/4-bit
- Version GGUF: https://huggingface.co/xyrod6/Sleight-2B-GGUF
- README y script de uso: https://huggingface.co/xyrod6/Sleight-2B-MLX/resolve/main/hand.py
- Libreria de inferencia: `mlx-vlm` (https://github.com/Blaizzy/mlx-vlm)
