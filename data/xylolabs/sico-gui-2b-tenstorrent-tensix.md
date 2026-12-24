# Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix

## Resumen
Sico-GUI-2B es un modelo multimodal de tipo vision-language (imagen + texto → texto) desarrollado por Microsoft Sico, disenado como agente GUI para Android. Observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Deriva de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de un bucle de "co-evolucion datos-modelo".

La ficha que nos ocupa, Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix, es una version cuantizada del modelo base especificamente preparada para el acelerador Tensix de Tenstorrent (Blackhole). Xylolabs publica pesos en formato block-floating-point (bfp4 y bfp8) tanto para el codificador de vision como para el modelo de lenguaje, manteniendo embeddings, normalizaciones, convoluciones y la cabeza de salida en BF16.

Su relevancia ahora es que permite ejecutar un VLM de 2B con contexto de 262 144 tokens sobre hardware Tenstorrent (TT-QuietBox 2) con latencias de decodificacion del orden de 100-276 tok/s y consumo de 63-200 W, ampliando la disponibilidad de modelos GUI-agent fuera de las GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto); base Qwen3.5-2B |
| Parametros totales | 2B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | BFP4 y BFP8 (block-floating-point) en pesos; embeddings, norms, convoluciones y output head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento
Sico-GUI-2B es un modelo multimodal decoder-only afinado desde Qwen3.5-2B. Recibe como entrada una tarea de usuario en texto, una captura de pantalla del estado actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de un bloque de tool-call con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias repartidos en 7 rondas, usando el esquema de co-evolucion datos-modelo del proyecto Sico (las interacciones del modelo alimentan la siguiente ronda de datos). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La variante de Xylolabs aplica cuantizacion GPTQ con formatos block-floating-point propios de Tensix. Los resultados reportados indican 150 matrices cuantizadas en el language_model y 98 en el vision_encoder, con un PCC minimo de salida de 0,989710/0,989348 en bfp4 (rel-L2 medio 0,11553/0,11645) y 0,999955/0,999953 en bfp8 (rel-L2 medio 0,00770/0,00772). La paridad frente a la referencia en CPU se verifico con 32/32 greedy en todos los casos.

## Capacidades
- Generacion de texto multimodal: razonamiento sobre capturas de pantalla combinadas con instrucciones en lenguaje natural.
- Agente GUI para Android: emision de acciones estructuradas (tap, type, scroll, navigate, answer) en formato tool-call JSON etiquetado en XML.
- Razonamiento multi-paso con resumenes de pasos previos para tareas de extremo a extremo.
- Soporte de tool calling / function calling mediante bloques estructurados en la salida.
- Contexto muy largo (262 144 tokens), adecuado para historiales extensos de interaccion.
- Modo thinking: produce un bloque de razonamiento antes de la accion (etiquetas think, segun el formato descrito en la model card).
- Capacidades multilingues: no disponible.
- Vision: codificador de vision incluido y cuantizado (98 matrices en el vision_encoder).

## Casos de uso
- Automatizacion de pruebas de UI en Android: el modelo recibe la captura actual y una instruccion en lenguaje natural y emite la accion a ejecutar, lo que permite generar trazas de interaccion reproducibles sin escribir selectores.
- Agentes de accesibilidad: asistir a usuarios mediante instrucciones en lenguaje natural que se traducen en acciones concretas sobre la pantalla, con el bloque de razonamiento documentando cada decision.
- Orquestacion de flujos largos en movil: con 262 144 tokens de contexto, el agente puede mantener el historial de pasos y resumenes a lo largo de tareas extensas sin perder estado.
- Despliegue en borde o entornos de bajo consumo: las cifras reportadas (63-200 W en Blackhole) permiten ejecutar el VLM en equipos Tenstorrent y no en GPU convencionales, util en escenarios con restricciones energeticas.
- Investigacion en co-evolucion datos-modelo: el modelo sirve como referencia para reproducir el bucle Sico y comparar variantes cuantizadas (bfp4 frente a bfp8) manteniendo paridad con la version de precision.
- Evaluacion de cuantizacion block-floating-point en VLMs: los ficheros incluyen metricas de PCC y rel-L2 por subsistema, lo que facilita auditar el impacto de bfp4/bfp8 frente a BF16 en tareas GUI.

## Benchmarks y rendimiento
Los datos disponibles son medidas de rendimiento en Tenstorrent Blackhole (p300c, 180 W TDP, batch 1, sin MTP, max_seq=4224) con tensix-runner:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4 | 1 | 5.928,38 | 164,61 | 158,74 | 185,06 | 65,8 | 0,356 | 32/32 |
| bfp4 | 2 | 8.362,56 | 186,74 | 183,27 | 205,44 | 104,2 | 0,507 | 32/32 |
| bfp4 | 4 | 7.806,07 | 247,49 | 239,12 | 276,28 | 192,7 | 0,697 | 32/32 |
| bfp8 | 1 | 6.493,17 | 102,71 | 101,59 | 110,24 | 63,0 | 0,571 | 32/32 |
| bfp8 | 2 | 6.554,42 | 136,80 | 133,25 | 155,33 | 111,3 | 0,716 | 32/32 |
| bfp8 | 4 | 8.253,00 | 205,54 | 197,03 | 217,64 | 200,6 | 0,922 | 32/32 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole (p300c, 180 W TDP), con soporte para 1, 2 o 4 chips en configuraciones TP (FABRIC_1D_RING).
- Tamano del repositorio: 8,9 GB (incluye ambas carpetas bfp4 y bfp8); no se indica por separado el peso de cada carpeta.
- GPU convencionales: no disponible informacion sobre ejecucion en CUDA ni sobre requisitos de VRAM; el despliegue documentado es en Tenstorrent.
- Opciones de despliegue: tensix-runner y tensix-kernels (repositorios de Xylolabs), invocando la carpeta bfp4 o bfp8 directamente.
- Ejemplo de uso: `tensix-runner run bfp4 --kernels --image screen.png --prompt "Click the settings button."`
- Latencia y throughput: 102,71-276,28 tok/s en decodificacion segun carpeta y numero de chips; prefill pp512 entre 5.928 y 8.362 tok/s; energia 0,356-0,922 J/tok (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-2B (base) | 2B | 262 144 | MIT | Hugging Face (microsoft) | Modelo original en BF16 |
| Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face (microsoft) | Variante pequena de la misma familia |
| Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face (microsoft) | Variante mayor de la misma familia |
| Sico-GUI-9B | 9B | no disponible | MIT | Hugging Face (microsoft) | Variante mayor de la misma familia |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix | 2B | 262 144 | MIT | Hugging Face (Xylolabs) | Cuantizado bfp4/bfp8 para Tenstorrent |

No se dispone de comparativa de calidad frente a otros agentes GUI (benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no disponible informacion especifica.
- Riesgo de alucinacion: no hay mediciones aportadas; en un agente GUI, una accion erronea puede ejecutar operaciones no deseadas en el dispositivo, por lo que conviene validar acciones en produccion.
- La cuantizacion bfp4 introduce una degradacion no trivial: PCC minimo de salida 0,9897 y rel-L2 medio 0,1155, frente a 0,99995 y 0,0077 en bfp8. Para tareas sensibles a precision es recomendable usar bfp8.
- Soporte de idiomas no documentado; no asumir cobertura multilingue fuera de lo verificado.
- Despliegue restringido al stack de Tenstorrent; no hay instrucciones ni garantias de ejecucion en CUDA, llama.cpp o vLLM.
- Las cifras de rendimiento dependen de configuracion concreta (p300c, 180 W TDP, batch 1, sin MTP, max_seq=4224, version concreta de tensix-runner); no son extrapolables sin reproducir el mismo entorno.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT, permisiva para uso comercial, con las obligaciones habituales de atribucion; conviene revisar la licencia del modelo base microsoft/Sico-GUI-2B.

## Enlaces
- Modelo cuantizado: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (donde reside el repositorio de kernels/scripts referenciado por los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Hugging Face Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo Harness (Sico GUI): https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo Qwen3.5-2B (base de Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes de la familia: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-4B · https://huggingface.co/microsoft/Sico-GUI-9B
