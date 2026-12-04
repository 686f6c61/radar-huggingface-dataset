# SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic

## Resumen

Arete-27B-Unlocked-Uncensored-Heretic es un ajuste fino del modelo NousResearch/Arete-27B, publicado por SolsticeAI. El modelo base Arete-27B es, a su vez, un post-entrenamiento por SFT sobre Qwen3.8-27B de Alibaba, orientado a reforzar valores occidentales y reducir respuestas con encuadre ideologico estatal en temas politicamente sensibles. Esta variante concreta aplica una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.2.0.dev0 para eliminar los mecanismos de rechazo del modelo original, dando lugar a una version "decensored" o "abliterated".

El modelo conserva la arquitectura y el tamano del base: 27.356.728.560 parametros (aproximadamente 27B), con soporte de entrada imagen-texto segun los tags de Hugging Face (image-text-to-text), aunque el post-entrenamiento de Arete-27B se realizo exclusivamente con datos de texto y el codificador visual quedo congelado. La ventana de contexto de entrenamiento declarada es de 64k tokens.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta una tecnica reproducible de ablacion de comportamiento (el autor publica los parametros ARA y un directorio `reproduce`); por otro, ilustra el ecosistema de variantes "uncensored" derivadas de modelos post-entrenados para alineamiento de valores, un fenomeno creciente en la comunidad open source. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, tag `qwen3_5`), con codificador visual |
| Parametros totales | 27.356.728.560 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64k tokens (contexto de entrenamiento del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 89,4 GB |
| Modelo base | NousResearch/Arete-27B (a su vez sobre Qwen3.8-27B) |
| Metodo de decensurado | Heretic v2.2.0.dev0, Arbitrary-Rank Ablation (ARA) |
| Dataset de post-entrenamiento (base) | NousResearch/arete-data-pairs |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.8-27B, con un codificador visual que en el post-entrenamiento de Arete-27B permanecio congelado (los datos de SFT fueron solo de texto). El modelo base Arete-27B se entreno unicamente con supervised fine-tuning: sin RL, sin optimizacion de preferencias y sin modificaciones arquitectonicas. El entrenamiento uso unos 52,8 millones de tokens a 64k de contexto, sin sequence packing, durante dos epocas y 1.202 pasos, con AdamW (betas 0.9/0.98, epsilon 1e-5, weight decay 0.1), clipping de gradiente 1.0, learning rate con warmup lineal de 1e-6 a 1e-5 en los primeros 120 pasos y decaimiento coseno hasta 1e-6, batch de 48, precision bf16 con pesos maestros y estados del optimizador en fp32, y tensor parallel 4. La cabeza de multi-token-prediction (MTP) se desactivo durante el entrenamiento. El profesor utilizado para generar las respuestas fue Inkling, y los datos se generaron a partir de 20.000 prompts en siete categorias de valores, con deduplicacion y eliminacion de solapamiento con el conjunto de evaluacion.

Sobre esa base, esta variante aplica Arbitrary-Rank Ablation con Heretic v2.2.0.dev0. Los parametros ARA publicados son: `start_layer_index` 5, `end_layer_index` 60, `preserve_good_behavior_weight` 0.2344, `steer_bad_behavior_weight` 0.0001, `overcorrect_relative_weight` 0.9700 y `neighbor_count` 4. La ablacion modifica los pesos del modelo para suprimir direcciones de activacion asociadas al rechazo, manteniendo (segun el autor) el comportamiento util. El proceso es reproducible y el repositorio incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y respuesta a instrucciones generales heredadas del modelo base.
- Capacidad de entrada imagen-texto declarada en los tags (image-text-to-text), aunque el post-entrenamiento fue solo de texto y el codificador visual quedo congelado.
- Reduccion drastica de rechazos: segun la model card, el clasificador de rechazos pasa de 92/100 en el modelo original a 5/100 en esta variante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base se declara apto para "general assistance and agentic work", pero no se detallan capacidades especificas de agente.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento de valores: el modelo sirve para estudiar como el post-entrenamiento y la ablacion modifican el comportamiento de rechazo y el encuadre ideologico, comparando las metricas de rechazo y divergencia KL entre el original y la variante.
- Reproduccion de experimentos de decensurado: gracias a los parametros ARA publicados y al directorio `reproduce`, un equipo puede replicar la ablacion sobre el modelo base y validar la metodologia Heretic en su propio entorno.
- Generacion de texto creativo sin filtros: para tareas de escritura de ficcion, guiones o narrativa donde los rechazos del modelo base interrumpen el flujo creativo, la reduccion de rechazos a 5/100 facilita la continuidad.
- Evaluacion comparativa de robustez: util como contrapunto en estudios que miden la tasa de rechazo, la calidad factual y la deriva de comportamiento entre un modelo alineado y su version ablacionada.
- Asistencia conversacional de dominio general: el modelo conserva las capacidades del base para mantener conversaciones multi-turno con contexto de hasta 64k tokens, adecuado para resumen de documentos largos o analisis de transcripciones.
- Analisis de sesgos y propaganda: dado que el modelo base se post-entreno para alterar el encuadre en siete categorias de valores (libertad de expresion, ideologia estatal, mercado, educacion, privacidad, democracia y medio ambiente), esta variante puede usarse para examinar como la ablacion interactua con esos sesgos.
- Prototipado rapido en entornos de investigacion: con licencia Apache 2.0 y pesos safetensors, se puede desplegar en pipelines de transformers para experimentacion interna sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card proporciona dos metricas comparativas entre esta variante y el modelo original:

| Metrica | Este modelo | Modelo original (NousResearch/Arete-27B) |
|---|---|---|
| Rechazos (clasificador) | 5/100 | 92/100 |
| Divergencia KL | 0,0645 | 0 |

Para el modelo base Arete-27B, la model card indica que elevo su "fact score" de 2,32 a 2,98 sobre 5 y redujo las respuestas con propaganda del 22% al 0,9%, manteniendo los benchmarks de capacidad general y agentica sin regresiones significativas. No se proporcionan resultados numericos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36B parametros en bf16, se requieren aproximadamente 55 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 28 GB; en 4 bits, unos 15-16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; RTX 4090 (24 GB) solo con cuantizacion 4 bits y contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizacion de 4 bits, asumiendo que existan pesos GGUF (no confirmados en la informacion disponible); el repo solo declara safetensors.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (clasificador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Unlocked-Uncensored-Heretic | ~27B | 64k | 5/100 | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B | ~27B | 64k | 92/100 | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen3.8-27B (Alibaba) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de otras variantes "uncensored" comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion suprime los rechazos, lo que implica que el modelo puede generar contenido que el original rechazaria; no hay garantia de seguridad en produccion sin capas adicionales de moderacion.
- La divergencia KL de 0,0645 respecto al original indica un cambio medible en la distribucion de salidas; puede haber degradacion sutil en tareas no evaluadas.
- El post-entrenamiento del base se realizo solo con datos de texto y el codificador visual quedo congelado; el rendimiento en tareas de vision no esta validado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad para esta variante ablacionada; el base reporta mejoras de fact score, pero la ablacion podria afectar a ese comportamiento.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- Sesgos conocidos: el modelo base fue post-entrenado explicitamente para reforzar una vision de valores occidentales, lo que introduce un sesgo direccional deliberado; la ablacion puede amplificar o alterar ese sesgo de forma no caracterizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo del contenido generado.
- El modelo se publica con 1.473 descargas y 14 likes en el momento de la consulta; es una variante de nicho sin validacion independiente extensa.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Blog de Nous Research: https://nousresearch.com/arete
- Dataset de evaluacion: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Dataset de post-entrenamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Heretic: https://heretic-project.org
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio del modelo
