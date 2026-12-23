# Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit

## Resumen

Yi-Coder-9B-Chat-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo 01-ai/Yi-Coder-9B-Chat, publicada por Outlier-Ai. El modelo base, desarrollado por 01-ai, es un modelo de lenguaje orientado a generación de código y conversación, con arquitectura transformer y 9.000 millones de parámetros, afinado para instrucciones y tareas de programación.

Esta versión cuantizada está pensada para ejecución local en Apple Silicon (M1, M2, M3, M4) mediante MLX y mlx-lm, lo que permite inferencia sin conexión y sin nube en MacBook, Mac mini y Mac Studio. El repositorio ocupa 5,0 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en ofrecer un asistente de código conversacional ejecutable en hardware de consumo de Apple, con soporte para inglés y chino, orientado a desarrolladores que necesitan privacidad y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Yi-Coder-9B-Chat) |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base 01-ai/Yi-Coder-9B-Chat emplea una arquitectura transformer de 9.000 millones de parámetros, ajustada para instrucciones y generación de código. Esta conversión mantiene la arquitectura original y aplica cuantización de 4 bits en formato MLX, optimizada para el framework MLX de Apple y su backend Metal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO en la información proporcionada. La model card de esta conversión no documenta innovaciones técnicas adicionales más allá de la cuantización a 4 bits para Apple Silicon.

## Capacidades

- Generación de texto y código en inglés y chino.
- Conversación multi-turno en modo chat/instruct.
- Generación de código en lenguajes como Python y SQL (según los ejemplos de la model card).
- Refactorización y depuración de código.
- Ejecución local y sin conexión en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar funciones, consultas SQL y refactorizaciones directamente en el portátil del desarrollador mediante mlx-lm, sin enviar código a servicios externos.
- Revisión y depuración de código en entornos privados: al ejecutarse en local, es adecuado para repositorios con código propietario que no puede salir de la máquina.
- Generación de consultas SQL: los ejemplos de la model card muestran consultas de agregación sobre ventas, útil para herramientas internas de análisis de datos.
- Prototipado rápido en Apple Silicon: permite probar prompts de generación de código en M1/M2/M3/M4 con un flujo simple de `mlx_lm.generate`.
- Educación y aprendizaje de programación: puede explicar y generar ejemplos de código en inglés y chino para entornos sin conectividad.
- Automatización de tareas de scripting en macOS: integrable en scripts locales que generen fragmentos de código o documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 5,0 GB en disco; se requiere memoria unificada suficiente para cargar los pesos cuantizados a 4 bits más el contexto (no se proporciona cifra oficial de VRAM).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con backend Metal; no está orientado a GPUs NVIDIA/AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (MacBook Air/Pro, Mac mini, Mac Studio).
- Opciones de despliegue: MLX y mlx-lm (`python -m mlx_lm.generate --model Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Yi-Coder-9B-Chat-MLX-4bit (este) | 9B | No disponible | MLX 4-bit | Apache 2.0 | Conversión de Outlier-Ai para Apple Silicon |
| 01-ai/Yi-Coder-9B-Chat | 9B | No disponible | Safetensors (original) | Apache 2.0 | Modelo base sin cuantizar |
| Qwen2.5-Coder-7B-Instruct (MLX 4-bit, Outlier-Ai) | 7B | No disponible | MLX 4-bit | No disponible en esta ficha | Conversión similar de Outlier-Ai |
| DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit, Outlier-Ai) | 7B | No disponible | MLX 4-bit | No disponible en esta ficha | Conversión similar orientada a razonamiento |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta soporte de español.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo base de 9B.
- Riesgo de alucinación en generación de código y explicaciones técnicas, como en cualquier modelo de lenguaje.
- La model card indica que los números de la conversión provienen de experimentos internos y no de pruebas de release del equipo Outlier.
- El modelo no está incluido en la aplicación Outlier; es una conversión publicada aparte.
- La longitud de contexto no está documentada, lo que limita la planificación de casos de uso con ventanas largas.
- Restricción de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA sin reconversión.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y los avisos correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Yi-Coder-9B-Chat-MLX-4bit
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-9B-Chat
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen2.5-Coder-7B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
