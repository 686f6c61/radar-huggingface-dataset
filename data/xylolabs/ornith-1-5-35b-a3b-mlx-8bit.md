# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como qwen3_5_moe, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos MoE de gran tamaño con coste de inferencia reducido.

La relevancia de esta ficha radica en que ofrece una alternativa lista para usar en equipos Mac con memoria unificada de 64 GB o superior, manteniendo una fidelidad alta respecto al modelo de referencia en BF16: la model card reporta una divergencia KL media de 0,022 en WikiText-2 y una concordancia top-1 del 93,62 %. El repositorio ocupa 36,8 GB, lo que permite cargar el modelo completo en memoria unificada sin necesidad de GPU dedicada.

La licencia MIT del modelo base facilita su uso comercial y su integración en flujos de trabajo de desarrollo, aunque la información publicada sobre el modelo original es limitada y no se detallan los datos de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia qwen3_5_moe |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits MLX (existen variantes de 6, 4 y 3 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base ornith-ai/Ornith-1.5-35B-A3B utiliza una arquitectura de mezcla de expertos de la familia qwen3_5_moe, con 35B parámetros totales y aproximadamente 3B activos por token. Esta configuración permite obtener la capacidad de un modelo de 35B con un coste computacional por token comparable al de un modelo denso de 3B, lo que explica su viabilidad en memoria unificada de Apple Silicon.

La cuantización publicada por Xylolabs aplica 8 bits al modelo base (commit 10fbf86f) mediante el ecosistema MLX. La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de la propia arquitectura MoE. La cuantización se acompaña de una evaluación de fidelidad frente a la referencia BF16 en WikiText-2, conversación y prosa reservada, con métricas de divergencia KL y concordancia top-1.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation, conversational).
- Razonamiento y generación de código: capacidad esperable por su arquitectura MoE de 35B, aunque no se documenta explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante mlx-lm, con cuantización de 8 bits que reduce el uso de memoria a 36,8 GB.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens en equipos con 64 GB de memoria unificada, sin depender de servicios en la nube ni de GPU dedicadas.
- Generación de código en estaciones de trabajo Apple: con 35B parámetros totales y 3B activos, es adecuado para autocompletado y generación de código en entornos de desarrollo locales, manteniendo una fidelidad top-1 del 93,62 % respecto al modelo BF16.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer información y responder preguntas sobre documentos extensos en local, útil para flujos de trabajo con datos sensibles que no deben salir del equipo.
- Prototipado de aplicaciones de IA en macOS: mediante mlx-lm se puede integrar el modelo en scripts y aplicaciones Swift o Python para pruebas de concepto, aprovechando la licencia MIT para uso comercial.
- Evaluación de cuantizaciones: el repositorio incluye métricas de fidelidad frente a BF16, lo que lo convierte en un caso de estudio para comparar el impacto de la cuantización de 8 bits frente a las variantes de 6, 4 y 3 bits del mismo autor.
- Despliegue en Mac Studio con 128 GB o 256 GB: permite servir el modelo con contexto completo de 32K en entornos de investigación o desarrollo con múltiples usuarios concurrentes, aunque no se documenta el throughput.
- Investigación sobre modelos MoE en hardware de consumo: sirve para estudiar el comportamiento de arquitecturas qwen3_5_moe cuantizadas en memoria unificada, comparando divergencia KL y concordancia top-1 entre niveles de cuantización.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar como MMLU o HumanEval:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 36,828 | 0,022047 | 93,62 % | 0,013537 | 95,94 % | 0,016231 | 94,55 % | 7/7 |
| MLX 6-bit | 28,169 | 0,026272 | 92,89 % | 0,018060 | 95,30 % | 0,020137 | 93,98 % | 7/7 |
| MLX 4-bit | 21,393 | 0,045724 | 90,73 % | 0,035178 | 93,41 % | 0,043632 | 91,73 % | 7/7 |
| MLX 3-bit | 16,696 | 0,108708 | 86,13 % | 0,082174 | 89,66 % | 0,114123 | 86,49 % | 38/40 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 36,8 GB para los pesos en 8 bits; se recomienda al menos 64 GB de memoria unificada para cargar el modelo con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (MacBook Pro, Mac Studio, Mac Studio Ultra según la model card).
- Compatibilidad con GPU de consumo: no está pensado para GPU NVIDIA o AMD; el formato MLX requiere Apple Silicon. No se documenta compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con guía de ejecución en modelzoo.xylolabs.com.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Alternativas de menor memoria: las variantes de 6 bits (28,2 GB), 4 bits (21,4 GB) y 3 bits (16,7 GB) del mismo autor permiten ejecución en equipos con menos memoria unificada, a costa de mayor divergencia KL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad / rendimiento |
|---|---|---|---|---|---|
| Xylolabs Ornith-1.5-35B-A3B MLX 8-bit | 35B totales, ~3B activos | 32K | MLX safetensors | MIT | KL 0,022 en WikiText-2; top-1 93,62 % |
| Xylolabs Ornith-1.5-35B-A3B MLX 4-bit | 35B totales, ~3B activos | 32K | MLX safetensors | MIT | KL 0,046; top-1 90,73 %; 21,4 GB |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Safetensors BF16 | MIT | Referencia BF16 |
| Modelos MoE comparables de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores; la comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de texto, es esperable un riesgo estándar que debe mitigarse en producción.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 32K tokens; los idiomas soportados no están declarados.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; no obstante, conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-35B-A3B, que también figura como MIT en los metadatos.
- Caveat de cuantización: la cuantización de 8 bits introduce una divergencia KL de 0,022 frente a BF16; para tareas sensibles a la precisión numérica, conviene validar el comportamiento en el dominio concreto.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; no es directamente portable a GPU NVIDIA/AMD ni a servidores x86 sin reconversión.
- Recuento de parámetros no verificado: el tamaño de 35B y los 3B activos provienen del nombre del modelo y no han sido verificados; no deben inferirse requisitos de VRAM a partir de ellos sin medir el repositorio (36,8 GB).
- Documentación escasa: no hay información sobre datos de entrenamiento, idiomas, tool calling ni benchmarks de tareas, lo que limita la evaluación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
