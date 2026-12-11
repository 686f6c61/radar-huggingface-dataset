# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

Xylolabs/granite-3.3-8b-base-GGUF es una colección de cuantizaciones GGUF del modelo base ibm-granite/granite-3.3-8b-base de IBM, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un transformer decoder-only de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones), entrenado por IBM Research como modelo base de la familia Granite 3.3, orientada a generación de texto y tareas derivadas mediante fine-tuning. Esta versión no incluye instrucciones ni alineamiento: es un modelo base, por lo que su uso directo requiere prompting de continuación o fine-tuning posterior.

La relevancia de esta publicación está en el escalón de cuantizaciones: incluye desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), con calibración imatrix y evaluación de divergencia KL frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Además, Xylolabs añade una escalera propia de cuantizaciones IQ (IQ1_S hasta IQ4_NL) pensada para entornos con memoria limitada, aunque marcadas como "pending" en la model card.

El contexto nativo declarado en la tabla de hardware es de 32K tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y los pesos están disponibles únicamente en formato GGUF, lo que limita su despliegue a llama.cpp y ecosistemas compatibles (Ollama, LM Studio, servidores basados en llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.3 de IBM) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; adicionales IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (marcadas pending) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es ibm-granite/granite-3.3-8b-base, un transformer decoder-only de IBM Research con 8,17 mil millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya alineamiento por preferencias, pero ese dato no se confirma en la información disponible.

La innovación técnica de esta publicación concreta está en el proceso de cuantización: Xylolabs aplica calibración imatrix y reporta métricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2 y un conjunto de prosa reservada. La escalera cubre desde 1,798 bits por peso (IQ1_S) hasta 8 bits (Q8_0), con tamaños de archivo entre 1,836 GB y 8,68 GB. Las cuantizaciones IQ por debajo de 4,5 bits por peso se etiquetan explícitamente como orientadas a entornos con memoria limitada y aparecen como "pending" en la tabla de la model card.

## Capacidades

- Generación de texto autoregresiva: al ser un modelo base, la capacidad principal es la continuación de texto y el modelado de lenguaje.
- Razonamiento y conocimiento general: heredado del preentrenamiento de Granite 3.3, sin ajuste instructivo.
- Generación de código y matemáticas: capacidad latente del modelo base, sin garantías de formato ni de seguir instrucciones.
- Soporte de tool calling / function calling: no disponible de forma nativa en un modelo base; requiere fine-tuning o prompting específico.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingües: no confirmadas en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Fine-tuning supervisado sobre dominio propio: el modelo base en GGUF puede servir como referencia para validar pipelines de destilación o como punto de partida para adaptaciones con LoRA, aunque para entrenamiento conviene partir de los pesos originales en safetensors y usar el GGUF solo para inferencia comparativa.
- Evaluación de cuantizaciones en pipelines de CI: las métricas de divergencia KL y acuerdo top-1 publicadas permiten seleccionar el nivel de cuantización adecuado según el presupuesto de memoria y la tolerancia a degradación, integrándolo en pruebas automatizadas de calidad.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) cabe en GPUs de 8-12 GB de VRAM y permite inferencia local de un modelo de 8B con contexto de 32K.
- Servicios de autocompletado y generación de borradores: al ser un modelo base, encaja en tareas de continuación de texto donde no se requiere seguir instrucciones, como sugerencias en editores o generación de documentación técnica a partir de prefijos.
- Prototipado de aplicaciones sobre llama.cpp: la disponibilidad de múltiples cuantizaciones permite probar latencia y calidad en CPU, GPU o Apple Silicon antes de decidir un despliegue en producción.
- Investigación sobre cuantización: la escalera IQ1 a Q8 con métricas de fidelidad publicadas sirve como banco de pruebas para estudiar el impacto de la cuantización extrema en modelos de 8B.
- Inferencia en Apple Silicon: la model card indica soporte en Mac Studio M5 Max con 128 GB usando Q8_0 y contexto de 32K, útil para entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48% | 0,352184 | 72,08% |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48% | 0,087755 | 85,02% |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09% | 0,029445 | 90,87% |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17% | 0,026606 | 91,51% |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83% | 0,021222 | 92,57% |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75% | 0,008204 | 95,20% |
| Q6_K | 6,71 GB | 0,002839 | 97,56% | 0,003299 | 97,06% |
| Q8_0 | 8,68 GB | 0,000843 | 98,68% | 0,001109 | 98,14% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,8 GB (IQ1_S) y 8,68 GB (Q8_0) solo para pesos; añadir espacio para KV cache según contexto (la model card declara 32K de contexto en la tabla de hardware).
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) en GPUs de 8-12 GB; Q8_0 requiere al menos 12 GB de VRAM libre para pesos más KV cache.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier runtime compatible con GGUF. La model card indica endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/granite-3.3-8b-base-GGUF | 8,17B | 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix con métricas KL publicadas |
| ibm-granite/granite-3.3-8b-base | 8,17B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo original en BF16, sin cuantizar |
| Alternativas de 8B de otros proveedores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento del modelo base frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes si se usa como asistente sin ajuste.
- Riesgo de alucinación inherente al modelado de lenguaje: sin alineamiento por preferencias, no hay mitigación específica.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos del corpus de preentrenamiento de Granite 3.3.
- Idiomas soportados: no confirmados en la información proporcionada; el rendimiento fuera del inglés puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base original de IBM por si añaden condiciones adicionales.
- Las cuantizaciones IQ por debajo de 4,5 bits por peso están marcadas como "pending" y orientadas a entornos con memoria limitada; su calidad no está validada con métricas KL en la model card.
- El repositorio ocupa 71,6 GB, por lo que la descarga completa no es práctica si solo se necesita una cuantización.
- La fecha de creación del repositorio (2026-12-03) y la de actualización (2026-12-11) son posteriores a la fecha actual de referencia habitual; verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
