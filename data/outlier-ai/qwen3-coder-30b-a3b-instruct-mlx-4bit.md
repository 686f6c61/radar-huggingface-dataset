# Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit

## Resumen

Qwen3-Coder-30B-A3B-Instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por Outlier-Ai para ejecución local sobre Apple Silicon (chips M1 a M4). El modelo original es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba), orientado a generación de código, completado de código, razonamiento agéntico y uso de herramientas (function calling).

La conversión no introduce cambios en los pesos ni en la licencia: solo modifica el formato en disco (safetensors en MLX 4-bit con group size 64 y cuantización simétrica) y añade el `chat_template.jinja` y el tokenizador. Se distribuye bajo licencia Apache 2.0 y está pensada para despliegues sin nube sobre macOS, con soporte de 15 idiomas y un tamaño de repositorio de 17,2 GB.

Su relevancia radica en que permite ejecutar un modelo MoE especializado en código y agentes en hardware de consumo Apple (MacBook, Mac mini, Mac Studio), manteniendo la compatibilidad con `mlx-lm` 0.31.x y ofreciendo privacidad y ejecución offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64, simetrica) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de la familia Qwen3-Coder, con aproximadamente 30B parámetros totales y 3B activos por token (según la nomenclatura del propio modelo). La arquitectura MoE permite un coste computacional por token cercano al de un modelo denso de 3B, lo que facilita su ejecución en hardware local. La conversión de Outlier-Ai mantiene exactamente los pesos originales y solo aplica cuantización MLX 4-bit simétrica con group size 64, mediante `mlx-lm` 0.31.x.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas de decodificación (decodificación especulativa, attention linear, etc.) en la model card de esta conversión.

## Capacidades

- Generación de texto y conversación multi-turno orientada a código.
- Generación y completado de código (code-generation, code-completion).
- Razonamiento y resolución de problemas de programación (Python, SQL, refactorización, depuración).
- Soporte de tool calling y function calling (etiquetas `tool-use`, `function-calling`).
- Capacidades agénticas y razonamiento multi-paso (etiqueta `agentic`).
- Capacidades multilingües en 15 idiomas, incluyendo español, inglés, chino, francés, alemán, entre otros.
- Ejecución local offline sobre Apple Silicon (sin nube), con privacidad de datos.
- Modo instruct/chat con plantilla de conversación (`chat_template.jinja`).

## Casos de uso

- Asistente de programación local en macOS: el modelo puede integrarse en editores y terminales mediante `mlx-lm` para autocompletar código, generar funciones y refactorizar sin enviar datos a la nube, aprovechando la cuantización 4-bit para caber en memoria unificada de Mac.
- Atención al cliente técnica automatizada: la capacidad de conversación multi-turno y tool calling permite gestionar consultas sobre APIs o documentación, invocando funciones para consultar sistemas internos.
- Generación de consultas SQL y análisis de datos: a partir de descripciones en lenguaje natural, el modelo produce consultas SQL (como se muestra en los ejemplos de la model card), útil en herramientas internas de BI.
- Pipelines de CI/CD con agentes de código: el soporte agéntico y de function calling permite construir agentes que revisan PRs, sugieren parches o ejecutan comprobaciones multi-paso en entornos controlados.
- Depuración y refactorización asistida: el modelo puede analizar fragmentos de código, señalar bugs y proponer refactorizaciones para mejorar legibilidad, como ilustra el ejemplo "Debug refactor" de la model card.
- Despliegue privado en entornos regulados: al ejecutarse offline en Apple Silicon, es adecuado para organizaciones que requieren que el código y los datos no salgan del dispositivo (etiquetas `no-cloud`, `private`, `on-device`).
- Prototipado educativo e investigación: investigadores pueden ejecutar un MoE de 30B en un MacBook o Mac Studio para experimentos de agentes y evaluación de código sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `humaneval` y que los números internos de Outlier provienen de experimentos propios, pero no se incluyen tablas de resultados en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,2 GB en disco en formato MLX 4-bit; se recomienda al menos ~20 GB de memoria unificada disponible para cargar el modelo y dejar margen para el contexto y el sistema operativo.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (etiquetas `m1`, `m2`, `m3`, `m4`), con especial idoneidad para configuraciones de 24 GB o superiores (MacBook Pro, Mac mini, Mac Studio).
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no está pensado para GPUs NVIDIA/AMD (formato MLX específico de Apple).
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` o API Python `mlx_lm.load`/`generate`), y la aplicación Outlier para macOS/Windows.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-MLX-4bit (este) | 30B totales / 3B activos (segun nombre) | no disponible | MLX 4-bit safetensors | apache-2.0 | Hugging Face, ejecución local Apple Silicon |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (base) | 30B totales / 3B activos (segun nombre) | no disponible | safetensors (formato original) | apache-2.0 | Hugging Face |
| Outlier-Core-27B-MLX-4bit | 27B (segun nombre) | no disponible | MLX 4-bit safetensors | no disponible | Hugging Face (conversión Outlier) |
| Outlier-Quick-26B-MLX-4bit | 26B (segun nombre) | no disponible | MLX 4-bit safetensors | no disponible | Hugging Face (conversión Outlier) |

La comparativa se limita a modelos de la misma familia o del mismo autor de conversiones, ya que no se dispone de datos de benchmarks ni de contexto para contrastar con alternativas como otros modelos de código de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo de código entrenado con datos web, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinación: como todo modelo generativo, puede producir código incorrecto o APIs inexistentes; se recomienda validación en producción.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en la información; aunque se listan 15 idiomas, el modelo está claramente optimizado para código y para inglés/chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar la model card del modelo base para el texto canónico de la licencia y posibles restricciones adicionales.
- Caveats para producción: la conversión es una cuantización 4-bit, lo que puede degradar ligeramente la precisión respecto al modelo original; además, está restringida a Apple Silicon (MLX) y no es portable a GPUs NVIDIA sin reconversión.
- La model card advierte de que los números internos de Outlier no son tests de release; la conversión no se distribuye en la app Outlier.
- El recuento de parámetros no está verificado en el repositorio; los valores 30B/3B provienen del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Aplicación Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Otras conversiones de Outlier: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit, https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit, https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit, https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit, https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
