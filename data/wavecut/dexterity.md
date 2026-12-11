# WaveCut/Dexterity

## Resumen

Dexterity es una cuantizacion a 3 bits de Dexter-1-0.8B, el modelo de computer use desarrollado por Steelman Labs. La publica WaveCut como parte del proyecto Dexterity, una extension de Chrome que ejecuta el modelo localmente sobre WebGPU para controlar el raton dentro de una pestana del navegador. El modelo observa la pagina y decide acciones de puntero; la extension se encarga por su cuenta de escribir, pulsar teclas y hacer scroll en la posicion del cursor, ya que el modelo no tiene control de teclado.

El interes tecnico esta en la compresion: se aplica cuantizacion con trellis-coded quantization (TCQ, esquema QTIP, implementacion propia) a 3,05 bits por peso en todas las capas lineales del modelo de lenguaje, el codificador de vision y el merger, con correccion de error basada en hessianas (LDLQ). La tabla de embeddings se codifica fila a fila a 3 bits. El resultado pasa de 4,4 GB en float32 a 338 MB, sin fine-tuning y manteniendo gestos identicos al modelo original en las pruebas reportadas.

No es un checkpoint de `transformers`: el archivo `dexter-tcq3.bin` es un bundle de pesos para el runtime WebGPU propio del proyecto. El modelo base es de 0,8B parametros, con pipeline declarado como robotics, licencia Apache 2.0 y soporte exclusivo de ingles. La relevancia actual reside en demostrar que un agente GUI de vision-lenguaje-accion puede ejecutarse integramente en el navegador del usuario, sin enviar frames ni pesos a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en el modelo Dexter-1-0.8B; detalles internos del transformer no disponibles |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TCQ (QTIP) a 3,05 bits por peso con LDLQ; embeddings a 3 bits; normas, convoluciones y cabezas en f16/f32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | bundle binario propietario para el runtime WebGPU (`dexter-tcq3.bin`, 338 MB) |

## Arquitectura y entrenamiento

El modelo subyacente, Dexter-1-0.8B, es un modelo de computer use de tipo vision-lenguaje-accion: recibe capturas de pantalla y emite acciones de raton. La model card de esta cuantizacion no detalla la arquitectura interna del transformer ni la composicion del dataset de entrenamiento del modelo original; esa informacion corresponderia a la model card de Steelman Labs, no incluida aqui. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion tecnica de esta ficha es exclusivamente la compresion. Cada capa lineal del modelo de lenguaje, del codificador de vision y del merger se codifica con TCQ a 3,05 bits por peso, con correccion de error LDLQ basada en hessianas calculadas sobre 8 escenas distintas a las de evaluacion. La tabla de embeddings se codifica por filas a 3 bits. En carga, la GPU decodifica el trellis y escribe matrices en f16, de modo que el coste por paso es identico al de pesos f16: unos 1,43 GB de memoria GPU, o 3,1 GB en GPUs sin `shader-f16`. La cuantizacion reduce descarga y almacenamiento, no el coste de inferencia. El bundle se genera con `tools/export_tcq.py` a partir del checkpoint original.

## Capacidades

- Prediccion de acciones de raton (movimiento y clic) sobre capturas de pantalla de paginas web.
- Comprension de instrucciones en lenguaje natural que nombran un elemento visible y su ubicacion.
- Ejecucion de una accion concreta de puntero por instruccion; el modo de uso recomendado es una instruccion, una accion.
- Control de navegador mediante la extension Dexterity: la extension gestiona tecleo, pulsacion de teclas y scroll en la posicion del puntero (`Type "…"`, `Press Enter`, `Scroll down 5`).
- Ejecucion local sobre WebGPU, sin envio de frames ni pesos a servidores externos.
- Soporte de tareas de componente web (menus, listas, sliders, selectores de fecha) segun las pruebas de ComponentBench v2 reportadas.
- Capacidades multilingues: solo ingles.
- Sin soporte de tool calling ni function calling declarado; sin modo thinking, vision mas alla de la captura de pantalla ni audio.

## Casos de uso

- Automatizacion de tareas repetitivas en el navegador: la extension puede ejecutar secuencias de clics sobre elementos nombrados en una pagina, con el modelo decidiendo la posicion del puntero a partir de la captura, y sin salir del equipo del usuario.
- Asistencia a usuarios con dificultades motoras: el modelo traduce instrucciones verbales o escritas en movimientos de raton concretos, mientras la extension cubre teclado y scroll.
- Pruebas de interfaz web (QA): ejecutar flujos de componente en paginas reales con un agente local, comparando el comportamiento entre versiones de la UI sin infraestructura de servidor.
- Prototipado de agentes GUI en investigacion: el bundle de 338 MB y el runtime WebGPU permiten experimentar con un VLA de computer use en un portatil, sin GPU dedicada ni servicio en la nube.
- Demostraciones y educacion: ejecutar un agente de vision-lenguaje-accion en una pestana de Chrome con pesos descargados y verificados por SHA-256, util para explicar el funcionamiento de estos modelos.
- Automatizacion de tareas de componente en paginas internas: menus contextuales, listas con arrastre de pixeles y correccion de sliders, con instrucciones al estilo del planificador del release original (4 de 5 demos de ComponentBench v2 pasan con ese estilo de prompt).
- Despliegue en entornos con restricciones de privacidad: al no salir frames ni pesos de la maquina, encaja en escenarios donde no se permite enviar capturas de pantalla a APIs externas.

## Benchmarks y rendimiento

Calidad frente al modelo float32, en MLX, sobre 27 entradas reservadas (8 escenas sinteticas x 3 posiciones de puntero y los 3 frames de paridad del repositorio Dexter); puntero medido en un frame de 1280x800:

| Metrica | Capas lineales a 3 bits | Tabla de embeddings a 3 bits |
|---|---|---|
| Distancia del puntero, mediana | 2,24 px | 0,17 px |
| Distancia del puntero, p90 | 8,4 px | 0,81 px |
| Mismo gesto | 27 de 27 | 27 de 27 |
| Episodios en bucle cerrado con resultado distinto | 0 de 32 | 0 de 32 |

El bucle cerrado ejecuta 32 episodios (16 tareas x 2 puntos de inicio) sobre captura estatica hasta la primera pulsacion; float32 y esta variante alcanzan exito 0,75, clic 0,844 y 4,62 pasos. La mayor distancia de puntero observada, 256 px, corresponde a una entrada donde el modelo elige entre dos elementos.

En la extension, sobre un Apple M2 Max (Chrome for Testing 151):

- 16 tareas de una sola accion en paginas sinteticas: 15 aciertan el objetivo en todas las ejecuciones; el fallo es un clic 2 px por debajo del elemento "Help". Paso mediano de unos 505 ms.
- ComponentBench v2 (5 demos de componente del release de Dexter-1 en sus paginas en vivo): 1 de 5 con los prompts del release literales; 4 de 5 con lineas al estilo del planificador del release. El menu contextual no pasa: el modelo se detiene en la esquina del menu y no hace scroll.

Comparativa de cuantizaciones del informe: TCQ a 4 bits queda mas cerca de float32 en pixeles (mediana 0,68 px) pero cambia 2 de los 32 episodios y ocuparia unos 410 MB; con el modelo de lenguaje a 2 bits el exito en bucle cerrado baja a 0,63-0,72. El informe compara ademas con RTN, HQQ, GPTQ (con y sin rotacion) y OrbitQuant.

## Requisitos de hardware

- Memoria GPU en inferencia: unos 1,43 GB con soporte de `shader-f16`; unos 3,1 GB en GPUs sin esa extension.
- Almacenamiento: 338 MB para el bundle de pesos, descargado en la primera ejecucion y verificado por SHA-256.
- GPU probadas: Apple M2 Max (macOS arm64). El runtime tiene fallbacks para GPUs sin `shader-f16`, pero no estan medidos.
- GPU de consumo: el requisito de 1,43-3,1 GB de memoria GPU lo situa al alcance de GPUs integradas y dedicadas de gama media con WebGPU; no se publican listas de modelos verificados.
- Plataforma: Chrome con WebGPU; probado solo en macOS arm64.
- Despliegue: extension de Chrome con runtime WebGPU propio (`runtime/src/bundle.js`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint `transformers`.
- Latencia: paso mediano de unos 505 ms en Apple M2 Max dentro de la extension. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexterity (esta ficha) | 0,8B (cuantizado a 3,05 bits) | no disponible | VLA de computer use, ejecucion local en WebGPU | Apache 2.0 | Hugging Face, bundle propio |
| Dexter-1-0.8B | 0,8B | no disponible | VLA de computer use (modelo original) | Apache 2.0 | Hugging Face |
| TCQ a 4 bits de Dexter-1-0.8B | 0,8B | no disponible | Misma tarea, cuantizacion a 4 bits (unos 410 MB) | Apache 2.0 | Referenciado en el informe del proyecto, no publicado como repo |

No se dispone de datos de benchmarks comparables con otros modelos de computer use en la informacion proporcionada; la comparacion disponible se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- El modelo rinde mejor con una accion concreta de raton por instruccion; conviene nombrar el elemento visible y donde esta.
- Solo probado en macOS arm64; los fallbacks para GPUs sin `shader-f16` no estan medidos.
- Aplican las limitaciones de Dexter-1-0.8B, cuyo detalle no figura en esta informacion.
- Solo soporta ingles.
- El menu contextual de ComponentBench v2 falla: el modelo se detiene en la esquina del menu y no hace scroll.
- El bundle no es un checkpoint `transformers`: solo funciona con el runtime WebGPU del proyecto Dexterity.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al operar sobre capturas de pantalla, un error de posicion del puntero puede provocar clics en elementos no deseados.
- Licencia Apache 2.0, igual que los pesos originales; el repositorio no esta afiliado a Steelman Labs y la atribucion figura en `NOTICE`.
- La cuantizacion no reduce el coste por paso en GPU (se decodifica a f16 en carga); solo reduce descarga y almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Dexterity
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Extension, runtime y herramientas: https://github.com/iamwavecut/Dexterity
- Pagina del proyecto: https://iamwavecut.github.io/Dexterity/
- Informe con todas las mediciones (en ruso): https://github.com/iamwavecut/Dexterity/blob/main/research/README.md
- Runtime WebGPU: https://github.com/iamwavecut/Dexterity/blob/main/runtime/src/bundle.js
- Script de exportacion TCQ: https://github.com/iamwavecut/Dexterity/blob/main/tools/export_tcq.py
- Video de tareas de benchmark: https://huggingface.co/WaveCut/Dexterity/resolve/main/media/bench-tasks.webm
