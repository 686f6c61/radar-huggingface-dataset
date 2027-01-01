# sdsdsddds/Idiomizer-LFM2.5-2.6B-JFLEG

## Resumen

Idiomizer-LFM2.5-2.6B-JFLEG es un ajuste fino (fine-tuning) del modelo LiquidAI/LFM2.5-2.6B, un transformer de 2.69B parametros en precision bfloat16 desarrollado por Liquid AI y especializado en reescritura de fluidez e idiomaticidad en ingles para hablantes no nativos (ESL). El autor del fine-tuning es el usuario de Hugging Face sdsdsddds, y el entrenamiento se ha realizado exclusivamente sobre el corpus Real-World ESL jhu-clsp/jfleg (752 filas de entrenamiento, cada una con 4 referencias humanas de fluidez).

La relevancia del modelo reside en su enfoque de entrenamiento: utiliza un Self-Judge Dual-LoRA basado en Qwen3-32B adaptado a JFLEG, con 9 oleadas de generacion on-policy (1,728 rollouts en vivo) mediante GRPO. El resultado es un modelo que mejora sustancialmente las metricas de fluidez y naturalidad respecto al modelo base, manteniendo un tamano compacto (2.69B) que permite inferencia en hardware consumer.

El modelo se publica bajo licencia lfm1.0 (categorizada como "other" en Hugging Face) y esta disenado para tareas de correccion y mejora de texto en ingles escrito por no nativos, no como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun tags del modelo) |
| Parametros totales | 2.69B (bfloat16, segun model card) |
| Parametros activos | No disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors bfloat16; tamano del repo 5.6 GB) |
| Idiomas soportados | No disponible en la metadata; el entrenamiento es en ingles (corpus JFLEG) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-2.6B, un modelo de 2.69B parametros en bfloat16 de la familia LFM2 de Liquid AI. El fine-tuning se ha realizado exclusivamente sobre el corpus jhu-clsp/jfleg (752 filas de entrenamiento con 4 referencias humanas de fluidez cada una), orientado a reescritura de fluidez e idiomaticidad para hablantes de ingles como segunda lengua (ESL).

El procedimiento de entrenamiento emplea un Self-Judge Dual-LoRA basado en Qwen3-32B adaptado al dominio JFLEG, con 9 oleadas (waves) y 1,728 rollouts on-policy en vivo, optimizados mediante GRPO (Group Relative Policy Optimization). Este esquema combina generacion on-policy con evaluacion automatica mediante un juez de 32B, lo que permite refinar la naturalidad del texto sin necesidad de anotaciones humanas adicionales. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF clasico.

## Capacidades

- Reescritura de fluidez e idiomaticidad en ingles para textos escritos por hablantes no nativos (ESL).
- Correccion de gramatica, vocabulario y naturalidad manteniendo el significado original.
- Generacion de texto conversacional (tag "conversational" en la metadata del modelo).
- Ajuste fino con GRPO orientado a preferencias de naturalidad evaluadas por un juez automatico.
- Capacidad multilingue: no disponible; el entrenamiento se ha realizado en ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Correccion de redaccion academica en ingles: el modelo reescribe frases de estudiantes o investigadores no nativos para mejorar fluidez e idiomaticidad, aprovechando su entrenamiento especifico en el corpus JFLEG con referencias humanas de fluidez.
- Herramienta de apoyo en plataformas de aprendizaje de ingles: integrado en un corrector de textos, el modelo sugiere reescrituras mas naturales para ejercicios de escritura de alumnos ESL, manteniendo el significado original.
- Preprocesado de textos para pipelines de NLP: normalizacion de reseñas, comentarios o formularios escritos por usuarios no nativos antes de alimentar modelos de analisis de sentimiento o clasificacion, reduciendo ruido gramatical.
- Asistencia en soporte al cliente internacional: mejora de borradores de respuesta escrita por agentes no nativos antes de enviarlos al cliente, con un modelo compacto de 2.69B que reduce coste de inferencia frente a alternativas de mayor tamano.
- Generacion de datos sinteticos de parafrasis: produccion de variantes mas naturales de frases para aumentar datasets de entrenamiento de correctores gramaticales o modelos de parafrasis.
- Evaluacion comparativa de correctores gramaticales: uso del modelo como referencia o baseline en experimentos de investigacion sobre reescritura de fluidez, dado que el autor publica metricas detalladas (GLEU, chrF++, Bi-NLI, CoLA) sobre el conjunto de test de JFLEG.
- Filtrado de contenido en foros y comunidades: reescritura automatica de publicaciones antes de su publicacion para mejorar la legibilidad cuando el autor es no nativo, con coste de despliegue bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test no visto completo de jhu-clsp/jfleg (747 filas):

| Modelo | 4-Ref GLEU | 4-Ref chrF++ | Bi-NLI Entailment | CoLA Fluency | 32B-R2 Nativeness | 32B-JFLEG Nativeness |
|---|---|---|---|---|---|---|
| Base LiquidAI/LFM2.5-2.6B | 28.14 | 70.18 | 45.76% | 59.28% | 46.97% | 64.58% |
| Idiomizer-LFM2.5-2.6B (Synth+JFLEG) | 24.78 | 62.5 | 88.64% | 94.01% | 76.17% | 90.09% |
| **Idiomizer-LFM2.5-2.6B-JFLEG (Full JFLEG)** | **32.18** | **69.64** | **90.65%** | **94.03%** | **76.54%** | **89.96%** |

Observaciones: el modelo JFLEG mejora al base en GLEU (+4.04), Bi-NLI Entailment (+44.89 puntos), CoLA Fluency (+34.75 puntos), 32B-R2 Nativeness (+29.57 puntos) y 32B-JFLEG Nativeness (+25.38 puntos). Frente a la variante Synth+JFLEG, obtiene mejor GLEU (+7.40) y chrF++ (+7.14), con diferencias minimas en Bi-NLI, CoLA y natividad 32B. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo publica pesos en bfloat16 con un repo de 5.6 GB; en bfloat16 serian necesarios aproximadamente 5.4 GB solo de pesos, mas overhead de activaciones y KV cache. En cuantizacion de 8 bits o 4 bits (no publicada por el autor) el consumo seria inferior, pero estos datos no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (2.69B en bfloat16), el modelo cabe en GPUs consumer con al menos 8-12 GB de VRAM (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090), aunque esta estimacion no esta verificada por el autor.
- Cabe en consumer GPU: si, segun el tamano del modelo, aunque no hay confirmacion oficial del autor en la informacion disponible.
- Opciones de despliegue: transformers (libreria indicada en la metadata). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (reescritura de fluidez ESL) en la informacion proporcionada. La unica comparativa disponible es frente al modelo base y a la variante Synth+JFLEG del mismo autor, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | GLEU (JFLEG test) | CoLA Fluency | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LiquidAI/LFM2.5-2.6B (base) | 2.69B | No disponible | 28.14 | 59.28% | lfm1.0 | Hugging Face |
| Idiomizer-LFM2.5-2.6B (Synth+JFLEG) | No disponible | No disponible | 24.78 | 94.01% | No disponible | No disponible |
| Idiomizer-LFM2.5-2.6B-JFLEG | 2.69B | No disponible | 32.18 | 94.03% | lfm1.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse solo con el corpus JFLEG (752 filas), el modelo puede estar sesgado hacia los dominios y estilos de ese dataset.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas de reescritura el riesgo principal es la alteracion del significado original, aunque las metricas Bi-NLI Entailment (90.65%) sugieren una preservacion razonable.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el entrenamiento es exclusivamente en ingles, por lo que el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia es lfm1.0 (etiquetada como "other" en Hugging Face), lo que implica condiciones especificas que deben revisarse antes de uso comercial. No se detallan los terminos en la informacion proporcionada.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la metadata indica que el recuento de parametros no esta verificado; conviene validar el comportamiento en el dominio de aplicacion antes de desplegarlo.
- El modelo esta especializado en reescritura de fluidez ESL; no es un modelo generalista y su uso fuera de esa tarea no esta respaldado por benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-LFM2.5-2.6B-JFLEG
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/jhu-clsp/jfleg
