# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B es una versión editada del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el ingeniero Jeremy "ShoeMoney" Schoemaker. La edición aplica ablación direccional mediante una bifurcación de la herramienta Heretic para eliminar el comportamiento de rechazo reflexivo (refusals) del modelo base, conservando la cabeza de predicción multi-token (MTP) nativa. Se distribuye en formato MLX cuantizado a 8 bits, optimizado para Apple Silicon.

Arquitectura Mixture-of-Experts (MoE) con aproximadamente 35B parámetros en el backbone lingüístico, unos 3B activos por token, 256 expertos enrutados en cada una de las 40 capas, además de una tabla n-grama de unos 20B parámetros y una cabeza MTP para decodificación especulativa. El repositorio ocupa 62,1 GB y los safetensors suman 56.823.261.843 parámetros reales.

Es relevante para desarrolladores que necesitan un modelo de gran tamaño ejecutable en hardware Apple con comportamiento sin rechazos, orientado a generación creativa sin restricciones y a investigación sobre edición de pesos. La licencia es Apache 2.0, aunque el contenido está marcado como no apto para todas las audiencias por su naturaleza NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con 256 expertos enrutados por capa en 40 capas, más tabla n-grama y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B en el backbone lingüístico |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (oMLX v0.8.5 oQ8e, imatrix-calibrated); también disponibles 3-bit, 4-bit, 6-bit, 4-bit + n-grama 8-bit, GGUF y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y BF16 en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados en cada una de las 40 capas y aproximadamente 3B parámetros activos por token sobre un backbone de ~35B. Incluye una tabla n-grama de unos 20B parámetros y una cabeza de predicción multi-token (MTP) nativa que actúa como draft head para decodificación especulativa, acelerando la generación.

El proceso de edición aplica ablación direccional mediante una bifurcación de Heretic (repositorio shoemoney/heretic, rama feat/qwen4-moe-official). Se identifica la dirección interna que determina el rechazo y se elimina de todas las capas directamente en los pesos, con ajuste posterior para preservar el resto del comportamiento. La cuantización 8-bit usa oMLX v0.8.5 con esquema oQ8e calibrado por imatrix, manteniendo la cabeza MTP. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre las fases de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y generación de código (heredados del modelo base Qwen4).
- Comportamiento sin rechazos reflexivos: no activa negativas ante peticiones que el modelo base rechazaría.
- Contenido NSFW y creativo sin restricciones de seguridad incorporadas.
- Decodificación especulativa mediante cabeza MTP nativa para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking y visión: no disponible en la información proporcionada.

## Casos de uso

- Generación creativa sin restricciones: escritura de ficción, guiones y narrativa adulta donde el modelo base activaría rechazos; la ablación elimina esa capa de negativa manteniendo la coherencia del backbone MoE.
- Investigación sobre edición de pesos: estudio reproducible de ablación direccional y su impacto en el comportamiento, con método documentado y hashes SHA-256 verificables.
- Evaluación comparativa de refusals: medición de tasas de rechazo y puntuación KL entre el modelo editado y el base, usando la metodología de Heretic.
- Desarrollo local en Apple Silicon: prototipado de aplicaciones de texto con MLX 8-bit en equipos con memoria unificada suficiente, aprovechando la decodificación especulativa MTP.
- Fine-tuning posterior: punto de partida sin alineación de seguridad para experimentos de ajuste con datasets propios, sobre licencia Apache 2.0.
- Generación de diálogo para personajes: conversaciones multi-turno con personalidad definida donde se requiere ausencia de negativas automáticas.
- Pruebas de robustez y red teaming: análisis de comportamientos del modelo sin salvaguardas para documentar riesgos en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para 8-bit: el repositorio ocupa 62,1 GB, por lo que se requiere al menos ~64 GB de memoria unificada para cargar los pesos completos.
- Hardware objetivo: Apple Silicon (MLX); se recomienda Mac Studio con M2 Ultra o M3 Ultra de 64 GB o más, o MacBook Pro con M4 Max de 64-128 GB.
- No cabe en GPUs de consumo con 24 GB (RTX 4090); para esas GPUs habría que usar las variantes 3-bit o 4-bit, o el formato GGUF.
- Despliegue: MLX (librería mlx), con variantes GGUF para llama.cpp/Ollama y BF16 para vLLM/TGI en hardware con suficiente memoria.
- Latencia y throughput: no disponibles; la cabeza MTP nativa está diseñada para acelerar la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 8-bit | 56,8B (total safetensors) | ~3B | no disponible | Apache 2.0 | MLX safetensors |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone | ~3B | no disponible | Apache 2.0 | safetensors |
| Variantes ShoeMoney 3-bit / 4-bit / 6-bit | mismas | ~3B | no disponible | Apache 2.0 | MLX |
| Variante ShoeMoney GGUF | mismas | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: la ablación elimina el comportamiento de rechazo, por lo que no hay red de seguridad ante peticiones dañinas.
- Contenido NSFW: el repositorio está marcado como no apto para todas las audiencias; no es adecuado para entornos públicos o menores.
- Riesgo de alucinación: no se proporcionan métricas de fidelidad; el modelo base puede generar información falsa.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Longitud de contexto no documentada: limita la planificación de aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto.
- Distribución MLX: requiere hardware Apple Silicon; no es portable directamente a CUDA sin convertir a otro formato.
- Verificar hashes SHA-256 antes de ejecutar copias no descargadas del repositorio oficial.
- El autor advierte explícitamente sobre el uso responsable del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 4-bit + n-grama 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Heretic (fork del autor): https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
- LinkedIn: https://www.linkedin.com/in/shoemoney
- X: https://x.com/shoemoney
