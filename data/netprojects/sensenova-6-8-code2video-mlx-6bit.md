# netprojects/SenseNova-6.8-Code2Video-MLX-6bit

## Resumen

SenseNova 6.8 Code2Video es un modelo de lenguaje y visión de 27.000 millones de parámetros desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B. Está especializado en la creación de vídeo programático: planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video` de SenseNova, inspecciona los fotogramas resultantes y los revisa iterativamente en turnos sucesivos. La variante aquí descrita es una conversión a MLX con cuantización de 6 bits del modelo de lenguaje (afín, grupo 64) y torre de visión en bf16, publicada por NetProjects (Internet Projects Ltd), sin afiliación con SenseTime ni Alibaba Cloud.

El modelo mantiene la arquitectura de Qwen3.8-27B, con decodificación autorregresiva estándar, capacidades multimodales imagen-texto y soporte de tool calling mediante bloques `tool_call` al estilo Qwen3. La conversión conserva el escalado YaRN del rope (factor 2) del config original, lo que permite contextos largos; se ha verificado la recuperación exacta de un dato situado en un prompt de 65.586 tokens en la build de 8 bits.

Esta ficha se centra en la build MLX de 6 bits, pensada para ejecución local en Apple Silicon. El repo ocupa 22,8 GB y los pesos se distribuyen en safetensors. La licencia es Apache-2.0, igual que el modelo original y Qwen3.8-27B. El checkpoint upstream no incluye cabeza de predicción multi-token (MTP), por lo que estas builds tampoco la tienen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), base Qwen3.8-27B, con torre de visión |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto largo con YaRN rope scaling factor 2; verificado 65.586 tokens en build de 8 bits |
| Tipos de cuantizacion | 6 bits afín grupo 64 para el LM; torre de visión en bf16; existen builds de 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros, y añade una torre de visión para entrada imagen-texto. SenseTime lo afina para la tarea Code2Video: el modelo genera código que produce vídeo (motion design, tipografía cinética, explicadores, historias de datos) y usa herramientas de renderizado para ejecutar ese código, inspeccionar los fotogramas y corregir. La conversión MLX cuantiza el LM a 6 bits con cuantización afín de grupo 64 y mantiene la torre de visión en bf16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el modelo original publica trayectorias de producción y una skill `code-video` con guías y prompts en el repositorio de GitHub de SenseNova. La build conserva el escalado YaRN del rope (factor 2) del config original, lo que habilita contextos largos; se verificó la recuperación exacta de un hecho en un prompt de 65.586 tokens en la build de 8 bits. No hay cabeza MTP.

## Capacidades

- Generación de texto y razonamiento multi-turno, con contexto largo gracias al escalado YaRN.
- Generación de código para creación de vídeo: planificación de escenas, timing, colores y renderizado mediante herramientas.
- Inspección y revisión de imágenes: describe y evalúa fotogramas renderizados para proponer cambios de layout.
- Tool calling / function calling: emite bloques `tool_call` al estilo Qwen3; `mlx_vlm.server` los devuelve como llamadas de herramienta OpenAI parseadas (`finish_reason: tool_calls`).
- Capacidades de agente multi-paso: planifica, ejecuta código, observa resultados y revisa en turnos sucesivos.
- Multimodal imagen-texto (pipeline `image-text-to-text`).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Creación de vídeo programático: el modelo planifica una pieza breve (por ejemplo, una intro de tipografía cinética de 10 segundos), escribe las escenas como código y las renderiza con la skill `code-video`; es adecuado porque está afinado específicamente para ese flujo de planificar-escribir-renderizar-revisar.
- Motion design y explicadores: genera escenas animadas y explicadores a partir de una descripción textual, revisando los fotogramas renderizados para corregir layout y timing.
- Historias de datos y visualizaciones animadas: produce código que genera gráficos animados y secuencias de datos, con revisión iterativa de los fotogramas.
- Revisión automática de renders: dado un fotograma, el modelo lo describe y propone cambios concretos de layout; útil en un pipeline de control de calidad antes de publicar.
- Agente local en Apple Silicon: `mlx_vlm.server` expone una API compatible con OpenAI con tool calls, de modo que un harness de agente puede apuntar al endpoint local y usar la skill `code-video`.
- Prototipado rápido en un MacBook: con 22,8 GB de pesos en 6 bits, permite iterar localmente en un equipo con memoria unificada amplia sin depender de la nube.
- Automatización de pipelines de vídeo corto: integrado en un flujo que ejecuta el código generado en un sandbox y revisa los renders antes de publicar.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de paridad de la cuantización frente a bf16, medidas en un MacBook Pro M5 Max (128 GB) el 16 de noviembre de 2026 con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

Paridad en turnos de agente reales (20 turnos de asistente de las trayectorias de producción de SenseNova, plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto cada uno, 10.406 tokens puntuados):

| Build | Tamano | NLL media vs bf16 | Mismo siguiente token que bf16 |
|---|---|---|---|
| 8 bits | 29,5 GB | −0,001 | 98,3% |
| 6 bits | 22,8 GB | ±0,000 | 96,8% |
| 4 bits | 16,1 GB | +0,032 | 91,7% |

Paridad de tokens en 12 prompts fijos (878 posiciones con teacher forcing):

| Build | Mismo siguiente token que bf16 |
|---|---|
| 8 bits | 99,1% |
| 6 bits | 98,7% |
| 4 bits | 97,3% |

Otras comprobaciones: recuperación exacta de un hecho en un prompt de 65.586 tokens (build de 8 bits); tool call bien formado con función y argumentos correctos (8 bits vía mlx-vlm generate; 6 bits vía `mlx_vlm.server` con `finish_reason: tool_calls`); descripción correcta de una imagen de prueba en las builds de 4, 6 y 8 bits; todos los ficheros de pesos del upstream coinciden con los hashes SHA-256 del Hub.

## Requisitos de hardware

- VRAM/memoria estimada: 22,8 GB de pesos en 6 bits; el repo completo ocupa 22,8 GB. En Apple Silicon se usa memoria unificada, por lo que se recomienda un equipo con al menos 32 GB y preferiblemente 64 GB o más para contexto largo.
- GPU recomendadas: Apple Silicon (probado en MacBook Pro M5 Max de 128 GB). No se documenta soporte para GPU NVIDIA en esta build MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU dedicadas de consumo por ser una build MLX.
- Opciones de despliegue: `mlx-vlm` (>= 0.7.11) para generación, `mlx_vlm.server` como endpoint compatible con OpenAI con tool calls, `mlx-lm`. La model card menciona LM Studio entre las etiquetas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/SenseNova-6.8-Code2Video-MLX-6bit | 27,36 mil M | Largo (YaRN factor 2; verificado 65.586 tokens en 8 bits) | MLX, safetensors, 6 bits | Apache-2.0 | Build de referencia de esta ficha; 96,8% de mismo siguiente token que bf16 en turnos de agente |
| netprojects/SenseNova-6.8-Code2Video-MLX-8bit | 27,36 mil M | Igual | MLX, 8 bits | Apache-2.0 | 29,5 GB; 98,3% de paridad; recomendado para contexto largo |
| netprojects/SenseNova-6.8-Code2Video-MLX-4bit | 27,36 mil M | Igual | MLX, 4 bits | Apache-2.0 | 16,1 GB; 91,7% de paridad; deriva más en turnos largos |
| sensenova/SenseNova-6.8-Code2Video (original) | 27,36 mil M | Igual | Pesos originales (bf16) | Apache-2.0 | Modelo base sin cuantizar; referencia de paridad |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría (creación de vídeo programático).

## Limitaciones y advertencias

- La build de 4 bits deriva más respecto a bf16 en turnos de agente largos (91,7% de mismo siguiente token); para trabajo de agente se recomienda 6 u 8 bits.
- El código generado debe ejecutarse en un sandbox controlado y los renders deben revisarse antes de publicarse.
- No incluye cabeza MTP, ya que el checkpoint upstream tampoco la trae.
- Riesgo de alucinación: no se documenta explícitamente, pero es un modelo generativo de código y texto; conviene validar los resultados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero la build no está afiliada a SenseTime ni Alibaba Cloud; el NOTICE describe la conversión y atribuye a SenseTime SenseNova y Alibaba Cloud.
- El contexto largo verificado (65.586 tokens) se comprobó en la build de 8 bits, no en la de 6 bits.
- Plataforma limitada a Apple Silicon (MLX); no hay soporte documentado para CUDA en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Build de 8 bits: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Otro modelo SenseNova en MLX: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Repositorio GitHub de SenseNova (skill, guías y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
