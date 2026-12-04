# netprojects/Qwen3.8-27B-opencode-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted`, el cual a su vez se aplica sobre el modelo base `Qwen/Qwen3.8-27B`. El adaptador fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como el motor del agente de programación OpenCode en tareas de ingeniería de software y de terminal. El resultado es un modelo de 27.781.427.952 parámetros (unos 27,8 mil millones) que combina el conocimiento del base Qwen3.8-27B con un ajuste específico para flujos agénticos de código.

Esta build concreta, publicada por netprojects, fusiona el adaptador en el modelo base (revisiones `b4171c0` y `3756181` respectivamente) y convierte los pesos a MLX con mlx-vlm, incluyendo el codificador visual y la capa MTP de Qwen. Las capas lineales se cuantizan a 4 bits en modo afín con grupo 64, dando un repositorio de 16,3 GB. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal de entrada.

Su relevancia actual radica en que permite ejecutar localmente en un Mac un agente de código con un rendimiento declarado notablemente superior al del base en tareas de ingeniería de software: según el autor, SWE-bench Pro (hard 51) pasa del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 %, con el modo thinking desactivado y generando aproximadamente una sexta parte de los tokens. La model card indica además que existe una build más reciente (LayerFit-MLX-4bit) y que la versión de 6 bits es la recomendada por equilibrio entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-27B (familia `qwen3_5`), con codificador visual y capa MTP (multi-token prediction) incluidas en la conversión |
| Parametros totales | 27.781.427.952 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (esta build); la familia incluye 3, 4, 6, 8 bits y bf16, además de GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); existen builds GGUF en el mismo repositorio de autor |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer multimodal de la familia `qwen3_5` con codificador visual, sobre el que se aplica un adaptador LoRA entrenado por harness-hub. La conversión a MLX incluye tanto el codificador visual como la capa MTP de Qwen, lo que permite decodificación multi-token y entrada de imágenes además de texto. Los pesos resultantes se cuantizan a 4 bits en modo afín con grupo de tamaño 64, manteniendo la estructura del modelo original.

El adaptador se entrenó con aprendizaje por refuerzo usando AsyncGRPO en TRL, con el objetivo explícito de servir como modelo de respaldo del agente OpenCode en tareas de ingeniería de software y de terminal. La model card indica que el entrenamiento y la evaluación se realizaron con el modo thinking desactivado. En cuanto a datos de entrenamiento (número de tokens, composición del dataset) y detalles del proceso de RLHF/DPO, la información proporcionada no los detalla y remite a la card original del adaptador. La build de 4 bits declara una fidelidad del 96,7 % de mismo siguiente token respecto a bf16 y una divergencia KL de 0,0203 frente a bf16.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Capacidad de visión: el pipeline es image-text-to-text y la conversión incluye el codificador visual; se puede invocar con mlx-vlm.
- Programación agéntica: ajustado específicamente para tareas de ingeniería de software y de terminal dentro del agente OpenCode.
- Ejecución de tareas multi-paso con herramientas: el entrenamiento está orientado a flujos de agente con llamadas a herramientas y ejecución de comandos.
- Modo thinking configurable: el adaptador se entrenó con thinking desactivado y la card recomienda mantenerlo así; se controla con `enable_thinking: false` en la plantilla de chat.
- Decodificación multi-token (MTP) disponible por la inclusión de esa capa en la conversión.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no se detalla explícitamente en la información, aunque el uso como agente OpenCode implica interacción con herramientas.

## Casos de uso

- **Agente de código local en Mac**: servir el modelo con `mlx_lm.server` y conectarlo a OpenCode mediante un proveedor compatible con la API de OpenAI, de modo que el agente resuelva tareas como "encuentra por qué fallan los tests en tests/test_parser.py y corrige el bug" sin salir del equipo. Adecuado por el ajuste específico al arnés de OpenCode y por el tamaño de 16,3 GB, que encaja en Macs de 32 GB.
- **Reparación de bugs y tareas de ingeniería de software**: usar el modelo para localizar y corregir defectos en repositorios existentes, aprovechando el incremento declarado en SWE-bench Pro (35,3 % a 51,0 %) frente al base.
- **Automatización de tareas de terminal**: ejecutar y encadenar comandos de shell para operaciones de mantenimiento, diagnóstico o refactorización de scripts, apoyándose en el rendimiento declarado en Terminal-Bench 2.1 (46,4 % a 52,4 %).
- **Asistente de programación en el editor**: integrarlo como backend local en LM Studio (variante MLX) o mediante el servidor de mlx-lm para autocompletado y generación de funciones, como el ejemplo de la card de convertir "1.5M" a bytes.
- **Análisis de capturas y diagramas en flujos de desarrollo**: al conservar el codificador visual, se le pueden pasar imágenes (capturas de errores, diagramas de arquitectura) junto con texto para que razone sobre ellas con mlx-vlm.
- **Generación de código en pipelines de CI/CD con control de coste**: al generar aproximadamente una sexta parte de los tokens que el base en modo thinking alto manteniendo resultados equivalentes según el autor, reduce el coste y la latencia en tareas repetitivas de revisión o parcheo automático.
- **Prototipado de agentes de investigación**: usar el modelo como base para experimentar con arneses agénticos propios, aprovechando que la familia incluye builds GGUF y adaptadores LoRA para distintos entornos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al adaptador original (harness-hub), evaluados bajo OpenCode con thinking desactivado, comparando el adaptador frente al modelo base:

| Benchmark | Base Qwen3.8-27B | Adaptador opencode-adapted |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |

La card indica además que, con thinking desactivado, el adaptador iguala al modelo base con thinking en su esfuerzo máximo generando aproximadamente una sexta parte de los tokens. No se han publicado resultados de benchmarks específicos para esta cuantización de 4 bits en la información disponible; solo se aportan métricas de fidelidad frente a bf16 (96,7 % de mismo siguiente token, KL 0,0203).

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio ocupa 16,3 GB; la card recomienda que la descarga no supere aproximadamente el 60 % de la memoria del equipo para dejar espacio a macOS y a un prompt largo.
- **Mac de 32 GB**: build recomendada para esta cuantización de 4 bits (16,3 GB).
- **Mac de 24 GB**: la card sugiere la build de 3 bits (13,1 GB) o GGUF Q3_K_M (13,5 GB); la de 4 bits no se recomienda aquí.
- **Mac de 16 GB**: solo como opción "stretch" con GGUF IQ2_M (10,2 GB), cerrando otras aplicaciones y ajustando `iogpu.wired_limit_mb`.
- **Mac de 48 GB**: se recomienda la build de 6 bits (23,1 GB); 64 GB o más para la de 8 bits (30,0 GB); 128 GB para bf16 (55,6 GB).
- **GPU dedicadas (A100, H100, RTX 4090)**: no aplica; esta build es específica de Apple Silicon (MLX). Para CUDA habría que usar otras builds (GGUF) del mismo autor.
- **Opciones de despliegue**: `mlx-lm` (servidor compatible con OpenAI, versión >= 0.32.2), `mlx-vlm` (>= 0.7.11) para entrada de imágenes, LM Studio en variante MLX y OpenCode como cliente. Para llama.cpp, Ollama o LM Studio con GGUF existen builds GGUF del mismo autor.
- **Latencia y throughput**: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-MLX-4bit (esta build) | 27,8 B | no disponible | Agente de código, multimodal, MLX 4 bits | Apache 2.0 | Hugging Face, 1522 descargas |
| Qwen3.8-27B-opencode-adapted-MLX-6bit (misma familia) | 27,8 B | no disponible | Igual, 6 bits, recomendada por el autor | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit (misma familia) | 27,8 B | no disponible | Igual, 4 bits con bits por capa (LayerFit), build más reciente | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27,8 B | no disponible | Modelo general multimodal sin ajuste agéntico | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (por ejemplo, otros agentes de código de tamaño similar) para una comparación cruzada.

## Limitaciones y advertencias

- La build de 4 bits pierde fidelidad frente a bf16: 96,7 % de mismo siguiente token y KL de 0,0203, frente al 98,7 % y 0,0014 de la build de 6 bits. Para producción sensible a la calidad se recomienda la de 6 bits.
- El adaptador se entrenó y evaluó con thinking desactivado; la card recomienda mantenerlo apagado. Usarlo con thinking activado puede degradar el comportamiento esperado.
- La model card marca esta build como "superseded" por la LayerFit-MLX-4bit, que es más reciente; esta se mantiene por compatibilidad con instalaciones existentes.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues con requisitos concretos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código conviene validar los parches con tests y revisión humana.
- Es una cuantización específica para Apple Silicon (MLX); no es directamente utilizable en GPUs CUDA sin recurrir a otras builds (GGUF).
- Sesgos conocidos: no disponible (no se documentan en la información proporcionada).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del adaptador original antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build más reciente (LayerFit-MLX-4bit): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Repositorio de builds del autor: https://huggingface.co/netprojects
- OpenCode (agente de código): https://opencode.ai
