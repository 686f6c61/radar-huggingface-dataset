# netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-8bit es una conversión a MLX en cuantización de 8 bits del modelo harness-hub/Qwen3.8-27B-opencode-adapted, un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) sobre Qwen/Qwen3.8-27B para funcionar como el modelo detrás del agente de programación OpenCode en tareas de ingeniería de software y terminal. La conversión la publica el usuario netprojects y está orientada exclusivamente a Apple Silicon, con el codificador de visión y la capa MTP de Qwen incluidas.

El modelo resuelve el problema de disponer localmente en un Mac de un agente de código capaz de operar sobre repositorios y terminales sin depender de API externas. Su relevancia actual radica en que el adaptador original mejora de forma medible el rendimiento del modelo base en SWE-bench Pro (hard 51) del 35,3% al 51,0% y en Terminal-Bench 2.1 del 46,4% al 52,4%, y lo hace con el modo de razonamiento desactivado, generando aproximadamente una sexta parte de los tokens que el modelo base con esfuerzo máximo.

Esta build concreta ocupa 30,0 GB en disco y conserva el 99,2% de los siguientes tokens idénticos respecto a bf16, con una divergencia KL de 0,0004, lo que la sitúa como la variante cuantizada más fiel al modelo de referencia. La arquitectura subyacente es la de Qwen3.8-27B (familia Qwen3.5, transformer multimodal de 27.000 millones de parámetros), aunque la model card no detalla la configuración interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.8-27B (tag qwen3_5), con codificador de visión y capa MTP incluidos; detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afín con grupo de 64 (lineales); existen builds de 3, 4, 6 y 8 bits y bf16 del mismo autor |
| Idiomas soportados | No disponibles (la model card indica "same vocabulary and tool-call format as Qwen3.8-27B") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx, compatible con mlx-lm, mlx-vlm y LM Studio MLX) |

## Arquitectura y entrenamiento

La build parte de Qwen/Qwen3.8-27B (revisión 3756181) con el LoRA de harness-hub/Qwen3.8-27B-opencode-adapted (revisión b4171c0) fusionado, y se convierte a MLX mediante mlx-vlm incluyendo el codificador de visión y la capa MTP (multi-token prediction) de Qwen. En esta variante, las capas lineales se cuantizan a 8 bits con cuantización afín y tamaño de grupo 64. El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin cambios, por lo que el vocabulario y el formato de llamadas a herramientas son idénticos a los de Qwen3.8-27B.

El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo mediante AsyncGRPO en TRL, específicamente para operar como el modelo de OpenCode en tareas de ingeniería de software y terminal. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset; remite a la ficha del adaptador original para el método, los datos y los resultados completos. El adaptador se entrenó y evaluó con el razonamiento desactivado (etiquetas think desactivadas), y en esa configuración iguala al modelo base con razonamiento en su esfuerzo máximo generando alrededor de una sexta parte de los tokens.

## Capacidades

- Generación de texto y razonamiento con el modo de razonamiento desactivable mediante el parámetro enable_thinking de la plantilla de chat.
- Entrada de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido, con soporte de mlx-vlm.
- Agente de programación: entrenado específicamente para entender y editar código en repositorios, diagnosticar tests fallidos y ejecutar tareas sobre terminal.
- Llamadas a herramientas en el formato XML de Qwen, compatible con el flujo de OpenCode.
- Flujos agénticos de varios pasos orientados a tareas de ingeniería de software (SWE-bench Pro y Terminal-Bench 2.1).
- Preguntas sobre capturas de pantalla o salida de terminal en formato imagen.
- Multilingüismo: no disponible como dato explícito; el model card solo indica la equivalencia de vocabulario con Qwen3.8-27B.

## Casos de uso

- Agente de código local en Mac: servir el modelo con mlx_lm.server en el puerto 8000 y registrarlo como proveedor local en opencode.json; el modelo ejecuta tareas del tipo "encuentra por qué fallan los tests de tests/test_parser.py y corrige el error" sin salir del equipo.
- Revisión de errores a partir de capturas: usando mlx-vlm se puede pasar una imagen de una terminal y preguntar qué error muestra, útil para triaje rápido en equipos de soporte o desarrollo.
- Automatización de tareas de terminal en local: el adaptador mejora Terminal-Bench 2.1 del 46,4% al 52,4%, por lo que es adecuado para scripts de operación repetitivos (compilación, ejecución de suites de tests, gestión de ficheros) invocados desde un agente.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon, permite tratar código propietario sin enviarlo a servicios externos.
- Integración en flujos de CI/CD de desarrollo local: el servidor OpenAI-compatible de mlx-lm permite conectar herramientas que hablen ese protocolo (por ejemplo, LM Studio) sin adaptadores adicionales, para generar parches o explicar fallos de build.
- Prototipado de agentes de programación para investigadores: la build de 8 bits ofrece fidelidad casi bf16 (99,2% de siguientes tokens idénticos, KL 0,0004) en Macs de 64 GB o más, útil para evaluar el efecto del adaptador sin infraestructura GPU.
- Asistente de análisis de código con imágenes: combinando el codificador de visión con la generación de texto se pueden comentar diagramas o capturas de una aplicación junto con fragmentos de código.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, bajo OpenCode y con razonamiento desactivado:

| Benchmark | Modelo base | Modelo con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Fidelidad de las cuantizaciones respecto a bf16, publicada por netprojects:

| Build | Tamano | Siguiente token identico a bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,7% | 0,0014 |
| MLX-8bit (esta build) | 30,0 GB | 99,2% | 0,0004 |
| MLX-4bit | 16,3 GB | 96,7% | 0,0203 |
| MLX-3bit | 13,8 GB | 93,4% | 0,0812 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- La model card recomienda esta build de 8 bits (30,0 GB) para Macs de 64 GB o más, dejando margen para macOS y prompts largos (la descarga ocupa como máximo alrededor del 60% de la memoria).
- Macs de 48 GB: build de 6 bits recomendada (23,1 GB) o GGUF Q6_K (22,4 GB).
- Macs de 32 GB: build de 4 bits (16,5 GB) o GGUF Q4_K_M (16,8 GB).
- Macs de 24 GB: build de 3 bits (13,1 GB) o GGUF Q3_K_M (13,5 GB).
- Macs de 16 GB: solo GGUF IQ2_M (10,2 GB), descrito como configuración al límite (cerrar aplicaciones, prompts de pocos miles de tokens y ampliar iogpu.wired_limit_mb a 12800).
- Macs de 128 GB: build bf16 de referencia (55,6 GB).
- Opciones de despliegue: mlx-lm (servidor OpenAI-compatible con mlx_lm.server, versión ≥0.32.2), mlx-vlm (≥0.7.11) para imágenes, LM Studio en modo MLX y OpenCode como cliente; existen builds GGUF para llama.cpp y Ollama.
- VRAM: no disponible (solo se ofrecen tamaños en disco y recomendaciones por memoria del Mac); latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit (esta build) | 27B | No disponible | SWE-bench Pro 51,0%; Terminal-Bench 2.1 52,4% | Apache 2.0 | MLX 8-bit, 30,0 GB |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27B | No disponible | Mismos resultados con 98,7% de tokens idénticos a bf16 (KL 0,0014) | Apache 2.0 | MLX 6-bit, 23,1 GB, recomendada |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27B | No disponible | Base del adaptador; misma evaluación con razonamiento desactivado | Apache 2.0 | Adaptador original (no cuantizado) |
| Qwen/Qwen3.8-27B | 27B | No disponible | SWE-bench Pro 35,3%; Terminal-Bench 2.1 46,4% (bajo OpenCode) | Apache 2.0 | Modelo base de Qwen |

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el razonamiento desactivado; la model card pide mantenerlo desactivado también en inferencia (enable_thinking: false). Activar el modo de thought no está validado y puede degradar el comportamiento esperado.
- La fidelidad de la cuantización de 8 bits no es perfecta (99,2% de siguientes tokens idénticos), aunque es la más alta de las builds publicadas.
- Solo se distribuye en formato MLX para Apple Silicon; no es ejecutable en GPU NVIDIA o AMD sin recurrir a otras builds (GGUF o los pesos originales).
- La build de 8 bits necesita un Mac de 64 GB o más para operar con prompts largos; en equipos de 24 o 32 GB hay que usar 3 o 4 bits, con pérdida de fidelidad (KL de 0,0812 y 0,0203 respectivamente).
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de alucinación del adaptador; hereda lo que corresponda a Qwen3.8-27B, cuyos datos no están en la información disponible.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta build; los únicos resultados son los de tareas de agente de código y terminal.
- La model card no menciona restricciones adicionales a la licencia Apache 2.0, que permite uso comercial con atribución y avisos de cambio.
- El recuento de parámetros está sin verificar según la propia plataforma, por lo que no deben inferirse tamaños de pesos o VRAM a partir del tag de 27B.

## Enlaces

- Hugging Face de esta build: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF (llama.cpp, Ollama): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor con el selector de builds por Mac: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuración de OpenCode: https://opencode.ai/config.json
