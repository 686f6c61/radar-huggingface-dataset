# netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-8bit es una conversión a formato MLX en cuantización de 8 bits de un modelo Qwen3.8-27B de 27.781 millones de parámetros, afinado mediante LoRA con aprendizaje por refuerzo (AsyncGRPO en TRL) por el equipo harness-hub para funcionar como motor del agente de programación OpenCode. Esta build concreta la publica el usuario netprojects y está pensada exclusivamente para Apple Silicon, ya que emplea la librería MLX y el formato safetensors nativo de MLX en lugar de GGUF. El modelo es multimodal (image-text-to-text) e incluye el codificador de visión y la capa MTP de Qwen.

El interés de esta ficha reside en que combina tres cosas poco habituales en un mismo artefacto: un modelo de 27B con capacidades de agente de terminal y edición de código, una adaptación específica entrenada con RL para tareas de ingeniería de software, y una cuantización de 8 bits que conserva un 99,2 % de coincidencia en el siguiente token respecto a bf16 con una divergencia KL de solo 0,0004. Con 30,0 GB de pesos, está dirigida a Macs de 64 GB o más.

La relevancia actual viene del auge de los agentes de código locales: el modelo base adaptado mejora SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 % respecto al Qwen3.8-27B original, y lo hace con el modo thinking desactivado generando aproximadamente una sexta parte de los tokens. Eso lo convierte en una opción atractiva para despliegues locales en los que el coste por token y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (tag `qwen3_5`), con codificador de visión y capa MTP (multi-token prediction); linear layers cuantizadas a 8 bits afines con grupo 64 |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta build); la familia incluye 3, 4, 6 y 8 bits MLX, bf16 y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, convertible a GGUF en otras builds de la familia) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B (revisión 3756181) y le aplica el adaptador LoRA de harness-hub (revisión b4171c0), fusionado y convertido a MLX con mlx-vlm. La arquitectura es un transformer multimodal de la familia Qwen3.5 que incorpora un codificador de visión y una capa MTP (multi-token prediction) de Qwen, ambos preservados en esta conversión. Las capas lineales se cuantizan de forma afín a 8 bits con tamaño de grupo 64, lo que produce un artefacto de 30,0 GB.

El entrenamiento del adaptador se realizó con aprendizaje por refuerzo, concretamente AsyncGRPO implementado en TRL, sobre tareas de ingeniería de software y de terminal, con el objetivo de que el modelo sirviera de motor del agente OpenCode. Según la model card, el adaptador se entrenó y evaluó con el modo thinking desactivado, y en esa configuración iguala al modelo base con thinking a máximo esfuerzo generando alrededor de una sexta parte de los tokens. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y edición de código, con orientación específica a tareas de ingeniería de software (resolución de bugs, parches, tests).
- Ejecución de tareas de terminal y agentes de línea de comandos, gracias al entrenamiento RL sobre Terminal-Bench.
- Tool calling y function calling en el formato XML de Qwen (`<tool_call><function=...><param=...`), idéntico al del modelo base.
- Capacidades multimodales de imagen a texto mediante mlx-vlm (por ejemplo, interpretar capturas de pantalla de una terminal).
- Modo thinking opcional, aunque el adaptador está entrenado y recomendado con thinking desactivado.
- Integración con OpenCode como proveedor local compatible con la API de OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de corrección de bugs en local: el modelo se sirve con `mlx_lm.server` y se conecta a OpenCode para lanzar tareas del tipo "encuentra por qué fallan los tests de tests/test_parser.py y corrige el bug", aprovechando el entrenamiento RL específico en SWE-bench Pro.
- Automatización de tareas de terminal: gracias a su rendimiento en Terminal-Bench 2.1 (52,4 %), puede encadenar comandos, interpretar salidas y corregir errores en flujos de shell sobre un Mac de desarrollo.
- Asistente de código en el IDE con LM Studio: al ser una build MLX, se carga directamente en LM Studio con backend MLX y se expone como endpoint compatible con OpenAI para plugins de editor.
- Análisis de capturas de terminal o de errores visuales: con mlx-vlm se le puede pasar una imagen (`--image screenshot.png`) y preguntar qué error muestra la consola, útil en soporte técnico o depuración remota.
- Revisión de parches y generación de tests en pipelines locales de CI: al soportar tool calling y mantener el formato de Qwen, se puede integrar en scripts que invoquen herramientas de test y análisis estático sin salir del equipo.
- Prototipado de agentes multi-paso con bajo coste por token: el modo thinking desactivado genera aproximadamente una sexta parte de los tokens que el modelo base a máximo esfuerzo, lo que abarata y acelera bucles de agente largos.
- Despliegue de un asistente de código privado y sin conexión: la licencia Apache 2.0 y la ejecución local en Apple Silicon permiten usarlo con código propietario sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, bajo OpenCode y con thinking desactivado, frente al modelo base Qwen3.8-27B:

| Benchmark | Modelo base | Adaptador OpenCode | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos |

Fidelidad de la cuantización respecto a bf16 (build MLX de 8 bits):

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| 6 bits (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| 8 bits (esta build) | 30,0 GB | 99,2 % | 0,0004 |
| 4 bits | 16,3 GB | 96,7 % | 0,0203 |
| 3 bits | 13,8 GB | 93,4 % | 0,0812 |
| bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para esta build.

## Requisitos de hardware

- VRAM/memoria unificada: 30,0 GB de pesos para la build de 8 bits; la model card recomienda Macs de 64 GB o más para esta variante.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M-series Pro, Max o Ultra). No está pensada para GPU NVIDIA ni AMD, ya que usa MLX.
- ¿Cabe en GPU de consumo? Solo en equipos Apple con memoria unificada suficiente; para Macs de 24 GB existe la build de 3 bits (13,1 GB) y para 32 GB la de 4 bits (16,5 GB). En 16 GB solo es viable la variante GGUF IQ2_M (10,2 GB).
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI, versión >= 0.32.2), `mlx-vlm` (>= 0.7.11) para entrada de imágenes, LM Studio con backend MLX, y GGUF vía llama.cpp u Ollama usando las builds GGUF de la familia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit | 27,78 B | no disponible | Agente de código local en Apple Silicon, 8 bits | Apache 2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-opencode-adapted | no disponible | no disponible | Adaptador LoRA original (bf16) para OpenCode | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Modelo base multimodal de Qwen | Apache 2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27,78 B (23,1 GB) | no disponible | Misma adaptación, cuantización 6 bits recomendada | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de terceros (por ejemplo, otros agentes de código de tamaño similar) en la información proporcionada para una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con thinking desactivado; la model card recomienda mantenerlo off. Usarlo con thinking activado puede degradar el rendimiento respecto a lo reportado.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base Qwen3.8-27B, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; en tareas de código puede generar parches plausibles pero incorrectos, por lo que conviene validar con tests.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha, lo que impide garantizar un comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original de harness-hub antes de redistribuir.
- Dependencia de hardware: esta build solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconvertir a GGUF u otro formato.
- Memoria: con 30,0 GB de pesos, en Macs de 64 GB queda poco margen para prompts largos y el sistema operativo; la model card sugiere que la descarga no supere aproximadamente el 60 % de la memoria disponible.
- El repositorio tiene pocas descargas (663) y un solo like, por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Build LayerFit MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- OpenCode: https://opencode.ai
