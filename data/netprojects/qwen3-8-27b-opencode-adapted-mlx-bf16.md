# netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16

## Resumen

`netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16` es una conversion a formato MLX en precision bf16 del adaptador LoRA publicado por harness-hub, fusionado sobre el modelo base Qwen3.8-27B y orientado a tareas de agente de programacion dentro de OpenCode. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX, con soporte tanto de texto como de imagen (pipeline `image-text-to-text`) y con el codificador de vision y la capa MTP de Qwen incluidas en la conversion.

El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para actuar como el modelo detras del agente de programacion OpenCode en tareas de ingenieria de software y terminal. Segun los resultados publicados por el autor del adaptador, con el modo de razonamiento desactivado mejora SWE-bench Pro (hard 51) del 35,3% al 51,0% y Terminal-Bench 2.1 del 46,4% al 52,4% respecto al modelo base, igualando al base con razonamiento activo a maximo esfuerzo pero generando aproximadamente una sexta parte de los tokens.

Esta build bf16 es la referencia de fidelidad de la familia de cuantizaciones MLX publicadas por netprojects (que incluye variantes de 3, 4, 6 y 8 bits, ademas de un adaptador LoRA suelto). Con 55,6 GB de pesos, esta orientada a Macs de 128 GB o superiores; para equipos con menos memoria el autor recomienda las builds cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con codificador de vision y capa MTP; adaptador LoRA fusionado sobre el modelo base |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el nombre indica 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye tambien 3-bit, 4-bit, 6-bit y 8-bit en MLX, y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bf16), 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B (revision `3756181`) y le aplica el adaptador LoRA de harness-hub (revision `b4171c0`), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL sobre tareas de ingenieria de software y terminal dentro del agente OpenCode. La conversion a MLX se realizo con mlx-vlm e incluye el codificador de vision y la capa MTP (multi-token prediction) de Qwen, lo que permite tanto inferencia de texto como de imagen-texto. Los pesos se mantienen en bf16 sin cuantizacion, por lo que esta build sirve como referencia de fidelidad frente a las variantes cuantizadas.

El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin cambios, manteniendo el mismo vocabulario y formato de llamadas a herramientas que Qwen3.8-27B (formato XML de Qwen). El adaptador fue entrenado y evaluado con el modo de razonamiento desactivado (etiquetas think desactivadas), y el autor recomienda mantenerlo asi en produccion.

## Capacidades

- Generacion de texto y razonamiento en tareas de programacion y uso de terminal.
- Comprension de imagenes (capturas de pantalla, errores de terminal) mediante el pipeline `image-text-to-text` y mlx-vlm.
- Soporte de tool calling / function calling en el formato XML de Qwen.
- Uso como agente de programacion multi-paso en OpenCode, con integracion mediante servidor compatible con OpenAI de mlx-lm.
- Modo de razonamiento (etiquetas think) disponible pero desactivado por defecto y no recomendado para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion en local con OpenCode: servir el modelo con `mlx_lm.server` y configurarlo como proveedor local en `~/.config/opencode/opencode.json` para resolver tareas como depurar tests fallidos o corregir bugs en el repositorio, aprovechando el entrenamiento especifico del adaptador para este flujo.
- Depuracion asistida por capturas de pantalla: con mlx-vlm, pasar una imagen de la terminal o del IDE y pedir al modelo que identifique el error mostrado, util en entornos donde no se puede copiar el texto del error.
- Automatizacion de tareas de terminal: el adaptador fue entrenado en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan su salida y corrigen el siguiente paso.
- Generacion de codigo en pipelines locales: usar la API compatible con OpenAI de mlx-lm para integrar el modelo en scripts de revision o generacion de codigo en un flujo de desarrollo en Apple Silicon.
- Evaluacion de fidelidad de cuantizaciones: al ser la build bf16 de referencia, sirve para medir la perdida de fidelidad (KL y coincidencia de siguiente token) de las variantes de 3, 4, 6 y 8 bits en tareas concretas del propio usuario.
- Asistente de analisis de errores en documentacion tecnica: combinar entrada de imagen (diagramas, logs renderizados) y texto para explicar fallos en entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador original (harness-hub), evaluados en OpenCode con el modo de razonamiento desactivado:

| Benchmark | Modelo base | Adaptador | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4% | 52,4% | +6,0 puntos |

Ademas, el autor indica que con razonamiento desactivado el adaptador iguala al modelo base con razonamiento activo a maximo esfuerzo generando aproximadamente una sexta parte de los tokens.

Fidelidad de las builds MLX respecto a bf16 (datos del autor):

| Build | Tamano | Coincidencia de siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 98,7% | 0,0014 |
| 8-bit | 30,0 GB | 99,2% | 0,0004 |
| 4-bit | 16,3 GB | 96,7% | 0,0203 |
| 3-bit | 13,8 GB | 93,4% | 0,0812 |
| bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks del modelo base Qwen3.8-27B en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 55,6 GB de pesos en bf16; el autor recomienda Macs de 128 GB o superiores para esta build, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB o mas (Mac Studio, Mac Pro). No aplica a GPU NVIDIA/AMD en esta build concreta por el formato MLX.
- Cabe en GPU consumer: no en el sentido habitual; en Apple Silicon, las builds cuantizadas de la misma familia cubren 16 GB (GGUF IQ2_M, 10,2 GB), 24 GB (3-bit, 13,1-13,8 GB), 32 GB (4-bit, 16,3-16,5 GB), 48 GB (6-bit, 23,1 GB) y 64 GB (8-bit, 30,0 GB).
- Opciones de despliegue: mlx-lm (`mlx_lm.server` con API compatible con OpenAI), mlx-vlm (texto e imagen), LM Studio (MLX). Para llama.cpp/Ollama/LM Studio con GGUF existen builds separadas de la misma familia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16 | 27B (segun nombre, no verificado) | No disponible | SWE-bench Pro 51,0%; Terminal-Bench 2.1 52,4% (adaptador, thinking off) | Apache 2.0 | MLX safetensors, 55,6 GB |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | Igual que el anterior | No disponible | 98,7% de coincidencia con bf16, KL 0,0014 | Apache 2.0 | MLX, 23,1 GB (recomendada) |
| harness-hub/Qwen3.8-27B-opencode-adapted | Igual que el anterior | No disponible | Resultados originales del adaptador | Apache 2.0 | Adaptador LoRA sobre Qwen3.8-27B |
| Qwen/Qwen3.8-27B (base) | 27B (segun nombre, no verificado) | No disponible | SWE-bench Pro 35,3%; Terminal-Bench 2.1 46,4% | Apache 2.0 | Pesos originales |

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con el modo de razonamiento desactivado; activar las etiquetas think puede degradar el comportamiento esperado para el que fue ajustado.
- El recuento de parametros del repositorio no esta verificado; el tamano de 27B procede unicamente del nombre del modelo.
- No hay informacion sobre idiomas soportados ni sobre longitud de contexto en la documentacion proporcionada.
- Riesgo de alucinacion en tareas de codigo y terminal: como cualquier modelo de este tipo, puede proponer comandos o ediciones incorrectas; conviene ejecutar en entornos aislados y con revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- Esta build bf16 requiere 128 GB de memoria unificada en Apple Silicon; en equipos con menos memoria debe usarse una variante cuantizada, asumiendo la perdida de fidelidad indicada en la tabla.
- El formato MLX limita el despliegue a Apple Silicon en esta build; para otros entornos existen builds GGUF de la misma familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- OpenCode: https://opencode.ai
- Builds MLX cuantizadas: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit (y variantes 8-bit, 4-bit, 3-bit y adapter)
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor con selector de builds: https://huggingface.co/netprojects
