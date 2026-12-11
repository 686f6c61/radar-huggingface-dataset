# pangdegui/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión cuantizada y modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario pangdegui y generada con la herramienta AtomicChat. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo base, distribuida en formato GGUF para su uso con llama.cpp y otras herramientas de inferencia local. El modelo base es un mixture-of-experts (MoE) multimodal con capacidad de procesamiento de imagen y texto, y una ventana de contexto que la model card no detalla explícitamente.

La relevancia de esta ficha radica en que documenta una variante no oficial de un modelo de gran tamaño, orientada a usuarios que necesitan inferencia local sin restricciones de contenido. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones (desde IQ2_XS hasta Q8_0), además de pesos safetensors en BF16, FP8 y NVFP4. La licencia declarada es Apache 2.0, heredada del modelo base.

Es importante señalar que la información disponible es limitada: la model card no especifica el número de parámetros activos, la longitud de contexto, los idiomas soportados ni resultados de benchmarks. Además, el dato de parámetros totales en safetensors (26.817.024) es inconsistente con el nombre del modelo (35B), por lo que se indica como no disponible en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, según la model card; detalles no disponibles |
| Parametros totales | No disponible (el nombre indica 35B; el dato de safetensors es 26.817.024, inconsistente) |
| Parametros activos | No disponible (el nombre indica A3B, es decir, 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, FP8, NVFP4 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es, según la model card, un modelo multimodal de mezcla de expertos (MoE) con pipeline image-text-to-text. La variante publicada por pangdegui aplica una edición de "abliteration" sobre los pesos originales, eliminando los mecanismos de rechazo del modelo base. Según la model card, la edición se aplica mediante un LoRA sobre el BF16 original de Qwen, y los safetensors fusionados están disponibles en las carpetas BF16, FP8 y NVFP4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona una build de GGUF "recompute-20261205" con una tabla n-gram separada (tensor `per_layer_token_embd.weight` en el shard 2), lo que sugiere una arquitectura con mecanismos de predicción n-gram o decodificación especulativa, pero no se detalla su funcionamiento. Tampoco se especifican innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un modelo de lenguaje de gran tamaño con capacidades de razonamiento, aunque no se detallan en la información disponible.
- Procesamiento multimodal: pipeline image-text-to-text, lo que indica capacidad de recibir imágenes y texto como entrada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "uncensored": la edición elimina los rechazos del modelo base; según la model card, en sus pruebas el modelo original rechazó 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros.
- Capacidad de imagen: sí, por el pipeline image-text-to-text del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar sesgos y riesgos. Es adecuado por su naturaleza "abliterated" y la disponibilidad de métricas públicas de pruebas.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativas que aborden temas sensibles, donde el modelo base rechazaría peticiones. La ventana de contexto no está documentada, por lo que se recomienda validar el límite práctico antes de usarlo en producciones largas.
- Inferencia local en hardware de consumo: las cuantizaciones IQ2_XS e IQ3_S permiten ejecutar el modelo en equipos con VRAM limitada mediante llama.cpp, aunque el tamaño del repositorio (517,5 GB) y la necesidad de descargar todos los shards complican el despliegue.
- Análisis de imágenes con texto: al ser un modelo image-text-to-text, puede emplearse para describir imágenes, responder preguntas sobre su contenido o extraer información, siempre que se validen las capacidades multimodales del modelo base.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples niveles de cuantización (de IQ2_XS a Q8_0) y builds alternativas (recompute-20261205), lo que permite estudiar el impacto de la cuantización en la calidad de las respuestas.
- Pruebas de robustez y red teaming: útil para generar respuestas a prompts adversarios y evaluar la eficacia de los filtros de seguridad en pipelines de producción, dado que el modelo no rechaza contenido dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rechazo: el modelo original rechazó 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros; la build recompute-20261205 alcanza 0/50 rechazos dañinos y 0/50 benignos en OR-Bench, y 1/128 rechazos en inglés a 512 tokens en 00STest.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, las cuantizaciones IQ2_XS e IQ3_S ocupan menos espacio que Q8_0, pero el tamaño exacto de cada archivo no se detalla en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; depende de la cuantización y del tamaño real de los pesos, que no se especifica.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF), Atomic Chat (aplicación recomendada por el autor) y API a través de aimlapi.com.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos, lo que puede generar contenido dañino, ofensivo o ilegal; no es adecuado para aplicaciones de producción sin filtros adicionales.
- Riesgo elevado de alucinación: no se han publicado benchmarks que validen la calidad de las respuestas tras la edición.
- Sesgos conocidos: no disponibles en la información proporcionada; el proceso de abliteration puede alterar el comportamiento del modelo de formas no documentadas.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edición "uncensored" puede incumplir políticas de plataformas o legislación local; el usuario asume la responsabilidad legal.
- El repositorio ocupa 517,5 GB y requiere descargar todos los shards de una cuantización para funcionar; la cuota de almacenamiento de la organización se ha agotado según la model card, lo que afecta a la disponibilidad de algunas builds.
- El dato de parámetros totales en safetensors (26.817.024) es inconsistente con el nombre del modelo (35B), lo que genera dudas sobre la integridad de los pesos publicados.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar su calidad.

## Enlaces

- [Hugging Face: pangdegui/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/pangdegui/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920)
- [Guía de Atomic Chat para ejecutar el modelo localmente](https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally)
- [Repositorio de Atomic Chat en GitHub](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Resultados de pruebas públicas](https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics)
- [API en aimlapi.com](https://aimlapi.com/lp/qwen4-35b-a3b-uncensored)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [Cuenta de X de Atomic Chat](https://x.com/atomic_chat_hq)
