# tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8

## Resumen

DeepSeek-V4.1-Flash-1214-DSpine2-b8 es un modelo borrador (draft model) para decodificación especulativa paralela, desarrollado por Tencent como parte del proyecto DSpine y publicado en su segunda iteración (DSpine2). No es un modelo de generación de propósito general: está diseñado para acelerar la inferencia de su modelo objetivo, `DeepSeek-V4.1-Flash-1214`, proponiendo hasta 8 tokens candidatos por paso que el modelo principal verifica en una única pasada.

Su relevancia radica en que combina tres mecanismos técnicos poco habituales en borradores especulativos: lectura in-place de la caché MLA dispersa del modelo objetivo (sin construir una caché KV propia creciente), propagación de expectativas léxicas en el espacio de embeddings del objetivo (Token Spine) y reutilización de los pesos congelados de embeddings y LM head del objetivo. El resultado, según la model card, es una longitud media aceptada de 4,42 tokens ponderada por flujo de trabajo, frente a 3,44 del borrador oficial DSpark a B=5.

El checkpoint pesa 8,3 GB en el repositorio y se distribuye en formato safetensors con cuantización de 8 bits en IEEE FP8, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DeepseekV4DSpine2DraftModel` (3 capas MoE, borrador especulativo paralelo) |
| Parámetros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K tokens (ventana de recuperación de contexto largo del modelo objetivo); configuración de servidor recomendada: 131072 |
| Tipos de cuantización | 8-bit FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 8,3 GB |
| Tamaño de bloque de borrado | B = 8 tokens candidatos (`--speculative-num-draft-tokens 9` en SGLang) |
| Modelo objetivo | `DeepSeek-V4.1-Flash-1214` |
| Pesos compartidos | Embeddings de tokens y LM head del modelo objetivo (congelados) |
| Motor de inferencia soportado | SGLang 1.0.0 con el plugin DSpine |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de tres capas MoE que opera en paralelo sobre el modelo objetivo. En lugar de mantener una caché KV propia que crecería con el contexto, lee directamente la caché de atención MLA dispersa del objetivo (In-Place Sparse MLA Memory) y la combina con una ventana deslizante local compacta, lo que permite conservar la recuperación de contexto largo a 128K tokens sin coste de memoria adicional para el borrador.

Sobre esa base, el mecanismo Token Spine introduce expectativas de token dispersas en el espacio de embeddings nativo del objetivo antes de las etapas superiores de feed-forward MoE, de modo que las posiciones de borrado posteriores puedan condicionarse a elecciones léxicas anteriores dentro de una misma pasada paralela. El módulo Fused Readout reutiliza los embeddings de tokens y el LM head congelados del objetivo para preseleccionar candidatos en paralelo y aplicar un refinamiento de predecesor de un salto, todo dentro de una única CUDA Graph estática.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. La model card tampoco detalla la función de pérdida ni el procedimiento de destilación del borrador.

## Capacidades

- Generación de tokens candidatos en paralelo (B = 8) para decodificación especulativa sobre `DeepSeek-V4.1-Flash-1214`.
- Verificación asistida de hasta 9 tokens por paso en SGLang (`--speculative-num-draft-tokens 9`).
- Recuperación de contexto largo a 128K tokens mediante lectura in-place de la caché MLA dispersa del objetivo.
- Condicionamiento léxico intra-paso gracias al mecanismo Token Spine.
- Cobertura de dominios de texto y multimodal: la evaluación SpecDiag reporta métricas en código y SWE, agentes y estructuras, matemáticas y STEM, RAG y chat, y visión-lenguaje.
- Ejecución dentro de una CUDA Graph estática mediante Fused Readout.
- No es un modelo autónomo: no genera respuestas finales por sí mismo, sino propuestas que valida el modelo objetivo.

## Casos de uso

- Aceleración de servidores de inferencia en producción: sustituir el borrador por defecto de SGLang por DSpine2-b8 sobre `DeepSeek-V4.1-Flash-1214` para elevar la longitud media aceptada de 3,44 a 4,42 tokens ponderados, con incrementos del 24 % al 29 % en texto según la model card.
- Despliegue de agentes con cadenas largas de herramienta y estructuración: el dominio "Agent & Struct." alcanza 4,42 tokens aceptados a B=8, lo que reduce el número de pasos de decodificación en bucles de tool calling y generación de JSON.
- Asistentes de código y SWE en CI/CD: con 4,37 tokens aceptados en "Code & SWE" a B=8, el borrador es adecuado para pipelines que generan parches y pruebas automáticamente sobre ventanas de contexto de hasta 128K.
- Recuperación aumentada y chat de contexto extenso: el dominio "RAG & Chat" obtiene 4,13 tokens aceptados a B=8 gracias a la lectura in-place de la caché MLA dispersa, sin caché KV adicional del borrador.
- Razonamiento matemático y STEM en lote: 3,72 tokens aceptados a B=8 en "Math & STEM", útil en servicios de resolución de problemas con alta concurrencia (`--max-running-requests 32`).
- Modelos de visión y lenguaje: el dominio "Multimodal VL" reporta 4,15 tokens aceptados a B=8, por lo que el borrador sirve para acelerar asistentes con entrada de imagen sobre el mismo objetivo.
- Evaluación y diagnóstico de decodificación especulativa: el conjunto SpecDiag y las métricas por slot (82,3 % de aceptación condicional en el slot 8) permiten comparar borradores bajo condiciones fijas (T = 0,6, top_p = 0,95, top_k = 20).

## Benchmarks y rendimiento

La model card publica resultados en SpecDiag sobre `DeepSeek-V4.1-Flash-1214` con T = 0,6, top_p = 0,95, top_k = 20. Los valores son longitud media aceptada (tokens aceptados por paso de decodificación); B indica tokens borrador propuestos por paso, excluyendo el ancla.

| Borrador | B | Code & SWE | Agent & Struct. | Math & STEM | RAG & Chat | Multimodal VL | Balanced | Weighted |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Official DSpark | 5 | 3,64 | 3,51 | 3,05 | 3,22 | 3,49 | 3,33 | 3,44 |
| DSpine2 | 5 | 3,85 | 3,89 | 3,41 | 3,69 | 3,71 | 3,69 | 3,88 |
| DSpine2 | 8 | 4,37 | 4,42 | 3,72 | 4,13 | 4,15 | 4,13 | 4,42 |

Datos adicionales reportados: 82,3 % de aceptación condicional en el slot 8; superioridad sobre DSpark en todos los dominios de texto y multimodal de SpecDiag a B = 5 equiparado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza del modelo: es un borrador, no un generador autónomo.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible de forma verificable. El repositorio ocupa 8,3 GB en FP8 y el recuento de parámetros no está verificado; no debe inferirse la VRAM a partir de esos datos.
- Configuración de referencia en la model card: `--tp-size 8` y `--ep-size 8` con `--mem-fraction-static 0.85`, lo que implica un despliegue multi-GPU de 8 aceleradores para el modelo objetivo junto al borrador.
- GPU recomendadas: no disponibles en la información proporcionada. El despliegue de referencia requiere paralelismo tensorial y de expertos de grado 8, propio de nodos con A100, H100 o aceleradores equivalentes.
- GPU de consumo: no confirmado. El peso del repositorio (8,3 GB) es reducido, pero la lectura in-place de la caché MLA del objetivo y el uso de CUDA Graphs estáticas están diseñados para el servidor SGLang, no para inferencia en GPU de consumo individual.
- Opciones de despliegue: exclusivamente SGLang 1.0.0 con el plugin `DSpine` (`python -m pip install -e .` desde `github.com/Tencent/DSpine`). El campo `inference: false` de la model card indica que no hay pipeline estándar de Transformers; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de arranque indicados: `--speculative-algorithm DSPINE`, `--context-length 131072`, `--max-running-requests 32`, `--cuda-graph-max-bs-decode 32`, `--trust-remote-code`.
- Latencia y throughput: no se publican valores absolutos de latencia o tokens por segundo; el único indicador de rendimiento son las longitudes medias aceptadas de la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | B | Longitud media aceptada (Weighted, SpecDiag) | Licencia | Disponibilidad |
|---|---|:---:|:---:|---|---|
| Official DSpark | Borrador especulativo oficial de DeepSeek-V4.1-Flash-1214 | 5 | 3,44 | no disponible | referenciado en la model card como línea base oficial |
| DSpine2 (este modelo) | Borrador especulativo paralelo, 3 capas MoE | 5 | 3,88 | Apache 2.0 | Hugging Face, repo `tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8` |
| DSpine2 (este modelo) | Borrador especulativo paralelo, 3 capas MoE | 8 | 4,42 | Apache 2.0 | Hugging Face, repo `tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8` |

No se dispone de datos de otros borradores comparables (por ejemplo, borradores EAGLE o Medusa aplicados al mismo objetivo) en la información proporcionada; por tanto, la comparativa frente a alternativas de la misma categoría queda en "no disponible" más allá de la línea base DSpark.

## Limitaciones y advertencias

- Dependencia estricta del modelo objetivo: el borrador solo funciona con `DeepSeek-V4.1-Flash-1214`; no es utilizable con otros modelos ni como generador autónomo, a pesar de figurar con `pipeline_tag: text-generation`.
- Requiere la implementación modificada de SGLang 1.0.0 más el plugin DSpine; el campo `inference: false` indica que no funciona con el flujo estándar de Transformers.
- Riesgo de alucinación específico de borradores: los tokens propuestos se rechazan en la verificación del objetivo, pero una tasa de aceptación condicional del 82,3 % en el slot 8 implica que una fracción no trivial de propuestas se descarta y debe reejecutarse.
- Recuento de parámetros e infraestructura de entrenamiento no verificados: no hay datos sobre volumen de entrenamiento, composición de datos ni afinado por preferencias.
- Idiomas soportados no disponibles: la model card no enumera idiomas, por lo que la cobertura multilingüe no puede garantizarse.
- Cuantización FP8: el checkpoint está en 8 bits, por lo que su comportamiento se evalúa en ese formato; no se documentan versiones en BF16 o de mayor precisión para contraste.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, pero el uso derivado de los pesos compartidos del modelo objetivo puede estar sujeto a la licencia de este último, que no se detalla en la información proporcionada.
- Requiere GPU de centro de datos con paralelismo TP/EP de grado 8 según la configuración de referencia; no hay evidencia de despliegue en un único acelerador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tencent/DeepSeek-V4.1-Flash-1214-DSpine2-b8
- Informe técnico DSpine2 (arXiv:2612.42290): https://arxiv.org/pdf/2612.42290
- Página del proyecto: https://dspine-project.github.io
- Repositorio GitHub DSpine: https://github.com/Tencent/DSpine
- Colección DSpine en Hugging Face: https://huggingface.co/collections/tencent/dspine
- Sitio de Tencent: https://www.tencent.com/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
