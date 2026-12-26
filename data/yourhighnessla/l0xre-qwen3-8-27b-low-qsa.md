# YourHighnessLA/L0xRE-Qwen3.8-27B-Low-QSA

## Resumen
L0xRE-Qwen3.8-27B-Low-QSA es una cuantización en formato GGUF de un modelo Qwen3.8 de 27B, publicada por el usuario YourHighnessLA dentro del proyecto L0xRE-NEXT (v0.2.0 RC1). El artefacto principal ocupa 11.553.493.024 bytes (~11,55 GB en disco) y se presenta como un "12 GB-tier dense QSA quant", pensado para encajar en tarjetas gráficas de 12 GB de VRAM. Incluye además un borrador especulativo Qwen3.8-27B-DFlash2 en Q4_K_M y un proyector de visión mmproj en Q8_0 que se carga bajo demanda.

El modelo resuelve el problema de ejecutar un modelo de 27B con contexto muy largo (la model card anuncia 256k de contexto) en hardware de consumo, mediante cuantización QSA y decodificación especulativa con el borrador DFlash2. La relevancia radica en que la ficha aporta cifras medidas: velocidad de prompt de 854,3 / 810,8 t/s (10K/90K) en una RTX 3060 de 12 GB, y decodificación de 61 t/s en ensayo y 107 t/s en código con el runtime L0xRE-NEXT v0.2.2, con un pico de memoria de 11.387 MiB para una entrada de 83.000 tokens.

Los metadatos del Hub indican 6.514.593.296 parámetros en los pesos (una cifra que no coincide con el "27B" del nombre del modelo), un tamaño total de repositorio de 13,3 GB, licencia Apache 2.0 y 1.752 descargas en las primeras horas de vida. No se ofrecen datos de idiomas ni de pipeline.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card, "dense QSA quant"); detalles internos no disponibles |
| Parametros totales | El nombre del modelo indica 27B; los metadatos del Hub del archivo principal indican 6.514.593.296 parámetros. Dato discrepante, no disponible el desglose oficial |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256k context (tag del repositorio y nombre de la serie); las mediciones de la model card llegan a 83.000 y 89.000 tokens |
| Tipos de cuantizacion | QSA (cuantización del cuerpo principal, tier de 12 GB); DFlash2 en Q4_K_M para el borrador especulativo; Q8_0 para el proyector de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (body, borrador DFlash2 y mmproj de visión); SHA256SUMS incluido |

## Arquitectura y entrenamiento
La model card describe el artefacto como una cuantización QSA de un modelo Qwen3.8-27B troncal, empaquetada para un runtime específico (L0xRE-NEXT v0.2.0 RC1 o superior, con recomendación de v0.2.2). El cuerpo y la cabeza del modelo ocupan unos 8,38 GiB en GPU y el archivo total mide 11.553.493.024 bytes. El despliegue se apoya en dos piezas auxiliares: un borrador Qwen3.8-27B-DFlash2-Q4_K_M.gguf de 1.143.006.816 bytes, que se usa para decodificación especulativa con `n_max=7`, y un mmproj-Qwen3.8-27B-Q8_0.gguf de 629.247.008 bytes para visión cargado bajo demanda.

No se publican en la información disponible detalles sobre el pipeline de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se describe la innovación técnica del esquema QSA más allá de su nombre y del tamaño objetivo de 12 GB. La model card sí documenta una incidencia abierta, T325, sobre retención de imágenes recientes en contexto multiturno en Qwen3.8.

## Capacidades
- Generación de texto conversacional en un turno y multiturno (tag `conversational`).
- Razonamiento de largo alcance con ventanas de contexto declaradas de 256k tokens; hay pruebas documentadas con entradas de hasta 83.000 y 89.000 tokens.
- Generación de código: la model card reporta 107 t/s en decodificación con prompts de código frente a 61 t/s en ensayo, con temperatura 0,6.
- Capacidades multimodales de imagen mediante el proyector mmproj Q8_0 cargado bajo demanda.
- Decodificación especulativa con borrador dedicado (DFlash2, `n_max=7`), orientada a reducir latencia en hardware de consumo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente conversacional de contexto largo en estación de trabajo: con 256k tokens declarados y 11.387 MiB de pico para 83.000 tokens en una RTX 3060, permite mantener conversaciones sobre documentación extensa o repositorios completos sin trocear manualmente.
- Análisis de código en local: la decodificación de 107 t/s en código con 5 a 12 semillas es suficiente para autocompletado y revisión interactiva en un equipo de desarrollo con GPU de consumo.
- Atención al cliente automatizada: la ventana de 256k y el rendimiento de prompt de órdenes de 800 t/s (810,8 t/s en 90K) permiten cargar guiones, políticas y transcripciones largas antes de responder.
- Búsqueda y resumen sobre corpus documental: con ingestión a 694 t/s en un prompt de 83.000 tokens, se puede reindexar o resumir documentación interna por lotes en una única GPU.
- Asistente multimodal con imágenes bajo demanda: el proyector mmproj Q8_0 puede cargarse solo cuando la consulta incluye imagen, ahorrando memoria en el resto de peticiones; conviene verificar la incidencia T325 si el flujo implica imágenes recientes en varios turnos.
- Prototipado e investigación con modelos grandes en presupuesto reducido: el empaquetado de 12 GB en GGUF con licencia Apache 2.0 permite iterar y publicar resultados sin depender de GPUs de centro de datos.
- Inferencia de código en entornos con restricciones de memoria: el borrador especulativo y el runtime L0xRE-NEXT ofrecen una alternativa reproducible (checksums SHA256) frente a despliegues basados en llm-server estándar.

## Benchmarks y rendimiento
Rendimiento medido publicado por el autor con el runtime L0xRE-NEXT (RTX 3060 12 GB, 212 W, temperatura 0,6, 5 a 12 semillas):

| Metrica | Valor |
|---|---|
| Velocidad de prompt (10K / 90K, v0.2.0) | 854,3 / 810,8 t/s |
| Prompt de 83.000 tokens (v0.2.2) | 694 t/s (v0.2.1: 693 t/s) |
| Decodificación ensayo (v0.2.2) | 61 t/s (v0.2.1: 50 t/s) |
| Decodificación código (v0.2.2) | 107 t/s (v0.2.1: 96 t/s) |
| Memoria máxima (MiB) | 11.387 |
| Longitud del prompt largo | 89.000 tokens (83.000 tokens en la tabla de resumen) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los valores de la tabla son de rendimiento, no de precisión.

## Requisitos de hardware
- VRAM estimada: el cuerpo y la cabeza ocupan aproximadamente 8,38 GiB en GPU; el pico medido en ejecución real con un prompt de 83.000 tokens es de 11.387 MiB, dentro de una tarjeta de 12 GB.
- GPU verificada: RTX 3060 de 12 GB (mediciones principales, 212 W). La model card menciona también RTX 4090 a 300 W en la metodología de referencia del runtime, aunque no publica cifras específicas para esa GPU en este modelo.
- Cabe en GPU de consumo: sí, al menos en RTX 3060 de 12 GB; se desconoce el comportamiento exacto en GPUs de 8 GB porque el archivo total es de 13,3 GB y el tamaño del cuerpo es de ~8,38 GiB.
- Opciones de despliegue: runtime L0xRE-NEXT v0.2.0 RC1 o superior (recomendado v0.2.2) con Linux. Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible para este empaquetado específico.
- Latencia y throughput: 694 t/s de prompt con 83.000 tokens, 61 t/s en ensayo y 107 t/s en código en RTX 3060 12 GB.
- Requisitos de software: los tres GGUF (cuerpo, DFlash2 y mmproj) más SHA256SUMS; verificar digests antes de ejecutar.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Qwen3.8-27B-Low-QSA | 27B (según nombre); 6.514.593.296 pesos en metadatos | 256k desde tag, pruebas a 89k | 854/810 t/s prompt (10K/90K), 61/107 t/s decode en RTX 3060 | Apache 2.0 | Hugging Face (YourHighnessLA), 1.752 descargas |
| Qwen3.8-27B base | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B-DFlash2-Q4_K_M | Borrador del modelo | No disponible | No disponible | No disponible | Incluido en el mismo repo |
| Alternativas GGUF de 27B de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite ofrecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Discrepancia de tamaño: el nombre del modelo indica 27B pero los metadatos del Hub del archivo principal recogen 6.514.593.296 parámetros. Conviene validar el tamaño real antes de planificar despliegues.
- Incidencia abierta T325: retención de imágenes recientes en contexto multiturno en Qwen3.8; afecta a flujos multimodales conversacionales.
- Dependencia del runtime: la model card exige L0xRE-NEXT v0.2.0 RC1 o superior y recomienda v0.2.2; otras pilas de inferencia (llama.cpp, vLLM, Ollama) no están validadas en la información disponible.
- Rendimiento medido en un solo modelo de GPU (RTX 3060 12 GB) con temperatura 0,6 y 5 a 12 semillas; no hay cifras para GPUs más grandes ni para cuantizaciones alternativas.
- La ventana de 256k proviene del tag del repositorio y no de una especificación exhaustiva; las pruebas documentadas llegan a 89.000 tokens.
- No se ha publicado evaluación de calidad ni de sesgos: riesgo de alucinación no caracterizado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un reempaquetado de un modelo de tercero conviene revisar las condiciones del modelo base antes de producción.
- Existen tres archivos GGUF en el repo sin un mecanismo de actualización documentado; es necesario verificar SHA256SUMS.
- Rango de fechas muy reciente: la ficha tiene menos de dos días de vida y la información puede cambiar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen3.8-27B-Low-QSA
- Runtime L0xRE-NEXT v0.2.2: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.2
- Notas de versión y límites de L0xRE-NEXT v0.2.2: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.2
- Repositorio del runtime: https://github.com/seanyourhighness/L0xRE-Runtime
