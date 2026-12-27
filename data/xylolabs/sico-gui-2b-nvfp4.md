# Xylolabs/Sico-GUI-2B-NVFP4

## Resumen

Sico-GUI-2B-NVFP4 es la version cuantizada en NVFP4 (4 bits de peso, W4A16) de Sico-GUI-2B, un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Sico. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, reduce el checkpoint a 2,46 GB mediante cuantizacion NVFP4 con ModelOpt, manteniendo una divergencia KL media de 0,06009 frente a BF16.

La relevancia de esta ficha radica en que permite ejecutar un agente GUI de 2B parametros con ventana de 262.144 tokens en hardware modesto, incluido un NVIDIA DGX Spark, usando vLLM con el backend `modelopt_fp4`. El modelo base se deriva de Qwen3.5-2B y se entreno mediante siete rondas de co-evolucion datos-modelo, un paradigma en el que las interacciones del agente alimentan la siguiente iteracion de entrenamiento.

La licencia MIT del checkpoint original se mantiene en esta cuantizacion, lo que facilita su integracion en productos comerciales siempre que se respeten las condiciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-2B |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 32.768 tokens en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits); el autor menciona tambien una variante con activaciones en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB; pesos cuantizados de 2,46 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM decoder-only multimodal que toma como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se obtuvo por fine-tuning de Qwen3.5-2B a lo largo de siete rondas de co-evolucion datos-modelo, con un computo total de 3,2 dias sobre 8 x NVIDIA H20 entre octubre y diciembre de 2026.

La cuantizacion NVFP4 se realizo con ModelOpt y se publico el 21 de diciembre de 2026, con una actualizacion el 23 de diciembre que reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion. El autor reporta que, con solo pesos redondeados, la perplejidad en WikiText-2 pasa de 22,0 (BF16) a 22,7 (NVFP4) y en el conjunto held-out de 28,0 a 28,9; si se cuantizan tambien las activaciones a 4 bits, la perplejidad sube a 23,9 y 31,8 respectivamente.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Soporte de tool calling mediante bloques de llamada a herramienta con JSON etiquetado en XML.
- Razonamiento multi-paso con resumenes de pasos previos como entrada.
- Modo de pensamiento (thinking) configurable; las evaluaciones del autor se hicieron con thinking desactivado.
- Comprension de imagenes (pipeline image-text-to-text).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente puede recorrer flujos de UI emitiendo taps y scrolls sobre capturas reales, util para generar pruebas end-to-end sin scripts fragiles.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras o visuales, aprovechando la ventana de 262.144 tokens para mantener contexto de la sesion.
- RPA movil en empresas: sustituir automatizaciones basadas en coordenadas por un agente que razona sobre el estado visual de la pantalla y se adapta a cambios de layout.
- Soporte remoto automatizado: diagnosticar pantallas de error o flujos de configuracion y emitir la secuencia de acciones correctiva, con resumenes de pasos para trazabilidad.
- Investigacion en agentes GUI: servir como punto de partida para experimentos de co-evolucion datos-modelo o para comparar estrategias de accion sobre el mismo entorno Android.
- Despliegue en dispositivos perifericos o estaciones de trabajo: al ocupar 2,46 GB en NVFP4, puede ejecutarse en un DGX Spark o en GPUs consumer con suficiente VRAM para servir un agente local sin depender de la nube.
- Generacion de datos sinteticos de interaccion: usar el agente para producir trayectorias etiquetadas que alimenten el siguiente ciclo de entrenamiento del propio modelo.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (comparacion frente a BF16, con escalas de peso aplicadas por vLLM):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 2,46 GB | no disponible |
| WikiText-2 KL | 0,04704 | referencia |
| Chat KL | 0,07098 | referencia |
| Held-out KL | 0,06226 | referencia |
| Mean KL | 0,06009 | referencia |
| Top-1 agreement | 88,38% | referencia |
| Answers (6/7) | 6/7 | 6/7 |
| Perplejidad WikiText-2 (DGX Spark) | 22,7 | 22,0 |
| Perplejidad held-out (DGX Spark) | 28,9 | 28,0 |
| Preguntas cortas correctas (60) | 52 | 55 |

El autor indica que, con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 23,9 (WikiText-2) y 31,8 (held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 2,46 GB; con overhead de KV cache y activaciones, se recomienda al menos 6-8 GB para la ventana de 32.768 tokens indicada en el quickstart.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev1031), GPUs con soporte NVFP4 como Blackwell (B200, RTX 50) y, en general, cualquier GPU con suficiente VRAM para el backend `modelopt_fp4`.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM y soporte del backend de cuantizacion; el autor no detalla modelos concretos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-NVFP4 | 2B | 262.144 | MIT | Hugging Face, 125 descargas |
| microsoft/Sico-GUI-2B (BF16) | 2B | 262.144 | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | MIT | Hugging Face |

La comparativa con modelos de la misma categoria (agentes GUI para Android) no esta disponible en la informacion proporcionada; la familia Sico-GUI es la referencia directa.

## Limitaciones y advertencias

- Alucinacion: como todo LM generativo, puede emitir acciones incoherentes con el estado real de la pantalla; el autor no reporta tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens es del modelo base; el ejemplo de despliegue limita a 32.768 tokens por defecto. Los idiomas soportados no se detallan.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, pero se debe mantener la atribucion al checkpoint original de Microsoft Sico.
- Caveat de produccion: la actualizacion del 23 de diciembre de 2026 reemplazo los pesos; descargas anteriores a esa fecha deben renovarse. La cuantizacion solo redondea pesos (W4A16); si se cuantizan activaciones a 4 bits, la perplejidad empeora de forma notable.
- El modelo esta especializado en GUI Android; su uso fuera de ese dominio no esta validado.
- El recuento de parametros no esta verificado por Hugging Face, por lo que el tamano de pesos y la VRAM deben tomarse de los datos del autor, no del recuento automatico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4/blob/main/accuracy-by-size.csv
