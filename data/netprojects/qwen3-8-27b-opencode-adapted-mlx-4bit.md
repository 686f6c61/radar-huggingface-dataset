# netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptación mediante LoRA de Qwen/Qwen3.8-27B entrenada con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como modelo base del agente de programación OpenCode en tareas de ingeniería de software y terminal. El autor de la conversión es netprojects y el propósito es ofrecer una versión ejecutable en Apple Silicon que conserve el encoder de visión y la capa MTP (multi-token prediction) del modelo original.

La relevancia de esta variante radica en que comprime el modelo a 16,3 GB, lo que permite ejecutarlo en Macs de 32 GB de memoria unificada con margen para macOS y prompts largos. Según los datos publicados por el autor de la conversión, este build mantiene un 96,7 % de coincidencia de siguiente token con el modelo bf16 de referencia y una divergencia KL de 0,0203, aunque el propio autor recomienda el build de 6 bits (23,1 GB) como equilibrio entre tamaño y fidelidad y señala un build LayerFit posterior con menor error de cuantización.

La versión cuantizada está pensada específicamente para el flujo de trabajo de OpenCode, con la etiqueta think desactivada, ya que el adaptador se entrenó y evaluó en esa configuración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con encoder de visión y capa MTP, convertido con mlx-vlm |
| Parámetros totales | No disponible de forma verificada (el identificador indica 27B, pendiente de verificación) |
| Parámetros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits afín con grupo de 64 en capas lineales; existen builds de 3, 6, 8 bits y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (tamaño del repositorio: 16,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión 3756181) al que se le aplicó el adaptador LoRA de harness-hub/Qwen3.8-27B-opencode-adapted (revisión b4171c0), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL sobre tareas de ingeniería de software y terminal. Posteriormente se fusionó y se convirtió a MLX con mlx-vlm, incluyendo el encoder de visión y la capa MTP de Qwen. En esta conversión, las capas lineales se cuantizan a 4 bits con cuantización afín de grupo 64.

Los resultados publicados por harness-hub, con la etiqueta think desactivada y dentro de OpenCode, indican una mejora de SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y de Terminal-Bench 2.1 del 46,4 % al 52,4 % respecto al modelo base. Además, con la etiqueta think desactivada, el modelo iguala al base con el esfuerzo máximo de razonamiento generando aproximadamente una sexta parte de los tokens.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de programación.
- Flujo agéntico de múltiples pasos con uso de herramientas (OpenCode, terminal, edición de ficheros).
- Procesamiento de imágenes y texto (pipeline image-text-to-text, con el encoder de visión conservado).
- Conversación multiturno y plantillas de chat con control de la etiqueta think.
- Soporte de cuantización MLX para inferencia local en Apple Silicon.
- Compatibilidad con mlx-lm (texto) y mlx-vlm (texto e imagen).
- No se indica soporte de audio ni de otros idiomas distintos de los no especificados.

## Casos de uso

- Agente de programación local con OpenCode: servir el modelo con `mlx_lm.server` en modo compatible con OpenAI y conectar el cliente OpenCode apuntando a `http://localhost:8000/v1`, permitiendo tareas de corrección de bugs y ejecución de comandos sin salir del Mac.
- Depuración guiada de tests: peticiones del tipo "averiguar por qué fallan los tests y corregir el bug", aprovechando el entrenamiento específico en SWE-bench Pro.
- Automatización de tareas de terminal: ejecución de pipelines de comandos y manipulación de repositorios desde un agente local con contexto conversacional.
- Asistente de código con capturas de pantalla: gracias al encoder de visión incluido, se pueden enviar imágenes de interfaces, diagramas o errores junto con el texto.
- Evaluación de cuantización en producción: servir esta versión 4 bits y comparar con los builds de 6 y 8 bits para validar la fidelidad (96,7 % de coincidencia de siguiente token, KL 0,0203).
- Integración en herramientas de escritorio: LM Studio (MLX) puede cargar el modelo para uso interactivo en equipos de 32 GB, con prompts moderados para dejar espacio a macOS.
- Uso en entornos sin conexión o con requisitos de privacidad: el modelo se ejecuta íntegramente en local, sin tráfico hacia APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (OpenCode, etiqueta think desactivada):

| Benchmark | Modelo base | Adaptador | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos |

Fidelidad de cuantización frente a bf16 (datos del autor):

| Build | Tamaño | Coincidencia de siguiente token | KL vs bf16 |
|---|---|---|---|
| MLX-6bit | 23,1 GB | 98,7 % | 0,0014 |
| MLX-8bit | 30,0 GB | 99,2 % | 0,0004 |
| MLX-4bit (este) | 16,3 GB | 96,7 % | 0,0203 |
| MLX-3bit | 13,8 GB | 93,4 % | 0,0812 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No hay resultados publicados en la información disponible para benchmarks como MMLU, HumanEval o GSM8K sobre esta versión concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el build ocupa 16,3 GB en disco; el autor lo recomienda para Macs de 32 GB, dejando margen para macOS y prompts largos.
- Equipos recomendados por el autor: 32 GB para este 4 bits; 24 GB para el 3 bits (13,1 a 13,8 GB); 48 GB para el 6 bits (23,1 GB, recomendado); 64 GB o más para el 8 bits (30,0 GB); 128 GB para bf16 (55,6 GB).
- En Macs de 16 GB solo se indica el build GGUF IQ2_M (10,2 GB) como opción de "stretch".
- No está pensado para GPUs convencionales (CUDA); es específico de Apple Silicon con MLX.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI, `mlx_lm.server`, versión igual o superior a 0.32.2), mlx-vlm (0.7.11 o superior para imágenes), LM Studio con backend MLX, y variantes GGUF del mismo autor para llama.cpp, Ollama y LM Studio.
- La latencia y el throughput no están publicados en la información disponible.

## Comparativa con modelos similares

| Build | Tamaño | Licencia | Uso recomendado |
|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-MLX-4bit (esta) | 16,3 GB | Apache 2.0 | Macs de 32 GB |
| Qwen3.8-27B-opencode-adapted-MLX-6bit | 23,1 GB | Apache 2.0 | Macs de 48 GB, equilibrado |
| Qwen3.8-27B-opencode-adapted-MLX-8bit | 30,0 GB | Apache 2.0 | Macs de 64 GB o más, máxima fidelidad |
| Qwen3.8-27B-opencode-adapted-MLX-3bit | 13,8 GB | Apache 2.0 | Macs de 24 GB |
| Qwen3.8-27B-opencode-adapted-MLX-bf16 | 55,6 GB | Apache 2.0 | Macs de 128 GB, referencia |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit | similar a 4 bits | Apache 2.0 | Sustituto con KL un 35 % menor según el autor |

No se han encontrado en la información proporcionada comparativas con modelos de otros fabricantes de la misma categoría (agentes de programación de tamaño similar en Apple Silicon).

## Limitaciones y advertencias

- Sesgos e idiomas: la model card no especifica el conjunto de idiomas soportados; el entrenamiento se centró en tareas de programación y terminal y en el agente OpenCode.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación para esta versión; el uso agéntico implica riesgo de errores en cambios de código y comandos ejecutados.
- Etiqueta think: el adaptador se entrenó con la etiqueta think desactivada; su uso con razonamiento explícito puede degradar la calidad esperada.
- Cuantización: el 4 bits pierde fidelidad (96,7 % de coincidencia, KL 0,0203) frente a bf16; el autor recomienda el 6 bits como equilibrio y señala un build LayerFit posterior con menor error.
- Dependencia de la plataforma: requiere Apple Silicon y las bibliotecas mlx-lm o mlx-vlm; no es directamente desplegable en GPUs NVIDIA.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base y del adaptador originales (Qwen y harness-hub).
- En Macs de 32 GB, los prompts muy largos pueden agotar la memoria; el autor sugiere mantener prompts moderados.
- El repositorio fue etiquetado como "superseded" por el autor, que apunta a un build posterior; esta versión se mantiene en línea por compatibilidad con configuraciones existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendado de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Build sustituto LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Variantes GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuración de OpenCode: https://opencode.ai/config.json
