# Xylolabs/Sico-GUI-9B-NVFP4

## Resumen

Sico-GUI-9B-NVFP4 es una version cuantizada en NVFP4 (4 bits) de microsoft/Sico-GUI-9B, un modelo multimodal de tipo image-text-to-text desarrollado por Microsoft dentro del proyecto Sico. El modelo original es un agente GUI para Android: observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta build concreta la publica Xylolabs y aplica cuantizacion NVFP4 con el objetivo de reducir el peso del checkpoint a 8,88 GB.

El modelo base parte de Qwen3.5-9B, con aproximadamente 9.000 millones de parametros y una longitud de contexto de 262.144 tokens, y se ha afinado durante siete rondas de "data-model co-evolution" sobre tareas de interfaz de Android. La cuantizacion NVFP4 permite ejecutar el modelo en GPUs con soporte de FP4 (arquitecturas Blackwell/Hopper con kernels adecuados), manteniendo una fidelidad razonable frente al BF16 de referencia segun las metricas KL publicadas por el autor de la cuantizacion.

La relevancia practica de esta ficha radica en que se trata de una cuantizacion experimental con una advertencia explicita: el propio autor indica que esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona. Por tanto, para produccion se recomienda usar el modelo original en BF16 o los ficheros GGUF alternativos hasta que se publique una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image + text -> text), derivado de Qwen3.5-9B |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), 4 bits, generada con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer decoder-only multimodal que acepta como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Se ha obtenido mediante fine-tuning de Qwen3.5-9B a lo largo de siete rondas de data-model co-evolution, un esquema en el que las trayectorias del agente alimentan un State Machine Graph (SMG) por aplicacion que, a su vez, genera nuevas tareas y datos de entrenamiento para la siguiente ronda. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 4,5 dias en total.

La cuantizacion NVFP4 la realiza Xylolabs sobre el checkpoint `8c59be4780` de microsoft/Sico-GUI-9B. Segun la model card, se ofrecen dos variantes de cuantizacion: W4A16 (pesos en FP4, activaciones en 16 bits) y W4A4 (pesos y activaciones en FP4), ambas con un tamano de 8,88 GB. La evaluacion de fidelidad se midio en una NVIDIA H200 con BF16 como referencia sobre 80 fragmentos de WikiText-2, 39 de chat sintetico y 40 de prosa reservada, a 512 tokens.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen (capturas de pantalla) y texto.
- Emision de acciones estructuradas de interfaz: tap, type, scroll, navigate y answer, en formato JSON con etiquetas XML.
- Soporte de tool calling / function calling mediante el bloque de accion estructurado.
- Comportamiento de agente multi-paso: el modelo recibe resumenes de pasos previos y planifica la siguiente accion.
- Modo de razonamiento explicito antes de la accion (bloque de reasoning y resumen de paso).
- Capacidad de operar tareas de extremo a extremo en Android (AndroidWorld, 116 tareas).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede ejecutar tareas guiadas sobre AndroidWorld o emuladores, emitiendo acciones estructuradas que un harness traduce a eventos de UI, lo que permite sustituir scripts fragiles por un agente que interpreta la pantalla.
- Asistentes de accesibilidad para usuarios con dificultades motoras: el modelo observa la pantalla y ejecuta acciones dictadas en lenguaje natural, aprovechando su contexto de 262.144 tokens para mantener el historial completo de la sesion.
- Agentes de soporte remoto: integrado en una herramienta de asistencia tecnica, el modelo puede reproducir pasos de configuracion en el dispositivo del usuario y responder preguntas intermedias con la accion "answer".
- Rellenado de formularios y flujos multi-pantalla: la capacidad de mantener resumenes de pasos previos permite completar procesos largos (registro, compras, ajustes) sin perder el estado.
- Generacion de datos sinteticos de interaccion: al ser MIT y estar disponible en safetensors, se puede usar para generar trayectorias etiquetadas que alimenten pipelines de entrenamiento propios.
- Evaluacion comparativa de agentes GUI: sirve como referencia cuantizada para medir el impacto de la cuantizacion NVFP4 frente al BF16 en tareas reales de AndroidWorld.
- Despliegue en entornos con VRAM limitada: la version NVFP4 (8,88 GB) permite servir el modelo en GPUs donde el BF16 de 9B no cabe con margen suficiente, siempre que se use un runtime compatible con FP4.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion medidas en una NVIDIA H200 con BF16 de microsoft/Sico-GUI-9B como referencia (512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,88 GB | 0,02971 | 0,03411 | 0,03401 | 0,03261 | 92,50% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8,88 GB | 0,07871 | 0,08044 | 0,08364 | 0,08093 | 87,74% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (por ejemplo, tasa de exito en AndroidWorld) para esta build cuantizada. La model card del modelo base menciona evaluacion en AndroidWorld (116 tareas), pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,88 GB en disco; con overhead de activaciones y cache KV se recomienda al menos 12-16 GB de VRAM para W4A16 y algo mas para W4A4 segun el runtime.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de fidelidad), H100, H20 y GPUs Blackwell con soporte nativo de FP4. Para cuantizacion NVFP4 se requiere hardware y kernels compatibles con FP4.
- Cabe en GPU consumer: si el runtime soporta NVFP4, podria ejecutarse en RTX 4090 (24 GB) y RTX 5090; no obstante, la disponibilidad de kernels FP4 en consumer es limitada y la model card no lo confirma.
- Opciones de despliegue: transformers (libreria declarada), vLLM (con la advertencia explicita de perdida de precision en esta build), y como alternativa los GGUF publicados por Xylolabs para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-NVFP4 | 9B | 262.144 | NVFP4 (W4A16 / W4A4) | MIT | Build cuantizada; advertencia de precision en vLLM |
| microsoft/Sico-GUI-9B | 9B | 262.144 | BF16 | MIT | Modelo original, referencia de fidelidad |
| microsoft/Sico-GUI-4B | 4B | no disponible | no disponible | MIT | Version menor de la misma familia |
| microsoft/Sico-GUI-2B | 2B | no disponible | no disponible | MIT | Version menor de la misma familia |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | no disponible | MIT | Version menor de la misma familia |

## Limitaciones y advertencias

- La model card advierte de que esta build NVFP4 puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; se recomienda usar microsoft/Sico-GUI-9B o los GGUF de Xylolabs hasta que exista una build corregida.
- La cuantizacion introduce divergencia respecto al BF16: Mean KL de 0,03261 (W4A16) y 0,08093 (W4A4), con Top-1 de 92,50% y 87,74% respectivamente.
- El modelo esta especializado en GUI de Android; su comportamiento fuera de ese dominio no esta documentado.
- Los idiomas soportados no estan indicados en la informacion disponible.
- Riesgo de alucinacion de acciones o interpretaciones erroneas de la pantalla: no hay datos publicados sobre tasas de error en tareas reales para esta build.
- Requiere hardware y kernels compatibles con NVFP4; el soporte en GPU consumer no esta confirmado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, ya que la informacion proporcionada solo indica MIT para Sico-GUI-9B.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede de la model card del modelo base.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- GGUF alternativos: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
