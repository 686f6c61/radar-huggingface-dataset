# netprojects/SenseNova-6.8-Code2Video-MLX-4bit

## Resumen

SenseNova-6.8-Code2Video es un modelo agéntico de 27B parámetros desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B, especializado en la creación de vídeo programático: planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video`, inspecciona los fotogramas resultantes y revisa su propio trabajo iteración tras iteración. Esta ficha describe la conversión a MLX en 4 bits publicada por NetProjects (Internet Projects Ltd), no el checkpoint original.

La build cuantiza el modelo de lenguaje a 4 bits (afín, grupo 64) y mantiene la torre de visión en bf16, con un tamaño de repositorio de 16,1 GB y 27.356.728.560 parámetros totales según los safetensors. Está pensada para ejecutarse en Apple Silicon mediante `mlx-vlm`, con soporte de servidor compatible con la API de OpenAI para tool calling y para integrarse en arneses de agentes.

Su relevancia radica en que trae a hardware de consumo Mac un modelo multimodal de 27B orientado a agentes con contexto largo (escala YaRN factor 2, verificado hasta 64K tokens en la build de 8 bits) y tool calling nativo. La build de 4 bits es la opción más pequeña de la familia, aunque el propio autor recomienda 6 u 8 bits para trabajo agéntico por su mayor paridad con bf16.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5/Qwen3.8) con torre de visión; conversión MLX |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | contexto largo con YaRN factor 2; verificado 64K tokens en la build de 8 bits |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (LM); torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 27B parámetros afinado desde Qwen3.8-27B, con una torre de visión que procesa imágenes (pipeline `image-text-to-text`). La conversión a MLX mantiene la escala YaRN de factor 2 del config original, lo que habilita contextos largos; la build de 8 bits fue verificada recuperando un dato colocado en un prompt de 65.586 tokens. El checkpoint upstream no incluye cabeza de predicción multi-token (MTP), por lo que estas builds tampoco la tienen.

El entrenamiento específico del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está detallado en la información proporcionada. Lo que sí se documenta es el proceso de cuantización: pesos del modelo de lenguaje a 4 bits afín con grupo 64 y torre de visión en bf16, con verificación de hashes SHA-256 de los ficheros de pesos originales. El autor reporta paridad con bf16 medida sobre 20 turnos reales de trayectorias de producción y sobre 12 prompts fijos con teacher forcing.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo.
- Generación de código para creación de vídeo programático (motion design, kinetic type, explainers, data stories).
- Planificación de escenas, timing y colores a partir de una instrucción en lenguaje natural.
- Revisión de imágenes: describe y evalúa fotogramas renderizados para proponer cambios de layout.
- Tool calling nativo: emite bloques `tool_call` de Qwen3; el servidor `mlx_vlm.server` expone una API compatible con OpenAI con `finish_reason: tool_calls`.
- Comportamiento agéntico iterativo: escribe código, lo ejecuta, observa el resultado y corrige.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Creación de vídeo programático: el modelo planifica una pieza de 10 segundos, escribe las escenas como código, las renderiza con la skill `code-video` y revisa los fotogramas para iterar. Adecuado por su bucle agéntico nativo y su capacidad de inspeccionar imágenes.
- Motion graphics y kinetic typography: genera animaciones tipográficas (por ejemplo, una intro para la palabra ORBIT) escribiendo código de escenas con timing y colores, y ajusta el resultado tras revisar el render.
- Explicadores y data stories: produce vídeos explicativos generados íntegramente en código, útil para equipos que quieren automatizar contenido formativo sin editor manual.
- Revisión automática de renders: dado un fotograma, el modelo analiza el layout y propone cambios concretos; encaja en pipelines de control de calidad visual.
- Agente local en Mac para herramientas de vídeo: desplegado con `mlx_vlm.server`, actúa como endpoint compatible con OpenAI al que un arnés de agente envía esquemas de herramientas y recibe llamadas bien formadas.
- Prototipado en Apple Silicon: desarrolladores que quieren evaluar un modelo multimodal de 27B en un MacBook Pro sin GPU dedicada, con la build de 4 bits como opción de menor huella (16,1 GB).
- Automatización de contenido corto en producción: generación de clips breves para redes o demos internas, ejecutando el código en un sandbox controlado y revisando los renders antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de paridad de la cuantización frente a bf16:

| Build | Tamano | Mismo siguiente token que bf16 (turnos agénticos) | NLL vs bf16 (turnos agénticos) | Paridad de token (12 prompts fijos) |
|---|---|---|---|---|
| 8 bits | 29,5 GB | 98,3% | −0,001 | 99,1% |
| 6 bits | 22,8 GB | 96,8% | ±0,000 | 98,7% |
| 4 bits | 16,1 GB | 91,7% | +0,032 | 97,3% |

Medición sobre 20 turnos asistente de trayectorias de producción (`trajectories/all.openai.jsonl`), con plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto, 10.406 tokens puntuados, en un MacBook Pro M5 Max (128 GB) con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Requisitos de hardware

- VRAM/unified memory estimada: 16,1 GB de pesos para la build de 4 bits; hay que sumar el espacio de contexto y el estado de ejecución (los 64K tokens verificados se probaron en la build de 8 bits).
- Hardware probado: MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en Apple Silicon de gama alta; no está pensado para GPUs CUDA (formato MLX).
- Despliegue: `mlx-vlm>=0.7.11` para generación; `mlx_vlm.server` como endpoint compatible con OpenAI con tool calls. No aplica vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SenseNova-6.8-Code2Video MLX 4-bit (esta ficha) | 27,36B | largo con YaRN factor 2 (64K verificado en 8-bit) | MLX safetensors | Apache-2.0 | Especializado en code-to-video, agéntico, multimodal |
| SenseNova-6.8-Code2Video MLX 6-bit | 27,36B | idem | MLX safetensors | Apache-2.0 | 22,8 GB, recomendado por el autor para agentes |
| SenseNova-6.8-Code2Video MLX 8-bit | 27,36B | idem | MLX safetensors | Apache-2.0 | 29,5 GB, máxima paridad con bf16 |
| SenseNova-Loop-9B-Preview MLX 6-bit | 9B (aprox.) | no disponible | MLX safetensors | no disponible | Otro modelo SenseNova en MLX del mismo publicador |

No se dispone de comparación con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La build de 4 bits deriva más de bf16 en turnos agénticos largos (91,7% de mismo siguiente token, NLL +0,032); el autor recomienda 6 u 8 bits para trabajo agéntico.
- El código generado debe ejecutarse en un sandbox controlado y los renders revisarse antes de publicar.
- No se documentan sesgos conocidos ni tasas de alucinación; riesgo de alucinación no cuantificado.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Licencia Apache-2.0, permisiva para uso comercial, pero se debe conservar el fichero `NOTICE` que acredita a SenseTime SenseNova y Alibaba Cloud.
- Esta conversión no está afiliada a SenseTime ni a Alibaba Cloud; es una build de terceros (NetProjects).
- Solo para Apple Silicon (MLX); no ejecutable en CUDA sin reconversión.
- Sin cabeza MTP, por lo que no hay decodificación especulativa nativa de ese tipo.
- Fecha de creación del repositorio (2026-11-16) y actualización (2026-12-12) según el Hub.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Build 6 bits: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- SenseNova-Loop-9B-Preview MLX 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Repositorio GitHub de SenseNova (skill, guías y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Perfil del publicador en Hugging Face: https://huggingface.co/netprojects
- Sitio del publicador: https://netprojects.com
