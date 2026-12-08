# Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-32B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen2.5-Coder-32B-Instruct, publicada por Outlier-Ai para su ejecucion en Apple Silicon. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 32.763.876.352 parametros especializado en generacion de codigo, completado de codigo y razonamiento conversacional, con una ventana de contexto nativa de 131.072 tokens.

El interes de esta publicacion concreta no esta en el modelo base, sino en el formato: pesos en safetensors MLX 4-bit con group size 64 y cuantizacion simetrica, compatibles con `mlx-lm` 0.31.x, lo que permite cargar un modelo de 32B en Macs con memoria unificada mediante Metal. El repositorio ocupa 18,4 GB, lo que lo hace viable en equipos con 32 GB o mas de memoria unificada, algo impensable con los pesos en bf16 (unos 65 GB).

La licencia Apache 2.0 se hereda del modelo base, de modo que el uso comercial esta permitido sin restricciones adicionales. La model card aclara que esta conversion no se distribuye dentro de la aplicacion Outlier, sino que es un experimento interno publicado para la comunidad; los datos de rendimiento del autor no forman parte de las pruebas oficiales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), con atencion por causal |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-Coder-32B-Instruct) |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit), shards multiples; incluye config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 32B parametros, entrenado por el equipo Qwen de Alibaba. La model card de esta conversion no detalla el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card oficial de Qwen2.5-Coder-32B-Instruct. Lo que si se indica es que el proceso de cuantizacion se limita a cambiar el formato en disco: pesos originales, licencia original, plantilla de chat y tokenizer, sin reentrenamiento ni destilacion.

La innovacion tecnica de esta ficha es el pipeline de cuantizacion MLX: pesos safetensors en 4 bits con group size 64 y cuantizacion simetrica, cargables directamente con `mlx-lm` 0.31.x. Esto permite ejecutar inferencia sobre Metal en chips Apple M-series, con el modelo completo residente en memoria unificada y sin necesidad de GPU dedicada. La cuantizacion a 4 bits reduce el peso en disco de aproximadamente 65 GB en bf16 a 18,4 GB, a costa de una perdida de precision que el autor no cuantifica en la model card.

## Capacidades

- Generacion de codigo en multiples lenguajes, incluyendo Python, SQL y otros, segun los ejemplos de la model card (comprobacion de primos, joins SQL, refactorizacion).
- Completado de codigo y generacion de codigo en contexto de chat (tags: code-completion, code-generation).
- Razonamiento conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Soporte de function calling y tool use (tags: function-calling, tool-use).
- Capacidades multilingues: 15 idiomas declarados en la model card (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Inferencia local y offline en Apple Silicon (tags: on-device, offline, no-cloud, private), sin API keys ni limites de uso.
- No se declara soporte de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac: cargar el modelo con `mlx-lm` o con la app Outlier y usarlo como copiloto de codigo sin enviar el codigo fuente a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Completado de codigo en el editor: el modelo puede generar funciones completas con docstrings y tests de casos limite, como muestra el ejemplo "Python prime check" de la model card.
- Generacion de consultas SQL: traducir preguntas en lenguaje natural a SQL analitico (por ejemplo, top 10 de usuarios por valor de compra en 90 dias), util para equipos de datos que trabajan en local.
- Refactorizacion y depuracion: el ejemplo "Debug refactor" de la model card muestra el uso para reescribir codigo por legibilidad y detectar bugs, integrable en revisiones manuales o scripts de pre-commit.
- Tool calling en agentes locales: al soportar function calling, puede integrarse en pipelines de agentes que ejecuten herramientas locales (shell, APIs internas) sin salida a Internet.
- Prototipado offline en portatiles: con 18,4 GB de pesos, un MacBook Pro con 32 GB o mas de memoria unificada puede ejecutar el modelo sin conexion, util en entornos sin red o con politicas de datos estrictas.
- Traduccion y documentacion tecnica multilingue: los 15 idiomas declarados permiten generar documentacion o comentarios de codigo en varios idiomas desde una sola instancia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una pagina externa de benchmarks del autor (outlier.host/benchmarks) y aclara que las cifras son de experimentos internos, no de las pruebas de release del modelo. No se incluyen numeros de MMLU, HumanEval, GSM8K ni de throughput (tok/s) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 18,4 GB; se recomienda un minimo de 24 GB de memoria unificada y, para contexto largo o uso comodo, 32 GB o mas.
- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4), macOS arm64, con backend Metal; no es compatible con CUDA ni con GPUs NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; este formato MLX no se ejecuta en ellas. Para esas GPUs habria que usar los pesos originales en bf16 o una cuantizacion GGUF/AWQ.
- Cabe en consumer hardware Apple: si, en MacBook Pro, Mac Studio y Mac mini con 32 GB o mas de memoria unificada; en equipos de 16 GB no es recomendable.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `mlx_lm.generate` o API Python `mlx_lm.load`), la app Outlier para macOS, y cualquier frontend compatible con MLX que acepte conversiones de la comunidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit | 32,76B | 131.072 | MLX 4-bit safetensors | apache-2.0 | Hugging Face (361 descargas) |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,76B | 131.072 | safetensors bf16 | apache-2.0 | Hugging Face (oficial) |
| Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit | 14B (aprox.) | no disponible en esta ficha | MLX 4-bit safetensors | apache-2.0 | Hugging Face (816 descargas) |
| Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit | 7B (aprox.) | no disponible en esta ficha | MLX 4-bit safetensors | apache-2.0 | Hugging Face (1.450 descargas) |

La comparativa relevante es frente al modelo base en bf16 (misma calidad teorica, pero 65 GB y no ejecutable en Macs de gama alta) y frente a las versiones 14B y 7B del mismo autor, que sacrifican capacidad por menor huella de memoria y mayor velocidad de inferencia en equipos mas modestos.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base en bf16; el autor no publica metricas de degradacion, por lo que la calidad real en tareas de codigo debe validarse en el caso de uso concreto.
- El modelo hereda los sesgos del dataset de entrenamiento original de Qwen2.5-Coder, no documentados en esta model card.
- Riesgo de alucinacion en APIs, librerias y funciones inexistentes, habitual en modelos de codigo; conviene verificar el codigo generado antes de llevarlo a produccion.
- Aunque se declaran 15 idiomas, el soporte real puede ser desigual; el castellano esta listado, pero no se aportan evaluaciones por idioma.
- La ventana de 131.072 tokens es la del modelo base; el consumo de memoria crece con el contexto y puede agotar la memoria unificada en equipos de 32 GB con contextos muy largos.
- Restriccion de plataforma: solo Apple Silicon con MLX; no es desplegable en servidores Linux con GPU NVIDIA sin reconvertir el formato.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card oficial del modelo base para cualquier restriccion adicional.
- La model card indica que esta conversion no se distribuye en la app Outlier y que las cifras del autor son de experimentos internos, no de pruebas de release.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Conversion 14B del mismo autor: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Conversion 7B del mismo autor: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- App Outlier para macOS: https://outlier.host/
- Benchmarks del autor: https://outlier.host/benchmarks
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
