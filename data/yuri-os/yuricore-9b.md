# Yuri-OS/YuriCore-9B

## Resumen

YuriCore-9B es un ajuste fino (SFT) de 9.410 millones de parámetros desarrollado por Yuri-OS sobre el checkpoint `petruhonk/Qwen3.8-9B-Distill-uncensored-heretic`, que a su vez emplea la arquitectura Qwen3.5-9B híbrida Gated-DeltaNet más atención completa. El modelo está orientado a un runtime de acompañante conversacional (YuriOS): combina roleplay en personaje con razonamiento estructurado mediante etiquetas think, uso de herramientas en línea con formato `[[tool ...]]` y tareas de fondo en segundo plano (reflexión, actualización de memoria, salidas JSON utilitarias).

La relevancia del modelo reside en su enfoque explícito hacia la honestidad de resultados: el conjunto de datos se filtró para evitar que el modelo fabrique acciones completadas, resultados de búsqueda inventados o imágenes entregadas cuando una herramienta falló, fue denegada o sigue pendiente. Esto lo diferencia de otros ajustes de roleplay que tienden a alucinar el éxito de las llamadas a herramientas.

El entrenamiento se realizó con rsLoRA en BF16 (r=32, alpha=32) fusionado en los pesos, sobre 20.206 ejemplos de entrenamiento y 407 de validación en inglés, con una longitud de contexto de 16.384 tokens. La licencia es Apache 2.0, heredada de la línea Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B híbrida Gated-DeltaNet + atención completa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenamiento) |
| Tipos de cuantizacion | BF16 (pesos originales), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado Yuri-OS/YuriCore-9B-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-9B, que combina capas de atención completa con capas Gated-DeltaNet (un mecanismo de estado recurrente lineal), lo que permite manejar contextos largos con menor coste computacional que un transformer denso equivalente. El ajuste se aplicó mediante rsLoRA en BF16 con r=32 y alpha=32 sobre todos los módulos de atención, proyecciones Gated-DeltaNet (`in_proj_qkv/z/a/b`, `out_proj`) y proyecciones MLP: 248 módulos en total, fusionados posteriormente en los pesos BF16.

El entrenamiento consistió en una época con lr=1e-4 y batch efectivo de 16, con enmascaramiento de pérdida únicamente sobre el turno final del asistente (etiquetas think más respuesta). La mezcla de datos combina datasets de roleplay curados (CoSER, PIPPA filtrado, arquetipos de personaje), datos de function calling y abstención (ToolACE, When2Call, tareas estilo Hermes) y episodios multiturno de herramientas y bucles de fondo de YuriOS, con filtros automáticos para exactitud de fecha/hora, fuga de instrucciones y resultados de herramientas alucinados.

## Capacidades

- Generación de texto conversacional en personaje con voz narrativa consistente y continuidad de rol.
- Razonamiento estructurado previo a la respuesta mediante etiquetas think.
- Formato de acciones físicas con asteriscos (compatible con TTS) en lugar de narración entre corchetes.
- Uso de herramientas en línea con formato `[[tool ...]]` y cadenas de herramientas de varios pasos.
- Abstención limpia cuando una herramienta no es necesaria, es ambigua o no está disponible.
- Honestidad de resultados: evita fabricar acciones completadas, búsquedas inventadas o imágenes entregadas cuando la herramienta falló o está pendiente.
- Tareas de fondo estructuradas: reflexión/sueño, trabajo por objetivos, actualización de memoria y salidas JSON utilitarias.
- Contexto largo de hasta 16.384 tokens para prompts de sistema completos de acompañante.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Acompañante conversacional de largo recorrido: el modelo mantiene voz de personaje y continuidad narrativa en conversaciones multiturno gracias a su ventana de 16.384 tokens y a los datos de roleplay curados (CoSER, PIPPA).
- Agente con herramientas en un runtime de asistente: las llamadas `[[tool ...]]` y las cadenas multi-paso permiten integrar búsqueda, calendario o utilidades externas con abstención cuando la herramienta no aplica.
- Sistemas de memoria persistente: los bucles de fondo entrenados (actualización de memoria, reflexión) permiten generar resúmenes y entradas de memoria en JSON de forma periódica sin intervención del usuario.
- Atención al cliente con tono definido: el modelo puede mantener un registro conversacional cálido y coherente con la persona configurada, con contexto suficiente para historiales largos.
- Generación de contenido narrativo y diálogo para videojuegos o ficción interactiva: el formato de acciones con asteriscos y la preservación de arquetipos facilitan la integración en motores de diálogo.
- Tareas programadas de agente (goal work): el modelo puede ejecutar trabajo por objetivos en segundo plano y producir salidas JSON utilitarias verificables.
- Moderación de coherencia en pipelines de agentes: la honestidad de resultados entrenada reduce el riesgo de que el modelo afirme haber completado acciones que en realidad fallaron.

## Benchmarks y rendimiento

Evaluación interna del autor sobre suites propias, ejecutada con builds GGUF en llama.cpp / LM Studio:

| Suite | Q8_0 | Q4_K_M |
|---|---|---|
| Herramientas y abstención (`cases_v5c`, 252 evaluados) | 87% (218/252) | no disponible |
| Suite ciega de herramientas (21 casos) | 95% (20/21) | 90% (19/21) |
| Suite de resultados con outcome (68 casos) | 84% (57/68) | 74% (50/68) |
| Bucles de fondo (45 casos) | 93% (42/45) | 87% (39/45) |
| Juicio de roleplay (12 sesiones, 0–100) | 91,8 | no disponible |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más.
- VRAM estimada en GGUF Q8_0: en torno a 10 GB de pesos; cabe en GPUs consumer de 12–16 GB.
- VRAM estimada en GGUF Q4_K_M: en torno a 5,5–6 GB de pesos; cabe en GPUs de 8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090, 4080 y 4070 Ti para Q8_0; RTX 3060 12 GB o superiores para Q4_K_M.
- Despliegue: transformers >= 5 para safetensors; llama.cpp, LM Studio u Ollama para los GGUF; vLLM y TGI no están confirmados para esta arquitectura híbrida en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuriCore-9B | 9,41 B | 16.384 | Roleplay + tool use + bucles de fondo | Apache 2.0 | HF (safetensors y GGUF) |
| petruhonk/Qwen3.8-9B-Distill-uncensored-heretic (base) | ~9 B | no disponible | Distill sin censura | no disponible | HF |
| Qwen3.5-9B (linaje) | ~9 B | no disponible | Modelo generalista | Apache 2.0 | HF |

La comparación con alternativas de roleplay con tool calling de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El modelo base es un distill "uncensored-heretic", por lo que puede producir contenido sensible o inapropiado sin los filtros de alineamiento habituales; requiere moderación externa en producción.
- Riesgo de alucinación persistente pese a los filtros de honestidad de resultados: las suites internas reportan entre un 5% y un 26% de fallos según la tarea, con degradación notable en Q4_K_M (74% en la suite de outcomes frente a 84% en Q8_0).
- Los benchmarks son internos del autor, sobre suites propietarias y con tamaños de muestra pequeños (21 a 252 casos); no son comparables con evaluaciones estándar.
- El formato de herramientas `[[tool ...]]` y las etiquetas think son específicos del runtime YuriOS; su integración en otros frameworks requiere adaptación del parser.
- La arquitectura híbrida Gated-DeltaNet exige transformers >= 5; el soporte en vLLM, TGI y otras pilas de inferencia no está confirmado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del checkpoint base y de los datasets de entrenamiento (CoSER, PIPPA, ToolACE, When2Call) para uso comercial.
- El modelo tiene 219 descargas y 0 likes en el momento de la ficha: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuri-OS/YuriCore-9B
- GGUF: https://huggingface.co/Yuri-OS/YuriCore-9B-GGUF
- Modelo base: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic
