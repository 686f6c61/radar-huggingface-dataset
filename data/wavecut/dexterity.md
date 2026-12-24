# WaveCut/Dexterity

## Resumen

Dexterity es un paquete de dos modelos cuantizados que permite ejecutar agentes de navegador (computer use) de forma local sobre WebGPU. Lo publica WaveCut y contiene una cuantizacion a 3 bits de SteelmanLabs/Dexter-1-0.8B (modelo de computer-use con vision de Steelman Labs) y una cuantizacion a 4 bits de la parte de texto de t-tech/T-Decision-1-2B (modelo de decision de T-Tech), que actua como planificador.

El objetivo es que la extension Dexterity para Chrome y Firefox pueda observar una pestana, mover el puntero del raton y convertir un objetivo en lenguaje natural en acciones concretas sin enviar frames ni pesos a ningun servidor. El modelo Dexter-1 es de tipo vision-language-action (VLA) orientado a GUI, con aproximadamente 0,8 mil millones de parametros, y el planificador aporta el razonamiento de alto nivel sobre objetivos.

Su relevancia radica en el despliegue: los pesos se guardan en 3,05 bits por peso mediante trellis-coded quantization (esquema QTIP) con correccion de errores basada en Hessian (LDLQ), reduciendo el bundle de 338 MB frente a los 4,4 GB del checkpoint en float32, lo que hace viable la inferencia en GPU de consumo via WebGPU. Los datos de la model card no especifican la longitud de contexto ni las cifras de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; los ficheros describen capas lineales del modelo de lenguaje, un codificador de vision y un merger (VLA para GUI) |
| Parametros totales | Aproximadamente 0,8B (Dexter-1, segun el nombre del checkpoint base); planificador: aproximadamente 2B (T-Decision-1-2B, parte de texto) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TCQ a 3,05 bits por peso (capas lineales de LM, vision y merger) con embeddings en 3 bits; planificador en 4 bits (TCQ4) |
| Idiomas soportados | Ingles y ruso (segun la model card; la etiqueta de idioma de HF solo lista ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles `.bin` propietarios para el runtime WebGPU de Dexterity (`dexter-tcq3-v2.bin`, `dexter-tcq3.bin`, `t-decision-1-2b-tcq4.bin`), no checkpoints de `transformers` |

## Arquitectura y entrenamiento

Dexter-1 es un modelo de computer-use con entrada visual (codificador de vision) y salida de acciones sobre la interfaz (VLA), mas un modulo merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. No hay informacion disponible sobre autocodificacion, mecanismos de atencion concretos ni hiperparametros del training; la model card solo describe el proceso de cuantizacion posterior.

La innovacion tecnica principal es la cuantizacion: cada capa lineal del LM, del encoder de vision y del merger se codifica con trellis-coded quantization (TCQ, esquema QTIP con implementacion propia) a 3,05 bits por peso, con correccion de error basada en Hessian (LDLQ). La tabla de embeddings se codifica fila a fila a 3 bits; las normas, convoluciones y cabezas permanecen en f16 o f32. No se hizo fine-tuning: solo cambia la precision. Con `dexter-tcq3-v2.bin` los kernels decodifican pesos durante la multiplicacion, de modo que las matrices nunca existen en f16; con `dexter-tcq3.bin` el GPU materializa matrices f16 al cargar. El planificador se cuantiza a 4 bits mediante TCQ4.

## Capacidades

- Control de interfaz grafica: observa una pestana del navegador y mueve el puntero del raton (gestos de desplazamiento, clic) de forma local.
- Uso de computador en navegador (computer use / browser use): ejecucion de tareas sobre paginas reales.
- Planificacion de objetivos: en Chrome, el planificador convierte un objetivo en lenguaje natural en una secuencia de acciones.
- Acciones de teclado gestionadas por la extension: escritura de texto (`Type "..."`), pulsaciones (`Press Enter`) y scroll (`Scroll down 5`), que el propio modelo no produce.
- Agentes de multiples pasos: el ciclo cerrado integra observacion, accion y reevaluacion a traves de la extension.
- Multilingue: soporta ingles y ruso (segun la model card).
- Privacidad local: frames y pesos no salen de la maquina; inferencia en WebGPU con extensiones de Chrome y Firefox.
- Cualquier capacidad de razonamiento textual o generacion general no esta documentada; el modelo esta especializado en acciones GUI.

## Casos de uso

- Automatizacion de tareas repetitivas en paginas web: rellenar formularios, seleccionar opciones y pulsar botones en un flujo de trabajo interno, ejecutando el modelo localmente sobre WebGPU sin enviar datos de la pestana a ningun servidor.
- Pruebas de aceptacion de paginas web: usar ComponentBench v2 o paginas de prueba propias para comprobar de forma automatica que los componentes interactivos responden a clics y scroll; la model card muestra cuatro tareas de ComponentBench v2 ejecutandose en paginas reales con `dexter-tcq3.bin`.
- Asistencia para personas con movilidad reducida: traducir un objetivo escrito en lenguaje natural a gestos de raton en el navegador, donde el planificador de 4 bits gestiona la planificacion y Dexter-1 ejecuta la accion.
- Investigacion en agentes GUI: como banco de pruebas reproducible al ejecutarse con runtime abierto y pesos con SHA-256 verificable, con informes de mediciones publicados en el repositorio.
- Prototipado de agentes de escritorio en navegador: integrar el bundle en una extension corporativa para ofrecer automatizacion local sin servidores de inferencia ni GPU dedicada en la nube.
- Monitorizacion interactiva de paneles web: el agente navega, desplaza y pulsa en un panel interno (por ejemplo, un panel de administracion) para extraer estados o disparar acciones de mantenimiento que normalmente requeririan scripting especifico, aprovechando el bajo coste de memoria del modelo cuantizado.
- Extensiones de productividad con objetivo en lenguaje natural: en Chrome, el usuario escribe un objetivo y la extension lo descompone en acciones de raton, teclado y scroll sobre la pestana activa.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K; el autor informa de una evaluacion de fidelidad frente al modelo en float32, en MLX, sobre 27 entradas retenidas (8 tareas de prueba x 3 posiciones de puntero y 3 frames de paridad del repositorio Dexter), con puntero medido en un frame de 1280x800.

| Metrica | `dexter-tcq3-v2.bin` | `dexter-tcq3.bin` (capas lineales) |
|---|---|---|
| Distancia del puntero respecto a float32, mediana | 1,64 px | 2,24 px |
| Distancia del puntero, p90 | 10,0 px | 8,4 px |
| Distancia del puntero, maxima | 17,4 px | 256 px |
| Mismo gesto | 27 de 27 | 27 de 27 |
| Episodios en lazo cerrado con resultado distinto a float32 | 4 de 32 | 0 de 32 |
| Lazo cerrado: exito / clic / pasos (float32: 0,75 / 0,844 / 4,62) | 0,719 / 0,875 / 4,12 | 0,75 / 0,844 / 4,62 |

Nota: la primera columna incluye la tabla de embeddings a 3 bits; en la segunda la tabla esta en f16 (por si sola anade una mediana de 0,17 px). El lazo cerrado comprende 32 episodios, segun la informacion disponible (el texto de la model card se corta en ese punto).

## Requisitos de hardware

- VRAM/GPU memory: con `dexter-tcq3-v2.bin` los pesos ocupan 248 MB de memoria de GPU en la extension, frente a 1203 MB con pesos f16. Con `dexter-tcq3.bin` son aproximadamente 1,43 GB (o 3,1 GB sin `shader-f16`).
- GPU del fabricante: la validacion se hizo en un Apple M2 Max; no hay datos de otras GPU.
- GPU de consumo: no se documentan modelos concretos compatibles; el requisito funcional es soporte de WebGPU y `shader-f16` para el mejor rendimiento.
- Opciones de despliegue: extension de Chrome y Firefox con runtime WebGPU de Dexterity; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (los ficheros no son checkpoints de `transformers`).
- Latencia y throughput: en Apple M2 Max con `shader-f16`, un paso tarda entre un 18 y un 27 % mas que con pesos f16; sin `shader-f16` tarda lo mismo. No hay cifras de latencia absoluta ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Despliegue |
|---|---|---|---|---|---|
| Dexterity (Dexter-1 TCQ 3 bits + T-Decision TCQ 4 bits) | ~0,8B + ~2B | No disponible | Fidelidad frente a float32: mediana 1,64 px, exito 0,719 en lazo cerrado (32 episodios) | Apache 2.0 | Extension Chrome/Firefox con WebGPU |
| SteelmanLabs/Dexter-1-0.8B (original) | ~0,8B | No disponible | Referencia float32 del anterior (exito 0,75; clic 0,844; 4,62 pasos) | No disponible en esta informacion | Checkpoint estandar; runtime no detallado |
| t-tech/T-Decision-1-2B (original) | ~2B | No disponible | No disponible | No disponible en esta informacion | No disponible |

No hay datos sufientes para comparar capacidades generales con otros agentes GUI; la unica comparacion cuantitativa procede de la propia model card frente a su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion en la model card.
- Alucinacion: no hay medicion de alucinacion; el riesgo principal es el error de accion (clic o gesto incorrecto). En lazo cerrado, 4 de 32 episodios con `dexter-tcq3-v2.bin` terminan con resultado distinto al de float32.
- Limitacion de acciones: el modelo no tiene teclado; la extension debe emitir `Type`, `Press Enter` y `Scroll` por su cuenta, por lo que la cobertura depende del software cliente.
- Idioma: la model card declara ingles y ruso; la etiqueta de HF solo incluye ingles.
- Contexto: la longitud de contexto no esta publicada, lo que impide proyectar tareas muy largas.
- Licencia: Apache 2.0 permite uso comercial; verificar, no obstante, las condiciones del modelo base SteelmanLabs/Dexter-1-0.8B y de T-Decision-1-2B, no incluidas en esta ficha.
- Formato propietario: los `.bin` no se cargan con `transformers`; el uso exige el runtime de Dexterity (`runtime/src/bundle.js`) y la extension correspondiente. Hay que elegir el bundle segun la version: hasta 0.2.1 usa `dexter-tcq3.bin`; desde 0.3.0, `dexter-tcq3-v2.bin` y el planificador `t-decision-1-2b-tcq4.bin`.
- Dependencia de capacidades WebGPU: sin `shader-f16` el consumo de memoria sube (3,1 GB con `dexter-tcq3.bin`) y el rendimiento puede degradarse.
- Puntero: la maxima desviacion de 17,4 px (v2) o 256 px (`dexter-tcq3.bin`) puede ser critica en elementos pequenos de la interfaz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Dexterity
- Pagina del proyecto: https://iamwavecut.github.io/Dexterity/
- Repositorio GitHub: https://github.com/iamwavecut/Dexterity
- Informe con todas las mediciones: https://github.com/iamwavecut/Dexterity/blob/main/research/README.md
- Chrome Web Store: https://chromewebstore.google.com/detail/ckcmmndmadbpgfglmnccdbdlhabndoml
- Firefox Add-ons: https://addons.mozilla.org/firefox/addon/dexterity-local-browser-agent/
- ZIP de la ultima version: https://iamwavecut.github.io/Dexterity/#zip
- Modelo base Dexter-1: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base T-Decision: https://huggingface.co/t-tech/T-Decision-1-2B
- Runtime de bundles: https://github.com/iamwavecut/Dexterity/blob/main/runtime/src/bundle.js
- Herramienta de exportacion Dexter-1: https://github.com/iamwavecut/Dexterity/blob/main/tools/export_tcq.py
- Herramienta de exportacion del planificador: https://github.com/iamwavecut/Dexterity/blob/main/tools/export_planner.py
- Creditos audiovisuales: https://github.com/iamwavecut/Dexterity/blob/main/release/media/CREDITS.md
- Video de demostracion: https://huggingface.co/WaveCut/Dexterity/resolve/main/media/promo.mp4
- Video de tareas de benchmark: https://huggingface.co/WaveCut/Dexterity/resolve/main/media/bench-tasks.webm
