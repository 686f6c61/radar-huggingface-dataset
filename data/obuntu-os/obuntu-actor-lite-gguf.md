# obuntu-os/obuntu-actor-lite-GGUF

## Resumen

Obuntu Actor Lite es un modelo derivado de Qwen/Qwen3-0.6B, cuantizado en GGUF y ajustado para actuar como "actor" de escritorio: recibe el arbol de accesibilidad (AT-SPI2 en Linux o CDP en navegadores) y devuelve una accion JSON compacta por paso, referida a identificadores semanticos de elementos (`b1`, `e4`, `t2`). Lo publica el proyecto obuntu-os bajo licencia Apache-2.0 y con un vocabulario podado al ingles de aproximadamente 97k tokens.

El modelo esta pensado para ejecutarse en CPU sin GPU (0 MB de VRAM) y con un peso de unos 332 MiB en cuantizacion Q4_K_M, lo que lo hace adecuado para portatiles y maquinas con poca RAM. Resuelve un problema concreto de la automatizacion de escritorio: operar interfaces sin depender de un codificador de vision, usando unicamente la estructura semantica del arbol de accesibilidad.

Su relevancia inmediata es que demuestra que un modelo de 540 millones de parametros puede cubrir tareas de computer-use de bajo nivel (clic, escritura, cambio de ajustes del sistema) con latencia baja y sin infraestructura GPU, a cambio de limitarse a entornos donde exista un arbol de accesibilidad expuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | 540.147.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, Q4_K_M (332 MiB) |
| Idiomas soportados | ingles (vocabulario podado a ~97k tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 540 millones de parametros, y se distribuye en formato GGUF para su uso con llama.cpp. El ajuste se ha realizado sobre el dataset sintetico `obuntu-os/obuntu-intents-v1`, orientado a intenciones de accion sobre arboles de accesibilidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal es la interfaz de accion: en lugar de generar coordenadas de pantalla o descripciones en lenguaje natural, el modelo emite un unico objeto JSON por paso que referencia identificadores semanticos del arbol AT-SPI2 o CDP, mas acciones de ajuste del sistema operativo. Esto elimina la necesidad de un codificador de vision y permite inferencia en CPU. El autor reporta 100,0 % de precision y 0 JSON no parseables sobre 84 elementos publicos de arbol de accesibilidad, con 0 MB de VRAM.

## Capacidades

- Generacion de acciones de escritorio en JSON compacto, una por paso.
- Operacion sobre identificadores semanticos de elementos AT-SPI2 (Linux) y CDP (navegadores).
- Acciones de ajuste del sistema operativo ademas de interaccion con elementos de interfaz.
- Ejecucion en CPU sin GPU ni codificador de vision.
- Salida estructurada con formato JSON verificable.
- Soporte conversacional (etiqueta `conversational` en los metadatos del Hub).
- Capacidad multilingue limitada al ingles por el vocabulario podado.
- No se documenta soporte de tool calling generico, agentes multi-paso fuera del bucle de acciones de escritorio, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de escritorio Linux en equipos sin GPU: el modelo recibe el arbol AT-SPI2 de la aplicacion activa y devuelve la siguiente accion JSON, permitiendo secuencias de clic y escritura en portatiles o servidores ligeros.
- Pruebas de regresion de interfaces: integrado en un arnes que expone el arbol de accesibilidad de una aplicacion, el modelo puede recorrer flujos de usuario y verificar que los elementos esperados siguen siendo accesibles y operables.
- Asistentes de accesibilidad: al operar sobre identificadores semanticos en lugar de coordenadas, el modelo puede ejecutar ordenes de usuario sobre controles concretos en entornos donde el arbol de accesibilidad esta bien poblado.
- Automatizacion de navegador via CDP: el modelo puede emitir acciones sobre nodos del DOM expuestos por Chrome DevTools Protocol, util para rellenar formularios o navegar flujos repetitivos.
- Ajuste de configuracion del sistema: las acciones de ajuste del sistema operativo permiten al modelo cambiar opciones concretas (por ejemplo, preferencias del entorno) sin interaccion visual.
- Despliegue en el borde o en contenedores de bajo consumo: con 332 MiB en Q4_K_M y 0 MB de VRAM, cabe en imagenes de contenedor pequenas y en maquinas con poca RAM para tareas de automatizacion continua.
- Prototipado de agentes de computer-use: sirve como actor ligero en arquitecturas donde un modelo mayor planifica y este ejecuta cada paso, reduciendo el coste de inferencia del bucle de accion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Elementos publicos de arbol de accesibilidad (n=84) | 100,0 % de precision | CPU-only, 0 MB de VRAM |
| JSON no parseables | 0 | Sobre la misma muestra |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (el autor indica explicitamente CPU-only).
- Peso en disco: 332 MiB en cuantizacion Q4_K_M; el repositorio ocupa 0,3 GB.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier GPU consumer, aunque no es su escenario objetivo; tambien cabe en portatiles y maquinas de baja RAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y cualquier runtime compatible con GGUF; los metadatos del Hub incluyen la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obuntu Actor Lite (este) | 540 M | no disponible | Actor de escritorio sobre arbol de accesibilidad, CPU-only | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 540 M | no disponible | LLM generalista | Apache-2.0 | Pesos en Hugging Face |
| Otros actores de computer-use basados en vision | no disponible | no disponible | Computer-use con codificador de vision | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (actores de computer-use) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es el ajuste a la tarea de accion JSON sobre arboles de accesibilidad y el vocabulario podado al ingles.

## Limitaciones y advertencias

- El vocabulario esta podado al ingles (~97k tokens), por lo que el rendimiento en otros idiomas no esta garantizado.
- Depende por completo de que el entorno exponga un arbol de accesibilidad AT-SPI2 o CDP; aplicaciones sin arbol accesible o con etiquetas pobres no son operables.
- No dispone de codificador de vision: no puede interpretar capturas de pantalla ni interfaces sin estructura semantica.
- El benchmark publicado se limita a 84 elementos, una muestra pequena que no permite extrapolar el rendimiento a flujos largos o entornos diversos.
- Riesgo de alucinacion en la generacion de identificadores de elementos inexistentes; conviene validar el JSON contra el arbol real antes de ejecutar la accion.
- No se documenta la longitud de contexto, lo que impide valorar el manejo de arboles de accesibilidad extensos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen3-0.6B impone sus propios terminos de atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 2026-12-25; no hay evidencia de uso en produccion.
- Para produccion conviene envolverlo en un bucle de validacion y reintentos, dado que el modelo emite una sola accion por paso y no planifica secuencias largas por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-lite-GGUF
- Repositorio de codigo y recetas: https://github.com/obuntu-os/obuntu-ai
- Dataset de entrenamiento sintetico: https://huggingface.co/datasets/obuntu-os/obuntu-intents-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
