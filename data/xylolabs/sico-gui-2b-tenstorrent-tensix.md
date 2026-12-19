# Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix

## Resumen

Sico-GUI-2B es un modelo multimodal de tipo vision-language (imagen y texto a texto) desarrollado por Microsoft Sico, disenado especificamente como agente de interfaz grafica para Android. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Deriva de Qwen3.5-2B tras siete rondas de un proceso de co-evolucion datos-modelo, una metodologia en la que las interacciones del propio modelo alimentan la siguiente iteracion de datos de entrenamiento.

La ficha que nos ocupa, Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix, es una cuantizacion de ese modelo base para el hardware Tensix de Tenstorrent (Blackhole). Xylolabs publica pesos en formato block-floating-point (bfp4 y bfp8) que cubren tanto el codificador de vision como el modelo de lenguaje, manteniendo en BF16 las embeddings, normalizaciones, convoluciones y la cabeza de salida. El modelo base tiene 2.000 millones de parametros y una ventana de contexto de 262.144 tokens, y se distribuye bajo licencia MIT.

Su relevancia actual radica en dos frentes: por un lado, demuestra la viabilidad de ejecutar agentes GUI multimodales en aceleradores alternativos a las GPU convencionales (Tenstorrent Blackhole) con perdida de precision minima; por otro, la familia Sico-GUI (0,8B, 2B, 4B y 9B) ejemplifica un paradigma de entrenamiento auto-mejorable aplicado a un dominio concreto como es la automatizacion de moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto a texto), basada en Qwen3.5-2B |
| Parametros totales | 2B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Block-floating-point bfp4 y bfp8 (capa de vision y LM); embeddings, norms, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`) |
| Tamano del repo | 8,9 GB |
| Modelo base | microsoft/Sico-GUI-2B (relacion: quantized) |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un transformer decoder-only multimodal que acepta como entrada la tarea del usuario (texto), la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Se entreno entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias en total a lo largo de siete rondas, bajo un esquema de co-evolucion datos-modelo: cada ronda acopla la generacion de nuevas interacciones con el refinamiento del modelo sobre los datos resultantes. El modelo se publico el 4 de diciembre de 2026.

La version de Xylolabs aplica cuantizacion block-floating-point especifica para Tensix. Segun la model card, la cuantizacion cubre 150 matrices del modelo de lenguaje y 98 del codificador de vision. Para bfp4 se reporta un PCC minimo de salida de 0,989710 en el LM y 0,989348 en el codificador de vision, con un error relativo L2 medio de 0,11553 y 0,11645 respectivamente. Para bfp8, el PCC minimo sube a 0,999955 y 0,999953, con error relativo L2 medio de 0,00770 y 0,00772. En ambos casos se preserva la paridad 32/32 en decodificacion greedy frente a la referencia en CPU, con un PCC minimo por capa superior a 0,99996.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Comprension de imagenes (codificador de vision integrado en la cuantizacion).
- Emision de acciones estructuradas de interfaz grafica: tap, type, scroll, navigate y answer, en formato JSON etiquetado en XML.
- Soporte de tool calling mediante un bloque de llamada a herramienta por paso.
- Razonamiento multi-paso: recibe resumenes de pasos anteriores para mantener el estado de la tarea.
- Modo de razonamiento explicito: genera un bloque de razonamiento y resumen antes de la accion.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y la tarea del usuario y emite secuencias de acciones (tap, scroll, type) para completar flujos como configurar ajustes o rellenar formularios. Su contexto de 262.144 tokens permite mantener historiales largos de pasos.
- Agentes GUI en hardware Tenstorrent: las carpetas bfp4 y bfp8 permiten desplegar el agente en Blackhole (TT-QuietBox 2) con 164-276 tok/s en generacion segun configuracion, util en entornos donde no se dispone de GPU NVIDIA.
- Testing automatizado de aplicaciones moviles: el modelo puede actuar como usuario sintetico que navega por la app y verifica flujos, emitiendo acciones estructuradas interpretables por un harness de pruebas.
- Asistentes de accesibilidad: dado un objetivo en lenguaje natural, el agente traduce la tarea en acciones concretas sobre la pantalla, lo que sirve de base para interfaces controladas por voz o texto.
- Investigacion en co-evolucion datos-modelo: la familia Sico-GUI y su paper asociado permiten reproducir y extender el bucle de entrenamiento con interacciones reales del agente.
- Evaluacion de cuantizacion en aceleradores alternativos: los datos de PCC y error L2 publicados permiten comparar bfp4 frente a bfp8 en terminos de fidelidad numerica y rendimiento energetico (0,356 J/tok en bfp4 con 1 chip frente a 0,571 J/tok en bfp8).
- Despliegue en produccion con vLLM o llama.cpp: el formato safetensors y la licencia MIT facilitan integrar el modelo base en pipelines de inferencia estandar fuera del hardware Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, reloj de stock, batch 1, decodificacion trazada de la ruta de texto, MTP desactivado, max_seq=4224):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4 | 1 | 5.928,38 | 164,61 | 158,74 | 185,06 | 65,8 | 0,356 | 32/32 greedy |
| bfp4 | 2 | 8.362,56 | 186,74 | 183,27 | 205,44 | 104,2 | 0,507 | 32/32 greedy |
| bfp4 | 4 | 7.806,07 | 247,49 | 239,12 | 276,28 | 192,7 | 0,697 | 32/32 greedy |
| bfp8 | 1 | 6.493,17 | 102,71 | 101,59 | 110,24 | 63,0 | 0,571 | 32/32 greedy |
| bfp8 | 2 | 6.554,42 | 136,80 | 133,25 | 155,33 | 111,3 | 0,716 | 32/32 greedy |
| bfp8 | 4 | 8.253,00 | 205,54 | 197,03 | 217,64 | 200,6 | 0,922 | 32/32 greedy |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son los de fidelidad de cuantizacion (PCC y error L2) y los de rendimiento en Blackhole recogidos arriba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 8,9 GB e incluye las dos variantes (bfp4 y bfp8). El modelo base de 2B en BF16 requeriria aproximadamente 4 GB de pesos, pero la cuantizacion Tensix esta pensada para ejecutarse en hardware Blackhole.
- GPU recomendadas: el modelo base puede ejecutarse en GPU NVIDIA (se entreno en 8 x H20), pero esta version cuantizada esta orientada a Tenstorrent Blackhole p300c.
- Hardware Tensix: 1, 2 o 4 chips Blackhole (TT-QuietBox 2), con configuraciones 1c, TP2 y TP4 sobre FABRIC_1D_RING.
- Opciones de despliegue: tensix-runner y tensix-kernels para Blackhole; para el modelo base en GPU, vLLM, llama.cpp o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: en Blackhole, entre 102,71 y 247,49 tok/s en tg128 segun carpeta y numero de chips; pp512 entre 5.928 y 8.362 tok/s. Energia entre 0,356 y 0,922 J/tok.
- Consumo: 65,8 W (bfp4, 1 chip) hasta 200,6 W (bfp8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Sico-GUI-2B (base) | 2B | 262.144 | MIT | GPU | Modelo original de Microsoft, sin cuantizar |
| Sico-GUI-0.8B | 0,8B | No disponible | MIT | GPU | Version menor de la misma familia |
| Sico-GUI-4B | 4B | No disponible | MIT | GPU | Version mayor de la misma familia |
| Sico-GUI-9B | 9B | No disponible | MIT | GPU | Version mayor de la misma familia |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix | 2B | 262.144 | MIT | Tenstorrent Blackhole | Cuantizacion bfp4/bfp8 para Tensix |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a la familia Sico-GUI ni frente a otros agentes GUI.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio no esta validado en la informacion disponible.
- La cuantizacion bfp4 introduce un error relativo L2 medio de aproximadamente 0,116, notablemente superior al de bfp8 (0,0077), lo que puede degradar tareas sensibles a precision.
- La paridad 32/32 greedy se verifico en decodificacion de texto; no se reportan pruebas equivalentes para la ruta multimodal completa.
- Los benchmarks de rendimiento se midieron con MTP desactivado y batch 1; el throughput puede variar con otras configuraciones.
- No se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion en acciones GUI: el modelo puede emitir acciones sobre elementos inexistentes o incorrectos; en produccion conviene validar cada accion contra el estado real de la pantalla.
- La licencia MIT permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
