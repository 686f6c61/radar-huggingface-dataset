# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Muse-Glimmer-30B (desarrollado por el equipo Muse Glimmer) realizada por Xylolabs para su ejecucion en aceleradores Tensix de Tenstorrent, en concreto las arquitecturas Wormhole y Blackhole. El modelo base es un modelo de 30.000 millones de parametros orientado a tareas agenticas en dispositivo (on-device), con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Esta version no altera la arquitectura del modelo original: se limita a aplicar cuantizacion de bloque en punto flotante (block floating point, BFP) a las capas de atencion y MLP, dejando el resto de pesos en bfloat16.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un modelo de 30B en hardware no-GPU (NPUs Tensix) mediante el stack tt-metal, ttnn y tt-forge, con dos formatos empaquetados de 19,5 GB (BFP4) y 32,1 GB (BFP8). Esto reduce de forma sustancial los requisitos de memoria frente a los pesos en bf16 y abre la puerta a inferencia local en aceleradores de bajo consumo. La licencia es Apache 2.0, heredada del modelo base.

El modelo se distribuye en safetensors con metadatos de cuantizacion especificos (quant4.json, indices de pesos) y scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) para validar la conversion a los tipos bfloat4_b y bfloat8_b de ttnn. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (empaquetados para ttnn: bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B mas alla de que es un modelo multimodal de tipo image-text-to-text integrado en transformers 5.x bajo la clase `MuseGlimmerForConditionalGeneration`. Se sabe que la cuantizacion de Xylolabs aplica block floating point unicamente a las capas de atencion y MLP, manteniendo el resto de los pesos en bfloat16, lo que sugiere que el modelo combina modulos de vision y de lenguaje con un tronco transformer estandar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion BFP para Tensix: el formato BFP4 empaqueta el modelo en 19,537 GB con una divergencia KL media de 0,03407 frente a bf16, mientras que BFP8 ocupa 32,119 GB con una KL media de 0,00089. La evaluacion KL se realizo sobre 15.880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat, estableciendo un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Razonamiento agentico en dispositivo, segun la denominacion del modelo base ("An On-Device Agentic Model").
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: sugerido por la orientacion agentica del modelo base, sin detalles tecnicos disponibles.
- Capacidades multilingues: no confirmadas; la evaluacion cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistentes locales en dispositivos con NPU Tensix: el modelo puede ejecutarse en Wormhole o Blackhole con el formato BFP4 (19,5 GB), lo que permite desplegar un modelo de 30B en hardware de bajo consumo sin GPU dedicada, ideal para asistentes de escritorio o embebidos.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en un flujo conversacional.
- Agentes autonomos en el borde: la orientacion agentica del modelo base permite construir flujos de razonamiento multi-paso ejecutados integramente en el dispositivo, reduciendo la dependencia de la nube y la latencia de red.
- Atencion al cliente en ingles y coreano: la evaluacion KL sobre ambos idiomas sugiere un rendimiento aceptable en esas lenguas, lo que permite desplegar chatbots multi-turno con contexto conversacional.
- Prototipado e investigacion en hardware Tenstorrent: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la conversion de pesos y comparar BFP4 frente a BFP8 en terminos de fidelidad (KL) y tamano, util para estudiar el impacto de la cuantizacion BFP en modelos multimodales.
- Despliegue en pipelines de CI con tt-metal: el demo `text_demo.py` con configuracion `dp1-tp4-b1-greedy` permite integrar pruebas de inferencia reproducibles en el ciclo de desarrollo sobre mallas Tensix.
- Inferencia con memoria restringida: el formato BFP8 (32,1 GB) ofrece una fidelidad casi identica a bf16 (KL 0,00089) con un ahorro de memoria significativo, adecuado para entornos donde prima la calidad sobre el tamano.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 19,537 | 0,03407 |
| Xylolabs BFP8 | 32,119 | 0,00089 |

La KL se calculo sobre 15.880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. El limite de aceptacion es 1,5 veces la KL media de la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: BFP4 requiere aproximadamente 19,5 GB de memoria empaquetada; BFP8, unos 32,1 GB. El repositorio completo ocupa 109,9 GB porque incluye ambos formatos y posibles artefactos adicionales.
- Hardware objetivo: NPUs Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No esta pensado para GPU convencional, aunque los pesos en safetensors podrian cargarse en GPU con transformers 5.22.1 o superior.
- GPU de consumo: no es el objetivo del modelo; un modelo de 30B en bf16 no cabe en GPUs de consumo tipicas (24 GB o menos). El formato BFP4 empaquetado (19,5 GB) si cabria en una RTX 4090 de 24 GB, pero el formato esta disenado para ttnn, no para CUDA.
- Opciones de despliegue: tt-metal v0.81.1 con ttnn y tt-forge (ruta oficial); transformers 5.22.1 o superior con `AutoModelForImageTextToText` para carga en otros backends; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix (BFP4/BFP8) | 30B | no disponible | Apache 2.0 | Hugging Face (Xylolabs) | Cuantizado para NPU Tensix, multimodal |
| Muse-Glimmer-30B (base) | 30B | no disponible | Apache 2.0 | Hugging Face (meta-models) | Pesos originales en bf16, referencia de calidad |
| Alternativas de 30B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03407 frente a bf16, que puede degradar la calidad en tareas sensibles; BFP8 es practicamente indistinguible (0,00089).
- La evaluacion de fidelidad solo cubre ingles y coreano, por lo que el comportamiento en castellano u otros idiomas no esta validado.
- No hay datos publicados de sesgos, alucinacion o rendimiento en tareas de razonamiento para este modelo.
- El modelo esta optimizado para Tensix; usarlo en GPU o CPU requiere cargar los safetensors con transformers 5.22.1+, sin las ventajas de memoria del formato empaquetado.
- La licencia Apache 2.0 incluye un `USAGE_POLICY.md` del modelo base que debe revisarse antes de uso comercial.
- La informacion sobre tool calling, modo thinking y contexto maximo no esta confirmada, lo que limita la planificacion de despliegues agenticos complejos.
- El repositorio incluye scripts de terceros (`pack_tensix.py`, `verify_grid.py`) bajo la misma licencia; su validacion en produccion corre por cuenta del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper (arXiv 2610.24628): https://arxiv.org/abs/2610.24628
- Benchmarks completos: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix/blob/main/LICENSE
