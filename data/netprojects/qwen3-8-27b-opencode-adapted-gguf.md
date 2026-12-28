# netprojects/Qwen3.8-27B-opencode-adapted-GGUF

## Resumen

`netprojects/Qwen3.8-27B-opencode-adapted-GGUF` es una colección de cuantizaciones GGUF lista para ejecutar en llama.cpp de un modelo derivado de Qwen3.8-27B, adaptado mediante un LoRA entrenado con aprendizaje por refuerzo para actuar como el agente de código OpenCode. El adaptador original, desarrollado por harness-hub (revisión `b4171c0`), se fusionó con el modelo base Qwen/Qwen3.8-27B (revisión `3756181`) y el resultado se convirtió a GGUF, de modo que no hace falta cargar ningún `--lora` en tiempo de ejecución.

El modelo resuelve el problema de tener un agente de programación especializado y autocontenido ejecutable en hardware local: según los resultados publicados por harness-hub con el modo de razonamiento desactivado, mejora SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 % frente al modelo base, además de igualar al base con razonamiento en esfuerzo máximo generando aproximadamente una sexta parte de los tokens.

Los pesos completos declarados en los metadatos del Hub son 27.320.697.856 parámetros (~27,3 B), el repositorio ocupa 191,0 GB y la licencia es Apache 2.0. Cada archivo conserva la capa de multi-token prediction (MTP) de Qwen, que `llama-server` puede aprovechar para decodificación acelerada, y se distribuye un proyector multimodal (`mmproj-Qwen3.8-27B-opencode-F16.gguf`, 0,9 GB) para entrada de imágenes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.8-27B; el autor no detalla el tipo exacto en la información disponible) |
| Parametros totales | 27.320.697.856 (~27,3 B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_K_XL, Q3_K_XL, Q3_K_M, Q4_K_XL, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ2_M, IQ3_XXS, IQ4_XS; proyector multimodal en F16; también hay builds MLX de 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B (revisión `3756181`), sobre el que harness-hub entrenó un LoRA con refuerzo mediante AsyncGRPO en TRL para especializarlo como agente de programación OpenCode en tareas de ingeniería de software y terminal. La versión publicada aquí fusiona ese adaptador (revisión `b4171c0`) en los pesos base y convierte el resultado a GGUF para llama.cpp. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RL más allá del algoritmo citado.

Cada archivo GGUF mantiene la capa de multi-token prediction (MTP) del modelo Qwen, empleada por `llama-server` para decodificación más rápida. Las cuantizaciones etiquetadas como `_XL` usan una mezcla por tensor (per-tensor mix) en lugar de una cuantización uniforme, y las tablas del autor informan de la divergencia KL respecto a bf16 o Q8_0 junto con la tasa de coincidencia de siguiente token: por ejemplo, Q8_0 tiene KL 0,0002 (99,5 %) frente a bf16 en prompts cortos; Q6_K, 0,0197 (98,7 %); Q4_K_XL, 0,0078 (96,6 %) en 16 ventanas de texto frente a Q8_0; Q3_K_XL, 0,0398 (92,0 %); y Q2_K_XL, 0,1316 (85,0 %).

## Capacidades

- Generación de texto conversacional orientada a tareas de agente de código y uso de terminal.
- Capacidades de agente y razonamiento multi-paso para editar repositorios, ejecutar comandos y resolver incidencias de software.
- Modo de razonamiento con etiquetas think, del que el autor reporta que, desactivado, iguala al modelo base en esfuerzo máximo con una sexta parte de tokens.
- Entrada de imágenes mediante el pipeline `image-text-to-text` y el proyector `mmproj-Qwen3.8-27B-opencode-F16.gguf`.
- Decodificación acelerada mediante la capa MTP en `llama-server`.
- Compatibilidad con endpoints y con llama.cpp, LM Studio y Ollama.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona explícitamente).
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Automatización de mantenimiento de repositorios: el agente puede recibir una incidencia, localizar los archivos afectados y aplicar parches con un bucle de edición y verificación, aprovechando el ajuste específico en SWE-bench Pro del adaptador.
- Asistente de terminal para operaciones de desarrollo: ejecutar comandos, interpretar salidas y corregir errores en sesiones interactivas, escenario evaluado por el autor en Terminal-Bench 2.1, donde reporta 52,4 % frente al 46,4 % del base.
- Integración en el propio OpenCode como backend local: al estar fusionado el LoRA y cuantizado a GGUF, basta con arrancar `llama-server` sobre el archivo elegido y apuntar el cliente al endpoint, sin gestionar adaptadores.
- Revisión de código asistida por razonamiento breve: con el razonamiento desactivado se obtienen respuestas con una sexta parte de tokens que el modelo base en esfuerzo máximo, lo que reduce coste y latencia en revisiones frecuentes.
- Análisis de capturas de pantalla o diagramas en flujos de desarrollo: descargando el `mmproj` en F16 se habilita entrada de imagen para interpretar errores de interfaz o diagramas de arquitectura junto con texto.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q2_K_XL (9,9 GB) y Q3_K_XL (13,1 GB) permiten ejecutar el agente en equipos con 16 GB o 24 GB de memoria unificada o de GPU.

## Benchmarks y rendimiento

Resultados publicados por harness-hub en la model card original, bajo OpenCode con el razonamiento desactivado:

| Benchmark | Modelo base | Adaptador OpenCode | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de rendimiento específicas de las cuantizaciones GGUF más allá de las divergencias KL de la sección anterior.

## Requisitos de hardware

- Tamaños de archivo y memoria recomendada por el autor: Q2_K_XL 9,9 GB para 16 GB; Q3_K_XL 13,1 GB para 24 GB; Q4_K_XL 17,7 GB para 32 GB; Q6_K 22,4 GB para 48 GB (recomendado); Q8_0 29,0 GB para 64 GB o más.
- Para entrada de imagen hay que sumar 0,9 GB del proyector `mmproj-Qwen3.8-27B-opencode-F16.gguf`.
- En 16 GB el autor advierte de cerrar otras aplicaciones, limitar los prompts a unos pocos miles de tokens y, en macOS, ampliar el límite de memoria cableada de GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (efectivo hasta reiniciar).
- Cabe en GPU de consumo: con Q4_K_XL (17,7 GB) o Q4_K_M (16,8 GB) se ajusta a GPUs de 24 GB; Q2_K_XL y Q3_K_XL caben en tarjetas de 12–16 GB.
- Modelos de GPU concretos recomendados: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (`llama-server`, con soporte de MTP), LM Studio y Ollama; en Mac hay builds MLX de 3, 4, 6 y 8 bits y bf16 publicadas por el mismo autor.
- Latencia y throughput: no disponibles; el autor solo indica la aceleración cualitativa de decodificación gracias a la capa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-adapted-GGUF | ~27,3 B | no disponible | SWE-bench Pro 51,0 %; Terminal-Bench 2.1 52,4 % (con razonamiento desactivado) | Apache 2.0 | GGUF en el Hub, builds MLX del mismo autor |
| Qwen/Qwen3.8-27B (base) | no disponible en la información | no disponible | SWE-bench Pro 35,3 %; Terminal-Bench 2.1 46,4 % | no disponible | Hugging Face, revisión `3756181` |
| harness-hub/Qwen3.8-27B-opencode-adapted (LoRA sin fusionar) | adaptador sobre 27,3 B nominales | no disponible | Mismos resultados que la versión GGUF | Apache 2.0 | Hugging Face, revisión `b4171c0`, requiere cargar `--lora` en llama.cpp |

No se dispone de datos de un tercer modelo comparable fuera de esta familia en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_K_XL degradan la fidelidad de forma medible: Q2_K_XL queda en 85,0 % de coincidencia de siguiente token respecto a Q8_0 (KL 0,1316) y Q3_K_XL en 92,0 %; los resultados de benchmarks del adaptador se publicaron con el modelo completo, no con estas cuantizaciones.
- Los archivos Q3_K_M e IQ2_M están marcados por el autor como antiguos y superados por Q3_K_XL e Q2_K_XL, que son más pequeños y más fieles.
- Con 16 GB de memoria hay que limitar el prompt a unos pocos miles de tokens, lo que puede recortar el contexto efectivo en tareas de agente con historial largo.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados no declarados, por lo que no se garantiza comportamiento fiable fuera de los idiomas del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y el adaptador provienen de terceros (Qwen y harness-hub) y no se detallan restricciones adicionales en la información disponible.
- El modo de razonamiento debe gestionarse de forma explícita (etiquetas think): los resultados destacados se obtuvieron con el razonamiento desactivado.
- La capa MTP y la entrada de imagen dependen de la versión de llama.cpp y de descargar el `mmproj`; sin él, el modelo funciona solo con texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- OpenCode: https://opencode.ai
- Builds MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit · https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit · https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit · https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit · https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
