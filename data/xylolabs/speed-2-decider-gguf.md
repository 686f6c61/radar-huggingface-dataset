# Xylolabs/Speed-2-Decider-GGUF

## Resumen

Speed-2-Decider es un modelo de lenguaje ligero de arquitectura Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para toma de decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la opción óptima junto con probabilidades calibradas. Esta ficha corresponde a la versión cuantizada en GGUF publicada por Xylolabs, convertida de forma sin pérdida desde el formato original (Speed2CausalLM → MixtralForCausalLM, con PCC de 1,000000 y KL de 1,25e-08 en FP32).

El modelo cuenta con 746.280.448 parámetros totales y su propósito es servir como "decider" en pipelines que requieren decisiones discretas y consistentes (probabilidad de reembolso, enrutamiento de tickets, selección de herramientas, etc.). La versión GGUF está optimizada para llama.cpp y se distribuye bajo licencia Apache 2.0, con múltiples formatos de cuantización desde IQ2_XXS (0,251 GB) hasta Q8_0 (0,804 GB).

Su relevancia actual radica en el tamaño extremadamente reducido y la amplia matriz de cuantizaciones publicadas con métricas de fidelidad verificables (KL, top-1 agreement, 64-prompt decision agreement), lo que permite desplegarlo en GPUs de consumo y entornos con memoria muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), convertida de Speed2CausalLM a MixtralForCausalLM |
| Parámetros totales | 746.280.448 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la tabla de hardware muestra encaje en 8 GB con contexto de 2K) |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); versión original en transformers con trust_remote_code |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es una arquitectura Mixture-of-Experts (MoE) entrenada desde cero para decisiones tipadas. La conversión a GGUF se llevó a cabo transformando Speed2CausalLM en MixtralForCausalLM mediante una conversión sin pérdida (PCC de 1,000000 y KL de 1,25e-08 en FP32), lo que permite ejecutar el modelo en llama.cpp sin degradar la fidelidad respecto al modelo original.

La model card indica que los archivos GGUF se generan con cuantización imatrix (la etiqueta `imatrix` aparece en los tags del repositorio). El modelo base está pensado para emitir respuestas cortas y deterministas (por ejemplo, `true`/`false`, o etiquetas de opción) y los ejemplos de uso recomiendan `--temp 0` y `-n 1` para decisiones deterministas. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un listado `Options:`, devuelve la opción seleccionada y probabilidades calibradas.
- Razonamiento de clasificación discreta: selección entre opciones como `true`/`false`, etiquetas de equipo o cualquier conjunto cerrado de respuestas.
- Generación de texto corta y determinista para respuestas de tipo "decider".
- Integración con llama.cpp: dispone de builds precompilados y ejemplos de uso en línea de comandos.
- Compatibilidad con agentes mediante prompt predefinido (Slowstart for humans).
- Cuantizaciones múltiples que cubren desde entornos de baja memoria (IQ2_XXS) hasta casi FP (Q8_0).
- Capacidad de trabajar en contextos de 2K tokens (según la tabla de hardware).
- No disponible: capacidades de tool calling, function calling, visión, audio o modo "thinking" (no se documentan).

## Casos de uso

- Enrutamiento de tickets de soporte: dado un texto de cliente y un conjunto de etiquetas (billing, shipping, technical, etc.), el modelo selecciona la etiqueta más probable con probabilidad calibrada. Es adecuado porque devuelve una opción discreta y una probabilidad que puede alimentar lógica de escalado cuando la confianza es baja.
- Aprobación o rechazo de reembolsos automatizados: se presenta el texto del caso junto a las opciones `true`/`false` y se obtiene la decisión con temperatura 0. La ventana de 2K y el tamaño reducido permiten integrarlo en servicios serverless.
- Ejecución presupuestaria en GPUs de consumo: con Q8_0 cabe en una GPU de 8 GB con contexto de 2K, lo que habilita su uso en estaciones de trabajo y portátiles con GPU.
- Filtros de contenido o moderación binaria: se puede usar como clasificador sobre un prompt fijo con opciones etiquetadas y umbralizar la probabilidad devuelta.
- Agentes con selección de herramienta: como paso previo al routing, el modelo escoge entre herramientas enumeradas en texto, permitiendo una primera capa de decisión muy económica.
- Clasificación de intención en asistentes conversacionales de bajo presupuesto: el modelo actúa como clasificador rápido dentro de un pipeline mayor (por ejemplo, antes de invocar un LLM más grande), reduciendo consumo y latencia.
- Tareas de decisión con probabilidades calibradas: la probabilidad normalizada entre opciones permite aplicar umbrales y análisis de confianza en servicios de negocio.

## Benchmarks y rendimiento

Métricas de fidelidad de las cuantizaciones GGUF respecto al modelo original (tabla de la model card):

| Archivo | Pesos (GB) | KL medio | Top-1 medio | Decisión 64-prompt |
|---|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 0,251 | 0,250226 | 57,89% | 46/64 (71,9%) |
| Xylolabs IQ2_XS | 0,270 | 0,227064 | 59,39% | 45/64 (70,3%) |
| Xylolabs IQ2_S | 0,289 | 0,217285 | 60,16% | 47/64 (73,4%) |
| Xylolabs IQ2_M | 0,307 | 0,130067 | 67,63% | 45/64 (70,3%) |
| Xylolabs Q2_K | 0,310 | 0,124556 | 68,53% | 47/64 (73,4%) |
| Xylolabs IQ3_XXS | 0,343 | 0,110560 | 69,74% | 49/64 (76,6%) |
| Xylolabs IQ3_S | 0,371 | 0,103751 | 70,68% | 54/64 (84,4%) |
| Xylolabs Q3_K_M | 0,416 | 0,056122 | 78,60% | 59/64 (92,2%) |
| Xylolabs IQ4_XS | 0,451 | 0,051668 | 79,74% | 58/64 (90,6%) |
| Xylolabs Q4_K_S | 0,470 | 0,050604 | 79,70% | 56/64 (87,5%) |
| Xylolabs Q4_K_M | 0,527 | 0,021890 | 88,32% | 56/64 (87,5%) |
| Xylolabs Q5_K_M | 0,604 | 0,018250 | 89,52% | 61/64 (95,3%) |
| Xylolabs Q6_K | 0,658 | 0,017269 | 89,61% | 62/64 (96,9%) |
| Xylolabs Q8_0 | 0,804 | 0,016495 | 89,65% | 61/64 (95,3%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en función del archivo: desde aproximadamente 0,25 GB de pesos en IQ2_XXS hasta 0,804 GB en Q8_0, más overhead de contexto y KV cache de llama.cpp.
- GPU verificada: Q8_0 cabe en una GPU de 8 GB con contexto de 2K, según la model card.
- GPUs de consumo: el conjunto de cuantizaciones permite ejecutarlo en GPUs de consumo de 4-8 GB; no se especifican modelos concretos (RTX 3060, 4090, etc.) en la documentación.
- Opciones de despliegue: llama.cpp (principal, con build binario `llama-b13072-bin-ubuntu-x64.tar.gz`), endpoints compatibles según los tags del repositorio. También existen builds en MLX (8-bit, 6-bit, 4-bit, 3-bit) y NVFP4 en repositorios separados.
- Latencia y throughput: no disponible.
- Recomendación de ejecución: `--temp 0 -n 1` para decisiones deterministas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Speed-2-Decider-GGUF (este) | 746 M (total) | no disponible (soporta al menos 2K) | Apache 2.0 | MoE orientado a decisiones tipadas, múltiples cuantizaciones GGUF |
| Speed-2-Decider (base, sKT-Ai-Labs) | 746 M (total) | no disponible | Apache 2.0 (según la versión original) | Modelo original en transformers, bfloat16 |
| Speed-2-Decider-MLX-8bit/6bit/4bit/3bit | 746 M (total) | no disponible | Apache 2.0 | Variantes cuantizadas para Apple Silicon (MLX) |
| Speed-2-Decider-NVFP4 | 746 M (total) | no disponible | Apache 2.0 | Variante cuantizada para hardware NVIDIA con FP4 |

No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión tipada, no un LLM generalista: no debe usarse como generador conversacional libre.
- Los archivos cuantizados por debajo de 4,5 bpw (IQ2_XXS a IQ3_S) empeoran notablemente la fidelidad (top-1 entre 57,89% y 70,68%) y están pensados solo para entornos con memoria muy limitada.
- Riesgo de alucinación: la documentación no cuantifica este riesgo, pero al ser un clasificador con opciones cerradas, el riesgo principal es elegir una opción incorrecta cuando la probabilidad no está bien calibrada.
- No se especifican idiomas soportados; probablemente esté entrenado principalmente en inglés (todos los ejemplos de la model card están en inglés).
- La longitud de contexto no está documentada; la única referencia es que Q8_0 cabe en 8 GB con contexto de 2K.
- La model card requiere `trust_remote_code=True` para cargar el modelo original en transformers; ese caveat no aplica a GGUF pero sí a la versión base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de NOTICE.
- El modelo está registrado con la etiqueta `base_model:quantized`; cualquier redistribución debe mantener la atribución al modelo base sKT-Ai-Labs/Speed-2-Decider.

## Enlaces

- [Xylolabs/Speed-2-Decider-GGUF (Hugging Face)](https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF)
- [sKT-Ai-Labs/Speed-2-Decider (modelo base)](https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/speed-2-decider-gguf/)
- [ggml-org/llama.cpp (repositorio)](https://github.com/ggml-org/llama.cpp)
- [Release llama.cpp b13072](https://github.com/ggml-org/llama.cpp/releases/download/b13072/llama-b13072-bin-ubuntu-x64.tar.gz)
- [Xylolabs/Speed-2-Decider-MLX-8bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit)
- [Xylolabs/Speed-2-Decider-MLX-6bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit)
- [Xylolabs/Speed-2-Decider-MLX-4bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit)
- [Xylolabs/Speed-2-Decider-MLX-3bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit)
- [Xylolabs/Speed-2-Decider-NVFP4](https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4)
- [Xylolabs repo (tensix-bfp-gptq)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md del repositorio GGUF](https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF/blob/main/BENCHMARKS.md)
- [NOTICE (licencia)](https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF/blob/main/NOTICE)
