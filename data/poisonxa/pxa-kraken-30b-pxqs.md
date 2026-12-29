# poisonxa/PXA-Kraken-30B-PXQS

## Resumen

PXA Kraken 30B PXQS es una cuantizacion en formato propio PXQS del modelo Muse Glimmer 1.5 30B Coder393 EfficientThink (nerkyor), a su vez derivado de Muse Glimmer 1.5 30B de Meta. Lo publica PXA Labs (usuario poisonxa) bajo licencia Apache-2.0 y esta orientado a tareas de agentes, generacion de codigo y tool calling, con soporte opcional de vision mediante un fichero proyector multimodal separado (mmproj).

Su relevancia practica esta en la compresion: un modelo de 27.854.794.240 parametros (unos 30.000 millones) se empaqueta en un unico fichero GGUF de 10,95 GB que ocupa aproximadamente 7,6 GB en GPU, mas unos 1,9 GB para el modulo de decodificacion especulativa embebido. Con ello cabe en tarjetas consumer de 11 GB (GTX 1080 Ti) y en GPUs de datacenter antiguas como P100 o V100 de 16 GB, con velocidades declaradas de 60 a 102 tokens por segundo segun tarjeta.

El modelo incluye un modo de razonamiento configurable (niveles low, medium, high y xhigh, sin opcion de desactivarlo), una ventana de contexto que PXA ajusta automaticamente segun VRAM (hasta 262.144 tokens con drafting en 16 GB) y un bucle de agente que escribe ficheros, ejecuta pruebas y corrige errores. La unica via de ejecucion documentada es el runtime PXA 6.1 o superior, desarrollado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo cuantizado por PXA Labs; el modelo base deriva de Muse Glimmer 1.5 30B. Detalle de capas y atencion: no disponible |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | Hasta 262.144 tokens con drafting en GPU de 16 GB; 32.768 tokens en GTX 1080 Ti; el runtime PXA selecciona el valor |
| Tipos de cuantizacion | Cuantizacion propia PXQS (en el README se indica "7.6 GB en tarjeta" y fichero de 10,95 GB). Niveles exactos de bits, grupos y esquema: no disponible |
| Idiomas soportados | Disenhado para ingles; responde en el idioma del usuario. Verificado por el autor en aleman, frances, espanol, ruso y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con cuantizacion PXQS; proyector multimodal aparte en GGUF (Q8_0) |

## Arquitectura y entrenamiento

No se documentan detalles de arquitectura en la informacion disponible. La model card indica que el fichero empaqueta un unico archivo que contiene tanto los pesos del modelo cuantizado en formato PXQS como el modulo de decodificacion especulativa (drafting) tomado sin modificar de `meta-models/Muse-Glimmer-1.5-30B-GGUF` bajo Apache-2.0. El modelo base es `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`, que a su vez parte de Muse Glimmer 1.5 30B de Meta. El proyector de vision corresponde al fichero Q8_0 de `ggml-org/Muse-Glimmer-1.5-30B-GGUF`, tambien Apache-2.0.

En cuanto a entrenamiento y datos: no hay informacion sobre corpus, numero de tokens, tecnologia de ajuste (continua el README sin detallarlo). Se menciona que el modelo incorpora un modo de pensamiento configurable con cuatro niveles (`low`, `medium`, `high`, `xhigh`) y que la decodificacion especulativa acelera la generacion en tarjetas con VRAM suficiente (el runtime la activa automaticamente cuando cabe). Las etiquetas think del modelo base quedan expuestas a traves del sistema de thinking del runtime PXA.

## Capacidades

- Generacion de texto y codigo (modelado como "coder" en el nombre del modelo base).
- Tool calling / function calling, con afirmacion de 72 de 72 trabajos de programacion sin llamadas a herramientas rotas.
- Ejecucion en bucle de agente: escribir ficheros, ejecutar pruebas, leer errores y reintentar hasta resolver el trabajo (una media de 5,3 rondas por trabajo en las pruebas del autor).
- Razonamiento multi-paso con niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`); no existe modo sin thinking.
- Vision a nivel de captura de pantalla, habilitada con el fichero `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,06 GB) en la misma carpeta.
- Multilingue de respuesta: ademas del ingles, respuestas correctas en aleman, frances, espanol, ruso y chino en pruebas del autor.
- Contexto largo: lectura de 204.000 tokens en una P100 con todas las preguntas acertadas.
- Decodificacion especulativa integrada (drafting) con activacion automatica.

## Casos de uso

- Agentes autonomos de programacion: el modelo escribe ficheros, ejecuta la bateria de pruebas, lee los fallos y aplica correcciones en bucle, tal y como documenta el autor con ejercicios de Exercism resueltos en 72 de 72 casos.
- Asistente de reparacion de errores en CI: puede encadenar tool calls de lectura de logs, ejecucion de comandos y edicion de codigo, aprovechando la resistencia a llamadas mal formadas (72 de 72 sin una sola rota).
- Revision de capturas de pantalla o UI: con el fichero mmproj cargado, el modelo puede analizar imagenes y detectar problemas visuales en pantallas o flujos de aplicacion.
- Procesamiento de documentos largos: con hasta 262.144 tokens de contexto en GPU de 16 GB y 204.000 tokens verificados en P100, sirve para analisis sobre repositorios extensos o manuales tecnicos.
- Automatizacion de tareas de oficina en varios idiomas: aunque dise;nado en ingles, responde correctamente en aleman, frances, espanol, ruso y chino, lo que permite atender solicitudes en el idioma del usuario.
- Despliegue economico en GPU antigua: en GTX 1080 Ti (11 GB), P100 (16 GB) o V100 (16 GB) ofrece 60-102 tokens/s, suficiente para agentes que ejecutan muchas iteraciones cortas.
- Asistente personal code-aware en una sola tarjeta: el empaquetado de 10,95 GB permite tener el modelo completo y el drafting en una sola GPU sin sharding.
- Generacion de codigo con thinking graduado: para tareas rutinarias con `low` y para planes largos de varios pasos con `high`.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismas preguntas y ajustes, thinking corto):

| | Muse Glimmer 1.5 30B (fichero normal 12 GB) | PXA Kraken (7,6 GB en tarjeta) |
|---|---|---|
| 192 tareas duras (codigo y tool calls) | 164 | 164 |
| Longitud media de respuesta (con thinking) | 287 tokens | 249 tokens |
| 72 trabajos de programacion multipaso (thinking largo) | 72 | 72 |

Desglose de tareas duras por tarjeta (segun el autor): 164 de 192 en GTX 1080 Ti, 165 en P100 y 162 en V100. Las tareas provienen de HumanEval+, MBPP+ y Berkeley Function Calling Leaderboard, filtradas como las que el modelo y familiares suelen fallar; cada respuesta se evalua contra sus pruebas.

Velocidades declaradas por el autor (una tarjeta, arranque por defecto de PXA en Linux, con drafting), en tokens por segundo:

| Tarjeta | Texto general | Codigo | Lectura (~3.000 tokens) |
|---|---|---|---|
| Tesla V100 16 GB | 102 | 134 | 1.036 |
| Tesla P100 16 GB | 62 | 73 | 226 |
| GTX 1080 Ti 11 GB | 60 | 71 | 290 |

En contexto muy largo sobre P100 el autor reporta 38 tokens/s al inicio y 21 tokens/s a 200.000 tokens.

## Requisitos de hardware

- VRAM estimada en inferencia: ~7,6 GB de pesos en tarjeta, mas ~1,9 GB para el modulo de drafting cuando se activa (unos 9,5 GB en total), segun la model card. Para vision, ~2 GB adicionales mientras hay imagenes en contexto.
- GPU recomendadas por el autor: Tesla V100 16 GB, Tesla P100 16 GB y GTX 1080 Ti 11 GB. No se han probado tarjetas RTX (indica el autor).
- Cabe en consumer GPU: si, en GTX 1080 Ti (11 GB) con el fichero completo. Para cualquier tarjeta de 11 GB o mas.
- Runtime: PXA 6.1 o superior (repositorio `github.com/poisonxa16/pxa`). PXA 6.0.1 abre el fichero pero escribe "mucho mas lento".
- Otros backends (vLLM, llama.cpp, Ollama, TGI): no disponibles; la model card indica explicitamente que "otros programas no abren ficheros PXQS".
- Throughput: 60 a 102 tokens/s en tareas generales, hasta 134 en codigo sobre V100, segun los datos del autor; contexto largo reduce el ritmo a ~21 tokens/s en 200.000 tokens.
- Proyector multimodal: fichero `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,06 GB) en la misma carpeta que el fichero principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PXA Kraken 30B PXQS | 27,85 B | Hasta 262.144 tokens con drafting en 16 GB | 164/192 tareas duras; 72/72 trabajos de agente; 102 tok/s en V100 | Apache-2.0 | HF (GGUF/PXQS), runtime PXA |
| Muse Glimmer 1.5 30B (fichero normal 12 GB) | ~30 B | no disponible en la informacion | 164/192 tareas duras; 287 tokens de respuesta media; ~52 tok/s en V100 | Apache-2.0 | HF (`meta-models/Muse-Glimmer-1.5-30B-GGUF`) |
| Muse Glimmer 1.5 30B Coder393 EfficientThink (modelo base) | ~30 B | no disponible | no disponible | Apache-2.0 | HF (`nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`) |
| PXA Zoom Mini PXQS | no disponible | no disponible | ~2x mas rapido que Kraken; menos tareas duras resueltas | no disponible en la fuente | HF (`poisonxa/PXA-Zoom-Mini-PXQS`) |
| PXA-Qwen4-35B-A3B-PXQS | no disponible | no disponible | orientado a chat y redaccion, no a agentes de codigo | no disponible en la fuente | HF (`poisonxa/PXA-Qwen4-35B-A3B-PXQS`) |

## Limitaciones y advertencias

- El formato PXQS solo lo abre el runtime PXA 6.1 o superior; otras herramientas (llama.cpp, Ollama, vLLM) no son compatibles segun la propia model card. Supone dependencia del autor para ejecutar el modelo.
- No existe opcion para desactivar el razonamiento (`thinking`); siempre se paga coste de tokens de pensamiento, con nivel minimo `low`.
- El ingles es el idioma de diseno; las pruebas multilingues son anecdoticas y limitadas a cinco idiomas adicionales.
- La cuantizacion PXQS es propietaria y no se publican detalles tecnicos; puede afectar la reproducibilidad y la comparacion con cuantizaciones estandar (Q4, Q5, Q8).
- Los benchmarks proceden exclusivamente del autor; no hay verificaciones independientes publicadas en la informacion disponible.
- El modelo no ha sido probado en GPUs RTX segun el propio autor; el soporte y rendimiento en dichas tarjetas es desconocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar; el modelo se ha creado el 2026-12-29, por lo que su estabilidad y mantenimiento a futuro son inciertos.
- El modelo base procede de Muse Glimmer 1.5 30B de Meta; aunque la licencia es Apache-2.0, conviene revisar el fichero `NOTICE` del repositorio para cumplir con atribuciones.
- Las capacidades de vision requieren descargar y colocar manualmente el fichero mmproj en la misma carpeta; no van integradas en el GGUF principal.
- No hay detalle sobre sesgos, datos de entrenamiento ni comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Kraken-30B-PXQS
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Fichero de drafting (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Proyector multimodal Q8_0 (ggml-org): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Runtime PXA: https://github.com/poisonxa16/pxa
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Alternativa rapida: https://huggingface.co/poisonxa/PXA-Zoom-Mini-PXQS
- Alternativa para chat: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
