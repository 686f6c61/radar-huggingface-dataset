# netprojects/Qwen3.8-27B-pi-MLX-6bit

## Resumen

Qwen3.8-27B-pi-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.8-27B, adaptado mediante LoRA y aprendizaje por refuerzo (AsyncGRPO en TRL) por harness-hub para funcionar como el modelo subyacente del agente de programación pi (earendil-works/pi). Esta build concreta la publica netprojects, que convierte el adaptador fusionado a MLX con mlx-vlm, incluyendo el codificador de visión y la capa MTP (multi-token prediction) de Qwen. Con 27.781.427.952 parámetros (~27,8 mil millones) y 23,1 GB de pesos, está pensada para ejecutarse localmente en Apple Silicon.

El modelo resuelve el problema de tener un agente de codificación y terminal capaz de operar con menos llamadas a herramientas y mayor tasa de éxito en tareas de ingeniería de software, manteniendo una huella de memoria que cabe en Macs de 48 GB. Según los resultados publicados por harness-hub, con el modo thinking desactivado, el adaptador mejora Terminal-Bench 2.1 del 39,5% al 55,8% y SWE-bench Pro (hard 51) del 29,4% al 62,7% respecto al modelo base, con entre un 55% y un 64% menos de llamadas a herramientas por tarea.

La relevancia actual radica en que ofrece un equilibrio medido entre tamaño y fidelidad: la cuantización de 6 bits (afín, grupo 64) conserva el 99,0% del siguiente token respecto a bf16 con una divergencia KL de solo 0,0015, lo que lo convierte en la build recomendada para Macs de 48 GB. La licencia es Apache 2.0 y la arquitectura subyacente es un transformer Qwen3.5 con capacidades multimodales (image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5) con codificador de visión y capa MTP; conversión MLX |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín, grupo 64 (esta build); también existen builds MLX de 2.5, 3, 4 y 8 bits y bf16, además de GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también disponible GGUF en otros repos |
| Libreria | mlx (mlx-lm, mlx-vlm, LM Studio MLX) |
| Tamano del repo | 23,1 GB |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Pipeline | image-text-to-text |
| Descargas | 387 |
| Fecha de creacion | 2026-11-18 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3.5 (etiqueta qwen3_5) con un codificador de visión integrado, lo que habilita el pipeline image-text-to-text, y una capa MTP (multi-token prediction) que se conserva en la conversión a MLX. El adaptador original de harness-hub se entrenó con aprendizaje por refuerzo mediante AsyncGRPO en TRL sobre tareas de ingeniería de software y de terminal, con el objetivo de servir de motor al agente pi. Posteriormente, netprojects fusionó el LoRA en el modelo base Qwen3.8-27B y convirtió el conjunto a MLX con mlx-vlm, cuantizando las capas lineales a 6 bits en modo afín con grupo 64.

El tokenizador y la plantilla de chat son los archivos originales de harness-hub, sin cambios, por lo que mantienen el mismo vocabulario y formato de llamadas a herramientas que Qwen3.8. El adaptador se entrenó y evaluó con el modo thinking desactivado, y la model card recomienda mantenerlo así en producción. La fidelidad de la cuantización está documentada: esta build de 6 bits conserva el 99,0% del siguiente token respecto a bf16 con una KL de 0,0015, frente al 99,1%/0,0004 del 8 bits, el 95,6%/0,0201 del 4 bits, el 91,4%/0,0884 del 3 bits y el 85,5%/0,2363 del 2.5 bits.

## Capacidades

- Generación de texto y razonamiento general sobre el modelo base Qwen3.8-27B.
- Codificación y tareas de ingeniería de software: el adaptador está especializado en resolución de bugs, parches y trabajo sobre repositorios.
- Operación de terminal y ejecución de comandos en entornos de agente (Terminal-Bench 2.1).
- Uso de herramientas (tool calling / function calling) con el formato de Qwen3.8, conservado en el tokenizador y la plantilla de chat.
- Razonamiento multi-paso y agentes: diseñado como motor del agente pi con menos llamadas a herramientas por tarea.
- Capacidades multimodales de imagen a texto (image-text-to-text) mediante mlx-vlm: interpretación de capturas de pantalla, terminales e imágenes.
- Modo thinking desactivable mediante la plantilla de chat (enable_thinking); se recomienda desactivado según el autor.
- Compatibilidad con la API Chat Completions de OpenAI a través del servidor de mlx-lm.

## Casos de uso

- Agente de codificación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente pi mediante `~/.pi/agent/models.json` con `api: openai-completions`, de modo que el agente resuelva tareas de reparación de tests y bugs sobre el repositorio local sin salir de la máquina.
- Resolución de fallos en CI: usar el modelo para leer la salida de tests fallidos (por ejemplo, `tests/test_parser.py`) e identificar y proponer el parche, aprovechando su entrenamiento específico en SWE-bench Pro y su menor número de llamadas a herramientas.
- Automatización de terminal: ejecutar tareas de administración y diagnóstico en la shell con un agente que interpreta la salida de comandos y decide el siguiente paso, adecuado por su rendimiento en Terminal-Bench 2.1.
- Análisis de capturas de pantalla y errores visuales: con mlx-vlm, pasar una imagen de terminal o de una interfaz y preguntar por el error mostrado, útil para soporte técnico y depuración asistida.
- Asistente de programación en LM Studio: cargar la build MLX de 6 bits en LM Studio en un Mac de 48 GB para disponer de un asistente de código local con tool calling y contexto de repositorio.
- Prototipado de agentes en Python: integrar el modelo vía mlx-lm para generar funciones y scripts (por ejemplo, un parser de "1.5M" a bytes) en flujos de experimentación sin depender de APIs externas.
- Evaluación de adaptadores y cuantizaciones: usar esta build como referencia de fidelidad (99,0% de coincidencia con bf16) para comparar el impacto de distintas cuantizaciones en tareas de agente.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, con el agente pi y thinking desactivado, comparando con el modelo base:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64% menos | reducción |

Fidelidad de cuantización frente a bf16 (builds MLX de netprojects):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| 6-bit (esta) | 23,1 GB | 99,0% | 0,0015 |
| 8-bit | 30,0 GB | 99,1% | 0,0004 |
| 4-bit | 16,3 GB | 95,6% | 0,0201 |
| 3-bit | 13,8 GB | 91,4% | 0,0884 |
| 2.5-bit | 11,8 GB | 85,5% | 0,2363 |
| bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,1 GB de pesos; la model card recomienda Macs de 48 GB para esta build, dejando espacio para macOS y prompts largos (la descarga es como máximo ~60% de la memoria).
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o más para la build de 6 bits; 64 GB o más para la de 8 bits; 128 GB para bf16.
- Cabe en consumer GPU: no aplica a GPU NVIDIA; está orientado a Mac. En Macs de 24 GB usar la build de 3 bits (13,1 GB) o GGUF Q3_K_M (13,5 GB); en 32 GB, la de 4 bits (16,5 GB) o Q4_K_M (16,8 GB); en 16 GB, la de 2.5 bits (11,5 GB) o IQ2_M (10,2 GB).
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm (inferencia con imágenes), LM Studio (MLX), y GGUF mediante llama.cpp, Ollama o LM Studio.
- Ajuste opcional en Macs de 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (hasta reiniciar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-MLX-6bit (esta build) | 27,8 B | no disponible | Terminal-Bench 2.1 55,8%; SWE-bench Pro 62,7% (con pi, thinking off) | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-pi-adapted (adaptador original) | 27,8 B (base) | no disponible | mismos resultados de referencia del adaptador | Apache 2.0 | safetensors, requiere fusión |
| Qwen3.8-27B (base) | 27,8 B | no disponible | Terminal-Bench 2.1 39,5%; SWE-bench Pro 29,4% | Apache 2.0 | safetensors |
| Builds MLX alternativas (2.5, 3, 4, 8 bits, bf16) | 27,8 B | no disponible | fidelidad decreciente según bits | Apache 2.0 | MLX |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el modo thinking desactivado; activarlo puede degradar el comportamiento esperado.
- Usa la API Chat Completions (`api: openai-completions`), no la API Responses; el autor lo señala como requisito para el agente pi.
- Está optimizado para Apple Silicon y MLX; no es directamente desplegable en GPU NVIDIA sin recurrir a las builds GGUF.
- La cuantización de 6 bits introduce una divergencia pequeña pero no nula (KL 0,0015; 99,0% de coincidencia con bf16); para máxima fidelidad usar 8 bits o bf16.
- En Macs de 16 GB la build de 6 bits no cabe; hay que recurrir a 2.5 o 3 bits, con pérdida notable de fidelidad (85,5% y 91,4%).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- Longitud de contexto: no disponible; conviene no asumir ventanas largas sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales que conviene revisar en sus repositorios originales.
- Solo 387 descargas y 0 likes en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX de 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
