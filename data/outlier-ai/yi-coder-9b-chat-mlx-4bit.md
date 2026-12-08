# Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit

## Resumen

Yi-Coder-9B-Chat-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo 01-ai/Yi-Coder-9B-Chat, publicada por Outlier-Ai para su ejecución local en Macs con chip Apple Silicon. El modelo original, desarrollado por 01.AI, es un transformer decoder-only de 8.829 millones de parámetros (8,8B) especializado en generación de código y conversación, con soporte para inglés y chino. Esta versión mantiene la licencia Apache 2.0 del modelo base y está pensada para inferencia on-device mediante el framework MLX de Apple.

La conversión resuelve el problema de desplegar un modelo de código de casi 9B parámetros en hardware de consumo Apple sin depender de la nube. El repositorio ocupa 5,0 GB, lo que permite cargarlo en Macs con memoria unificada moderada (MacBook Air, Mac mini, MacBook Pro) y ejecutarlo con `mlx-lm`. Es relevante para desarrolladores que necesitan un asistente de código privado, offline y sin claves de API, integrado en el ecosistema macOS.

Al tratarse de una cuantización y no de un modelo nuevo, sus capacidades y limitaciones heredan las del Yi-Coder-9B-Chat original; el valor añadido está en el formato MLX 4-bit y en la reducción de huella de memoria para Apple Silicon. No se han publicado resultados de benchmarks específicos de esta conversión en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Yi, base llama) |
| Parámetros totales | 8.829.407.232 (8,8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base; consultar model card de 01-ai/Yi-Coder-9B-Chat) |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Yi, con 8,8B parámetros totales, publicado originalmente por 01.AI como Yi-Coder-9B-Chat. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí. La etiqueta `base_model` indica que se trata de una cuantización del checkpoint original, no de un reentrenamiento.

La innovación técnica de esta publicación es la cuantización a 4 bits en formato MLX, optimizada para el framework MLX de Apple y para ejecución sobre Metal en chips M1, M2, M3 y M4. El proceso reduce el peso del repositorio a 5,0 GB y permite cargar el modelo con `mlx-lm`. No se documentan técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de código en múltiples lenguajes (la model card incluye ejemplos de Python y SQL).
- Conversación multi-turno en modo chat/instruct.
- Refactorización y depuración de código (ejemplo "Debug refactor" en la model card).
- Generación de consultas SQL complejas con agregaciones y ventanas temporales.
- Explicación de código y documentación breve (docstrings).
- Soporte multilingüe limitado a inglés y chino.
- Inferencia local offline sin claves de API ni límites de uso (según la propuesta de la app Outlier).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de código privado en macOS: cargar el modelo con `mlx-lm` en un MacBook Pro o Mac Studio para autocompletar y generar funciones sin enviar código a la nube, aprovechando la licencia Apache 2.0 y la ejecución on-device.
- Refactorización local de módulos: usar el modelo en modo chat para reescribir funciones por legibilidad y detectar bugs, como propone el ejemplo de la model card, sin salir del entorno de desarrollo.
- Generación de consultas SQL: traducir requisitos en lenguaje natural a consultas SQL con joins y filtros temporales (por ejemplo, top 10 usuarios por valor de compra en 90 días) para analistas que trabajan en local.
- Documentación automática de código: generar docstrings y comentarios breves en pipelines de pre-commit o scripts de CI ejecutados en runners macOS con Apple Silicon.
- Prototipado educativo: entorno de aprendizaje de programación en Python y SQL donde el estudiante ejecuta el modelo en su propio portátil sin coste de API.
- Automatización de scripts en Mac mini como servidor local: desplegar el modelo como servicio de generación de código para herramientas internas del equipo, con `mlx-lm` y sin dependencia de conectividad.
- Procesamiento de código bilingüe inglés-chino: equipos que trabajan con documentación o bases de código en ambos idiomas pueden beneficiarse del soporte nativo de estos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras mencionadas provienen de experimentos internos y no de tests de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput para esta conversión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 5,0 GB en 4-bit; se recomienda al menos 8 GB de memoria unificada libre para cargar pesos y contexto, y 16 GB para trabajar con comodidad en contextos largos.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (etiquetas de la model card), incluyendo MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo Apple: sí, en equipos con memoria unificada suficiente; no está pensado para GPUs NVIDIA/AMD en esta conversión (formato MLX).
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`), app Outlier para macOS, y cualquier herramienta compatible con MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yi-Coder-9B-Chat-MLX-4bit (este) | 8,8B | No disponible | Apache 2.0 | MLX 4-bit | Conversión para Apple Silicon |
| 01-ai/Yi-Coder-9B-Chat | 8,8B | No disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |
| Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit | 7B (aprox.) | No disponible | No disponible | MLX 4-bit | Conversión similar de Outlier, algo menor |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30B (MoE) | No disponible | No disponible | MLX 4-bit | Mayor tamaño y arquitectura MoE |

La comparativa se limita a alternativas del mismo ecosistema MLX publicadas por el mismo autor; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al heredar del modelo base, pueden aparecer sesgos presentes en los datos de entrenamiento originales de 01.AI.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el código generado debe revisarse y probarse antes de usarlo en producción.
- Idiomas: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: la longitud de contexto no se especifica en esta conversión; debe consultarse la model card del modelo base antes de diseñar flujos con prompts largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de cualquier dependencia (MLX, mlx-lm).
- La model card advierte de que este modelo no se distribuye en la app Outlier y que las cifras citadas provienen de experimentos internos, no de tests de release.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo original en tareas de razonamiento o código complejo; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Formato MLX: no es portable a GPUs NVIDIA ni a servidores Linux estándar sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-9B-Chat
- App Outlier: https://outlier.host/
- Otras conversiones de Outlier:
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
