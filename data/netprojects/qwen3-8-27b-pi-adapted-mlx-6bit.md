# netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-6bit es una conversión a formato MLX (cuantización de 6 bits, afín, grupo 64) del adaptador publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programación pi (Earendil Works), especializado en tareas de ingeniería de software y de terminal. La conversión la firma netprojects y está pensada para Apple Silicon mediante mlx-lm y mlx-vlm.

El artefacto pesa 23,1 GB e incluye el encoder de visión y la capa MTP de Qwen, por lo que mantiene la modalidad imagen-texto-texto además del uso text-only. Según los datos del autor, a 6 bits mantiene un 99,0 % de fidelidad en el siguiente token respecto a bf16 con una KL de 0,0015 frente a bf16, lo que lo sitúa como el equilibrio recomendado entre tamaño y fidelidad para Macs de 48 GB.

Es relevante ahora porque demuestra dos tendencias convergentes: adaptación mediante LoRA y RL de un modelo generalista para tareas de agente reales, con mejoras publicadas notables en Terminal-Bench 2.1 (39,5 % a 55,8 %) y SWE-bench Pro (29,4 % a 62,7 %), y distribución de esas capacidades en peso cuantizado ejecutable localmente en hardware de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8 (identificador qwen3_5) con encoder de visión y capa MTP; conversión MLX + LoRA fusionado del adaptador pi |
| Parametros totales | 27B (según la denominación del modelo base; recuento sin verificar por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín con grupo 64 (build publicado); la familia ofrece además 8, 4, 3, 2.5 y bf16, y GGUF Q8_0, Q6_K, Q4_K_M, Q3_K_M e IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 23,1 GB); existe un LoRA aparte de 638 MB para mlx-lm |
| Libreria | mlx (tags mlx-lm y mlx-vlm) |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revisión e786f84) sobre Qwen/Qwen3.8-27B (revisión 3756181) |

## Arquitectura y entrenamiento

El modelo es una pila transformer de Qwen3.8 de 27B parámetros a la que se ha fusionado el LoRA de harness-hub y se ha convertido a MLX mediante mlx-vlm, conservando el encoder de visión y la capa MTP (multi-token prediction) del modelo original. Las capas lineales se cuantizan a 6 bits con cuantización afín y tamaño de grupo 64, lo que reduce el repositorio a 23,1 GB frente a los 55,6 GB del build bf16.

La adaptación de harness-hub se entrenó con aprendizaje por refuerzo usando AsyncGRPO en la librería TRL, optimizando para comportamiento de agente pi en tareas de ingeniería de software y de terminal. El adaptador se entrenó y evaluó con el modo think desactivado, y todos los resultados publicados (Terminal-Bench 2.1 y SWE-bench Pro) se obtuvieron sin razonamiento extendido, además de reducir el número de llamadas a herramientas por tarea entre un 55 % y un 64 %. La tokenización y la plantilla de conversación son las de harness-hub, sin cambios en el vocabulario.

## Capacidades

- Generación de texto conversacional en modo chat multi-turno.
- Comprensión de imágenes (image-text-to-text) con preguntas y respuestas sobre capturas, errores de terminal y contenido visual.
- Agente de programación: resolución de tareas de software-engineering y de terminal con edición de ficheros y ejecución de comandos.
- Llamada a herramientas compatible con la API Chat Completions de OpenAI (api: openai-completions en pi).
- Capacidades de agente multi-paso con reducción del número de invocaciones de herramientas respecto al modelo base.
- Modo de razonamiento "think" disponible en el modelo base, aunque desactivado por defecto en esta adaptación.
- Decodificación con MTP de Qwen conservada en la conversión.

## Casos de uso

- Agente local de corrección de tests: lanzar pi contra un repositorio para diagnosticar y arreglar pruebas fallidas, por ejemplo con el comando `pi --provider local --model ... --print "Find out why the tests in tests/test_parser.py fail and fix the bug."`. Adecuado porque el adaptador se entrenó explícitamente sobre tareas de agente en terminal con SWE-bench Pro como referencia.
- Automatización de tareas de línea de comandos en un Mac: interpretación de salida de terminal, encadenado de comandos y reparación de errores sin salir del equipo, gracias a la integración servidor OpenAI-compatible de mlx-lm.
- Asistente de código en un IDE local o en LM Studio: autocompletado, generación de funciones y refactorización sin enviar código a servicios externos, con pesos de 23,1 GB que caben en Macs de 48 GB.
- Triage visual de entornos de desarrollo: analizar capturas de terminal o de interfaz y describir el error o los pasos siguientes mediante mlx-vlm con un prompt de imagen.
- Evaluación de agentes sobre repositorios propios: ejecutar el modelo como agente base en pipelines de evaluación con Chat Completions y thinking off para comparar tasas de resolución en benchmark internos.
- Sustituto local del modelo base para tareas generales de ingeniería de software: escribir funciones, scripts de parseo o utilidades de formato, como el ejemplo del autor de conversión de "1.5M" a bytes en Python.
- Prototipado de pipelines de agentes sin coste de API: servir el modelo con `mlx_lm.server` en localhost y conectarlo a orquestadores compatibles con la API OpenAI.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (modo thinking off, bajo el agente pi), comparados con el modelo base:

| Benchmark | Qwen3.8-27B base | Qwen3.8-27B-pi-adapted |
|---|---|---|
| Terminal-Bench 2.1 | 39.5 % | 55.8 % |
| SWE-bench Pro (hard 51) | 29.4 % | 62.7 % |
| Llamadas a herramienta por tarea | referencia | 55-64 % menos |

Fidelidad de los builds MLX frente al build bf16 (porcentaje de mismo siguiente token y divergencia KL):

| Build | Tamano | Mismo siguiente token | KL vs bf16 |
|---|---|---|---|
| 6-bit (este) | 23.1 GB | 99.0 % | 0.0015 |
| 8-bit | 30.0 GB | 99.1 % | 0.0004 |
| 4-bit | 16.3 GB | 95.6 % | 0.0201 |
| 3-bit | 13.8 GB | 91.4 % | 0.0884 |
| 2.5-bit (solo texto) | 11.8 GB | 85.5 % | 0.2363 |
| bf16 | 55.6 GB | referencia | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingües para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: 23,1 GB de pesos; el autor recomienda al menos 48 GB de memoria unificada para este build de 6 bits.
- GPU recomendadas: Apple Silicon en Mac con 48 GB o más (M 系列 Pro/Max/Ultra); el build de 8 bits requiere 64 GB y up; el bf16, 128 GB.
- Caben en consumer GPU: los builds de 3 y 2,5 bits (13,1 y 11,5 GB) están indicados para Macs de 24 GB; el de 4 bits (16,5 GB) para 32 GB; el de 6 bits para 48 GB.
- Opciones de despliegue: mlx-lm (servidor OpenAI-compatible), mlx-vlm (imagen), LM Studio con motor MLX; para GPUs no Apple existen builds GGUF para llama.cpp, Ollama y LM Studio (IQ2_M 10,2 GB, Q3_K_M 13,5 GB, Q4_K_M 16,8 GB, Q6_K 22,4 GB, Q8_0 29,0 GB).
- Latencia y throughput: no disponible en la información proporcionada.
- Ajuste de memoria opcional en Macs de 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800`, limpiando aplicaciones y manteniendo prompts de pocos miles de tokens.

## Comparativa con modelos similares

| Modelo | Build / uso | Tamano | Fidelidad / resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects Qwen3.8-27B-pi-adapted MLX 6-bit | MLX Apple Silicon, con visión | 23.1 GB | 99.0 % mismo token, KL 0.0015 | Apache 2.0 | Hugging Face (este repo) |
| netprojects Qwen3.8-27B-pi-adapted MLX 8-bit | MLX Apple Silicon | 30.0 GB | 99.1 % mismo token, KL 0.0004 | Apache 2.0 | Hugging Face |
| netprojects Qwen3.8-27B-pi-adapted GGUF (Q6_K) | llama.cpp, Ollama, LM Studio | 22.4 GB | no disponible | Apache 2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | LoRA original sobre Qwen3.8-27B | adaptador | resultados de agente de referencia del adaptador | se remite a la card original | Hugging Face |
| Qwen/Qwen3.8-27B | modelo base generalista | 27B | línea base de Terminal-Bench 2.1 y SWE-bench Pro | se remite a la card original | Hugging Face |

No se dispone de comparaciones con otros modelos de tamaño equivalente fuera de la familia Qwen3.8 en la información proporcionada.

## Limitaciones y advertencias

- Modo thinking: el adaptador se entrenó y evaluó con el modo de razonamiento desactivado; activar las etiquetas think puede degradar el comportamiento de agente respecto a los resultados publicados.
- API de llamadas a herramientas: debe usarse la API Chat Completions (`"api": "openai-completions"`), no la Responses API, porque el adaptador se entrenó sobre la primera.
- Tamaño de contexto: no se indica en la card, por lo que el número de tokens de ventana debe verificarse contra el modelo base antes de diseñar flujos con prompts largos.
- Idiomas: no disponibles; no hay garantía documentada de comportamiento multilingüe.
- Alucinación y sesgos: no hay evaluación publicada de sesgos ni de tasas de alucinación en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la card remite a la card original del adaptador para el método, los datos y los resultados completos; conviene revisar esa licencia y las condiciones de Qwen/Qwen3.8-27B.
- Plataforma: los pesos son MLX, por lo que solo se ejecutan en Apple Silicon; no sirven en GPUs NVIDIA o AMD sin usar los builds GGUF equivalentes.
- Memoria: en Macs de 16 GB solo encajan los builds de 2,5 bits o IQ2_M con ajustes de memoria, con pérdida apreciable de fidelidad (85,5 % de mismo token y KL 0,2363 en el build de 2,5 bits).
- Fiabilidad: no se han publicado datos de latencia ni de throughput, y las mejoras del benchmark provienen del autor del adaptador, no de una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX alternativos: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16 , https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
