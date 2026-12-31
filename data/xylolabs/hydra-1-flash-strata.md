# Xylolabs/hydra-1-flash-Strata

## Resumen
hydra-1-flash-Strata es una redistribución cuantizada de los pesos del modelo hydra-1-flash de Perplexity AI, un transformer de tipo mixture of experts (MoE) con 321.000 millones de parámetros totales. La publica Xylolabs como compilación específica para cuatro chips Tenstorrent Blackhole, orientada a ejecución local en un TT-QuietBox 2 (P300x2). El repositorio ocupa 128,02 GB y, según la model card, genera 27,7 tok/s con una divergencia KL media de 0,251 respecto a los pesos FP8 originales.

El modelo resuelve el problema de desplegar un MoE de 321B en hardware no GPU mediante cuantización calibrada a 2 y 3 bits con codificación propia de Xylolabs y un runtime específico (tt-model / tt-strata). Es relevante ahora porque demuestra inferencia viable de un modelo de escala frontier en aceleradores Tensix de consumo profesional, con métricas medidas en chip, no estimadas.

La información disponible es limitada: la model card no documenta idiomas soportados, arquitectura interna detallada del base, ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Todo lo que sigue se ciñe a los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture of experts (MoE), según etiquetas del autor; arquitectura interna del base no disponible |
| Parametros totales | 321B (MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (prompt + respuesta combinados, según la model card) |
| Tipos de cuantizacion | FP8 original en el base; cuantización calibrada a 2 y 3 bits en esta publicación |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright 2026 Perplexity AI, Inc.; atribución en NOTICE) |
| Formato de pesos | safetensors (repo de 128,02 GB) |

## Arquitectura y entrenamiento
hydra-1-flash-Strata no es un modelo entrenado de cero: es una re-cuantización (base_model_relation: quantized) de perplexity-ai/hydra-1-flash, descrito por su autor como un MoE de 321B. La model card de este repositorio no detalla composición de datos, número de tokens de entrenamiento, ni si el base usó RLHF o DPO; tampoco describe la arquitectura interna más allá de la etiqueta MoE.

La innovación técnica destacable es el método de cuantización: "las anchuras y los códigos se ajustaron sobre 128 fragmentos de 2.048 tokens que no están en el conjunto de test", es decir, cuantización calibrada mediante un proceso de búsqueda (GPTQ-like, según el repo asociado tensix-bfp-gptq). Los pesos resultantes se ejecutan con el runtime tt-strata v0.1.7 sobre TT-QuietBox 2, con MTP (multi-token prediction) desactivado en las mediciones publicadas. La métrica de calidad reportada es divergencia KL frente al FP8 original, no pérdida de validación estándar.

## Capacidades
- Generación de texto en modo conversacional (pipeline_tag: text-generation, tag conversational).
- Inferencia en inglés: las mediciones de rendimiento se hicieron con "English prose"; el soporte multilingüe no está documentado.
- Ejecución en un único flujo de usuario (one user) con 4.224 tokens compartidos entre prompt y respuesta.
- Ejecución sobre hardware Tenstorrent Blackhole mediante tt-model y tt-strata.
- No disponible: tool calling, function calling, soporte de agentes, visión, audio, modo de razonamiento extendido (etiquetas think) y matemáticas. Advertencia: la etiqueta glm5_next del repositorio no va acompañada de ninguna explicación en la model card, por lo que no se usa para inferir capacidades.

## Casos de uso
- Asistente conversacional local: con 4.224 tokens de ventana compartida, es adecuado para sesiones de chat de ficha corta donde la privacidad exige ejecución on-premise; el límite de contexto descarta conversaciones largas multi-turno.
- Investigación en cuantización: el método calibrado a 2 y 3 bits con KL medido en chip sirve como banco de pruebas reproducible para estudiar el impacto de la cuantización extrema en MoE de gran escala.
- Prototipado en aceleradores Tenstorrent: permite validar pipelines de inferencia sobre TT-QuietBox 2 antes de comprometer presupuesto en GPUs o clouds, con 27,7 tok/s y 30,4 GiB por chip como referencia operativa.
- Evaluación energética: las métricas publicadas (195,1 W totales, 7,04 J/token en la prueba de 512/128) permiten estimar coste energético por token para despliegues de una sola estación.
- Generación de texto en inglés de baja concurrencia: el modo de un solo usuario lo hace apto para herramientas internas de redacción o resumen en inglés dentro de una estación de trabajo.
- Benchmarking de runtimes: el par t-model/tt-strata v0.1.7 y las cifras de TTFT (2,43 s con prompt de 512) sirven para comparar versiones del stack de Tenstorrent.
- No recomendado para: producción multiusuario, contextos largos, aplicaciones multilingües o cualquier escenario que requiera tool calling, al no estar documentado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta mediciones de fidelidad respecto al FP8 original y de rendimiento en chip.

Fidelidad frente a los pesos FP8 originales (180 posiciones con 272 a 496 tokens de prefijo, medido en chip; menor KL es mejor):

| Pesos | Tamaño | KL WikiText | KL chat | KL held-out | KL medio (rango 95%) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrado, 2 y 3 bits | 128,02 GB | 0,444 | 0,174 | 0,135 | 0,251 (0,164 a 0,338) | 81,7% |

Rendimiento en TT-QuietBox 2 (180 W/chip), un usuario, MTP desactivado, boost de CPU off, prosa en inglés, tt-strata v0.1.7:

| Prompt | Respuesta | TTFT | Velocidad de prompt | Generación | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 2,43 s | 210,9 tok/s | 27,73 tok/s | 195,1 W | 7,04 | 30,4 GiB |

Tras 4.096 tokens: 27,34 tok/s y 187,8 W.

## Requisitos de hardware
- Hardware objetivo: cuatro chips Tenstorrent Blackhole en un TT-QuietBox 2 (P300x2); el repositorio no indica compatibilidad con GPUs.
- Memoria: 30,4 GiB por chip en las mediciones publicadas; el store completo ocupa 128,02 GB.
- Consumo: 195,1 W en la prueba de referencia; 180 W/chip nominales; 7,04 J/token.
- No cabe en GPUs de consumo (RTX 4090, etc.): no hay soporte documentado para CUDA ni pesos en GGUF o formatos de llama.cpp.
- Despliegue: exclusivamente vía tt-model pull / tt-model serve sobre el paquete Xylolabs/hydra-1-flash-Strata-tt-model; no se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp.
- Throughput y latencia: 27,73 tok/s de generación con prompt de 512 y respuesta de 128; TTFT de 2,43 s; velocidad de procesamiento de prompt de 210,9 tok/s; 27,34 tok/s tras 4.096 tokens.
- Concurrencia: un solo usuario y 4.224 tokens totales de contexto; no hay datos de rendimiento con batching.

## Comparativa con modelos similares
No hay datos publicados para comparar este modelo con alternativas equivalentes en la información disponible. Los dos únicos términos de comparación que aparecen en la model card son el modelo base y los propios pesos de referencia:

| Modelo | Parametros | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Strata | 321B MoE (activos no disponibles) | 4.224 tokens | KL medio 0,251 vs FP8 original | MIT | HF, Xylolabs, 87 descargas, 0 likes |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE | no disponible | Referencia (KL 0) | no disponible | HF (base_model) |

No se identifican en la información proporcionada otros modelos MoE de 321B en formato 2-3 bits para hardware Tenstorrent que sirvan de comparación.

## Limitaciones y advertencias
- La cuantización a 2 y 3 bits introduce divergencia frente al FP8 original: KL medio de 0,251 y coincidencia top-1 del 81,7%, lo que implica que en cerca del 18,3% de las posiciones el token elegido difiere del modelo base. Riesgo de degradación y de alucinación por pérdida de precisión.
- Contexto muy corto: 4.224 tokens compartidos entre prompt y respuesta, insuficiente para tareas de documentos largos o agentes con historial extenso.
- Un solo usuario: sin datos de escalado con batching; no apto para servicios multiusuario.
- Idiomas: solo se verifica inglés en las pruebas; no hay lista de idiomas soportados.
- Licencia MIT declarada sobre los pesos (Copyright 2026 Perplexity AI, Inc.), con atribución en NOTICE; la licencia del modelo base no se detalla en el repositorio, por lo que conviene verificarla antes de uso comercial.
- El proyecto es independiente y no está afiliado, avalado ni patrocinado por Tenstorrent Inc.; Blackhole y Wormhole son marcas de Tenstorrent.
- Dependencia del stack tt-model y tt-strata v0.1.7: cambios de versión pueden alterar las cifras reportadas; no hay soporte documentado en GPUs.
- Repositorio con 87 descargas y 0 likes: poca adopción y validación comunitaria.
- La etiqueta glm5_next no tiene explicación en la model card y no debe interpretarse como una capacidad.
- Las cifras de rendimiento se midieron con prosa en inglés, MTP desactivado y boost de CPU off; pueden no reproducirse en otras condiciones.

## Enlaces
- Repositorio de pesos: https://huggingface.co/Xylolabs/hydra-1-flash-Strata
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Paquete tt-model: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-strata/
- Runtime tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de metodología: ./BENCHMARKS.md (dentro del repositorio)
- Licencia: ./LICENSE (dentro del repositorio)
- Atribución: ./NOTICE (dentro del repositorio)
