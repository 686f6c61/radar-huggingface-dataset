# netprojects/SenseNova-6.8-Code2Video-MLX-4bit

## Resumen

SenseNova 6.8 Code2Video es un modelo de lenguaje y visión de 27 000 millones de parámetros desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B. Su especialidad es la creación de vídeo programático: el modelo planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video` de SenseNova, inspecciona los fotogramas resultantes y revisa el resultado de forma iterativa a lo largo de múltiples turnos de agente.

La ficha que nos ocupa no es el modelo original, sino una conversión a MLX para Apple Silicon publicada por NetProjects (Internet Projects Ltd), que cuantiza el modelo de lenguaje a 4 bits (afín, grupo 64) y mantiene la torre de visión en bf16. El resultado ocupa 16,1 GB en disco y está pensado para ejecutarse en Macs con chip de la serie M mediante `mlx-vlm`, incluyendo un servidor con API compatible con OpenAI que soporta tool calling.

Es relevante ahora porque permite ejecutar localmente en hardware de consumo Apple un agente multimodal de 27B especializado en generación de vídeo por código, con contexto largo (escala YaRN factor 2 conservada, verificado a 64K tokens) y paridad razonable con bf16 en turnos de agente reales (91,7 % de coincidencia en el siguiente token). La licencia es Apache-2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5/Qwen3.8) con torre de visión; sin cabeza MTP |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto largo con YaRN factor 2; verificado a 65 586 tokens en el build 8-bit |
| Tipos de cuantizacion | 4-bit afín grupo 64 para el LM; torre de visión en bf16 (existen builds 6-bit, 8-bit y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.8-27B, afinado por SenseTime para la tarea de code-to-video. Integra una torre de visión que permite al modelo "ver" los fotogramas renderizados y emitir revisiones sobre ellos, cerrando el bucle de agente: planificar, escribir código, renderizar, revisar y corregir. El checkpoint original se distribuye sin cabeza de predicción multi-token (MTP), por lo que esta conversión tampoco la incorpora. Se conserva el escalado YaRN de la configuración original (factor 2) para soportar contextos largos.

Sobre el entrenamiento no se aportan en la información disponible detalles de número de tokens, composición del dataset ni si hubo RLHF o DPO; la model card del conversor remite a la model card original y al repositorio de GitHub de SenseNova para el alcance y las trayectorias de producción. La conversión a MLX cuantiza únicamente el modelo de lenguaje a 4 bits afín con grupo 64 y deja la torre de visión en bf16. Se verificó que todos los ficheros de pesos de la revisión upstream coinciden con los hashes SHA-256 del Hub.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3.8-27B.
- Generación de código como mecanismo central: escribe escenas, animaciones y gráficos en código ejecutable.
- Creación de vídeo programático: motion design, explainers, tipografía cinética y data stories.
- Capacidad de visión: describe imágenes y revisa fotogramas renderizados para proponer cambios de layout.
- Tool calling: emite bloques `<tool_call>` de Qwen3 y el servidor `mlx_vlm.server` devuelve llamadas de herramienta parseadas en formato OpenAI (`finish_reason: tool_calls`).
- Comportamiento de agente multi-turno: planifica, ejecuta, observa el resultado y revisa de forma iterativa.
- Contexto largo: recuperación exacta de un dato situado en un prompt de 65 586 tokens (verificado en el build 8-bit).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de intros y cabeceras animadas: el modelo planifica la pieza, escribe el código de las escenas y las renderiza con la skill `code-video`; adecuado para producir tipografía cinética y motion graphics sin herramientas de edición manual.
- Explicadores técnicos y divulgativos: a partir de un guion, genera escenas codificadas con timing y colores, y revisa los fotogramas para corregir el layout antes de publicar.
- Data stories y visualizaciones animadas: convierte series de datos en animaciones programáticas, aprovechando su capacidad de escribir código de gráficos y de iterar sobre el resultado renderizado.
- Agente local de automatización de vídeo en Mac: desplegado con `mlx_vlm.server` como endpoint compatible con OpenAI, se integra en un harness de agente que le pasa la skill `code-video` y ejecuta el código en un sandbox controlado.
- Revisión automática de fotogramas: dado un frame renderizado, el modelo lo describe y propone cambios concretos de composición, útil como paso de control de calidad dentro de un pipeline de producción.
- Prototipado rápido de piezas audiovisuales en hardware de consumo: con 16,1 GB en el build 4-bit cabe en un Mac con memoria unificada amplia, lo que permite iterar localmente sin depender de la nube.
- Asistencia a diseñadores y desarrolladores creativos: genera borradores de código de animación que el humano refina, reduciendo el tiempo desde la idea hasta el primer render.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card del conversor sí aporta métricas de paridad respecto a bf16:

| Build | Tamano | Mismo siguiente token que bf16 (turnos de agente) | NLL vs bf16 (turnos de agente) |
|---|---|---|---|
| 8-bit | 29,5 GB | 98,3 % | −0,001 |
| 6-bit | 22,8 GB | 96,8 % | ±0,000 |
| 4-bit | 16,1 GB | 91,7 % | +0,032 |
| bf16 | 54,7 GB | referencia | referencia |

Medición sobre 20 turnos de asistente de las trayectorias de producción de SenseNova (`trajectories/all.openai.jsonl`), con plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto cada uno (10 406 tokens puntuados). En paridad de token sobre 12 prompts fijos (878 posiciones con teacher forcing): 99,1 % (8-bit), 98,7 % (6-bit) y 97,3 % (4-bit). Entorno de prueba: MacBook Pro M5 Max de 128 GB, 16 de noviembre de 2026, con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,1 GB de pesos en 4-bit, más overhead de contexto y de la torre de visión en bf16; en la práctica se recomienda un Mac con al menos 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M). La prueba de referencia se hizo en un MacBook Pro M5 Max de 128 GB.
- GPU NVIDIA: no aplicable; esta conversión es específica de MLX y no se ejecuta en CUDA.
- Despliegue: `mlx-vlm` (>= 0.7.11) para generación por línea de comandos y `mlx_vlm.server` como endpoint compatible con OpenAI con soporte de tool calls. También se etiqueta para LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de cuantización: builds 6-bit (22,8 GB, recomendado para trabajo de agente), 8-bit (29,5 GB) y bf16 (54,7 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova 6.8 Code2Video MLX 4-bit (esta ficha) | ~27,4 B | largo con YaRN factor 2 (verificado 64K) | code-to-video, agente multimodal | Apache-2.0 | Hugging Face, MLX |
| SenseNova 6.8 Code2Video (original) | ~27,4 B | largo con YaRN factor 2 | code-to-video, agente multimodal | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (modelo base) | ~27 B | no disponible | texto y razonamiento general | Apache-2.0 | Hugging Face |
| SenseNova-Loop-9B-Preview MLX 6-bit | ~9 B | no disponible | no disponible | no disponible | Hugging Face, MLX |

La comparación con modelos de la misma categoría (generación de vídeo por código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El build 4-bit es el que más se desvía de bf16 en turnos de agente largos (91,7 % de coincidencia en el siguiente token, NLL +0,032); el propio autor recomienda 6-bit u 8-bit para trabajo de agente.
- El código generado debe ejecutarse en un sandbox controlado y los renders deben revisarse antes de publicarse.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El checkpoint original no incluye cabeza MTP, por lo que no hay decodificación especulativa multi-token.
- Es una conversión no oficial: NetProjects no está afiliado a SenseTime ni a Alibaba Cloud.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte CUDA en esta build.
- Licencia Apache-2.0, que permite uso comercial; el fichero `NOTICE` describe la conversión y acredita a SenseTime SenseNova y Alibaba Cloud.
- El contexto largo se verificó en el build 8-bit; el comportamiento del 4-bit a 64K no se documenta explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Modelo original: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Repositorio GitHub de SenseNova (skill, guías y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Build 6-bit (recomendado): https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-bf16
- SenseNova-Loop-9B-Preview MLX 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
