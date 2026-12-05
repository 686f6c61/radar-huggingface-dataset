# netprojects/Qwen3.8-27B-pi-MLX-bf16

## Resumen

Qwen3.8-27B-pi-MLX-bf16 es una conversión al formato MLX del modelo Qwen3.8-27B-pi-adapted, un ajuste fino mediante LoRA del modelo base Qwen3.8-27B de Alibaba. El adaptador original fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como el modelo que impulsa el agente de programación pi en tareas de ingeniería de software y terminal. Esta versión concreta, publicada por netprojects, fusiona el adaptador con el modelo base y convierte los pesos a MLX en precisión bf16, incluyendo el codificador de visión y la capa MTP de Qwen.

El modelo resuelve el problema de ejecutar un agente de código especializado localmente en Apple Silicon, sin depender de APIs en la nube. Con 27.781 millones de parámetros y un tamaño de repositorio de 55,6 GB en bf16, está pensado para Macs de 128 GB o más que quieran la referencia de máxima fidelidad numérica. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que documenta una variante concreta de un ecosistema más amplio: netprojects publica múltiples cuantizaciones (2,5, 3, 4, 6 y 8 bits) y versiones GGUF del mismo modelo, de modo que el usuario puede elegir el equilibrio entre tamaño y fidelidad según la memoria de su equipo. Esta build bf16 es la referencia contra la que se miden las demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B con codificador de visión y capa MTP), convertido a MLX |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (esta build); el ecosistema incluye 2,5, 3, 4, 6 y 8 bits en MLX, además de GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (bf16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de Qwen que incluye un codificador de visión y una capa MTP (multi-token prediction). Sobre él, harness-hub entrenó un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO en TRL, orientado específicamente a tareas de ingeniería de software y terminal dentro del agente pi. Esta build concreta fusiona el adaptador con el modelo base (revisiones `e786f84` del adaptador y `3756181` del base) y convierte el conjunto a MLX con mlx-vlm, preservando tanto el codificador de visión como la capa MTP.

El entrenamiento se realizó y evaluó con el modo de razonamiento desactivado (thinking off), y la model card insiste en mantenerlo así en producción. El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin modificar, por lo que el vocabulario y el formato de tool calling son idénticos a los de Qwen3.8-27B. Las llamadas a herramientas usan el formato XML de Qwen.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text): puede analizar capturas de pantalla, terminales y diagramas.
- Ejecución de tareas de agente de código: localización de bugs, edición de ficheros, ejecución de comandos de terminal.
- Tool calling / function calling en formato XML de Qwen, compatible con la API Chat Completions de OpenAI.
- Razonamiento multi-paso orientado a agentes, con reducción del número de llamadas a herramientas por tarea (55-64 % menos según el autor del adaptador).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking disponible pero desaconsejado para este adaptador (entrenado con thinking off).

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente pi mediante la configuración de proveedor local con API `openai-completions`, permitiendo depurar tests y corregir bugs sin enviar código a la nube.
- Reparación automatizada de tests fallidos: el modelo puede recibir la salida de pytest, localizar el fichero afectado y proponer el parche, aprovechando su entrenamiento específico en Terminal-Bench y SWE-bench Pro.
- Automatización de tareas de terminal: interpretar errores de shell, ejecutar comandos de diagnóstico y aplicar correcciones en un bucle de agente con tool calling.
- Análisis de capturas de pantalla de terminal: gracias al codificador de visión, puede leer una imagen de una sesión de terminal y explicar el error mostrado, útil para soporte técnico asíncrono.
- Asistente de refactorización en local: edición multi-fichero guiada por instrucciones en lenguaje natural, con contexto suficiente para proyectos medianos (longitud de contexto no confirmada).
- Integración en LM Studio: al estar en formato MLX, puede cargarse en LM Studio para uso interactivo en Mac sin escribir código.
- Evaluación de fidelidad de cuantizaciones: esta build bf16 sirve como referencia para medir la pérdida de las versiones 2,5-8 bits mediante la métrica KL y el porcentaje de siguiente token idéntico.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, con thinking off y bajo el agente pi:

| Benchmark | Modelo base | Con adaptador pi |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |

Además, el adaptador reduce las llamadas a herramientas por tarea entre un 55 % y un 64 %. No se han publicado resultados de benchmarks específicos para esta conversión MLX bf16 en la información disponible; la model card solo aporta métricas de fidelidad de cuantización (esta build es la referencia bf16).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 55,6 GB para los pesos en bf16, más espacio para el contexto y el sistema; la model card recomienda 128 GB de memoria para esta build.
- GPU recomendadas: Apple Silicon con 128 GB o más (Mac Studio, MacBook Pro de gama alta). No aplica a GPU NVIDIA/AMD en este formato.
- ¿Cabe en consumer GPU? No en el sentido tradicional; requiere un Mac con memoria unificada de 128 GB. Para Macs de 64 GB se recomienda la build de 8 bits (30,0 GB); para 48 GB, la de 6 bits (23,1 GB); para 32 GB, la de 4 bits (16,5 GB); para 24 GB, la de 3 bits (13,1 GB); para 16 GB, la de 2,5 bits (11,5 GB).
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm (para imágenes), LM Studio (MLX). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos motores existen las builds GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-MLX-bf16 | 27,78 B | no disponible | Apache 2.0 | MLX bf16 | Referencia de fidelidad; 55,6 GB |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27,78 B | no disponible | Apache 2.0 | MLX 6 bits | Recomendada por el autor; 23,1 GB; 99,0 % de siguiente token idéntico a bf16 |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit | 27,78 B | no disponible | Apache 2.0 | MLX 8 bits | 30,0 GB; 99,1 % de siguiente token idéntico; KL 0,0004 |
| netprojects/Qwen3.8-27B-pi-adapted-GGUF | 27,78 B | no disponible | Apache 2.0 | GGUF | Para llama.cpp, Ollama y LM Studio; cuantizaciones IQ2_M a Q8_0 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking off; activar el modo de razonamiento puede degradar el rendimiento en tareas de agente.
- Requiere la API Chat Completions (`"api": "openai-completions"`), no la API Responses; usar la incorrecta puede romper el formato de tool calling.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir a las builds GGUF.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar tareas con prompts largos.
- Los idiomas soportados no están documentados; no se puede garantizar calidad fuera del inglés sin verificación.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de parches de código que compilan pero no resuelven el bug.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el adaptador de harness-hub deben verificarse por separado para confirmar compatibilidad.
- Al ser una conversión de terceros (netprojects), no hay garantía de soporte oficial por parte de Qwen ni de harness-hub.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador LoRA en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio general del autor: https://huggingface.co/netprojects
