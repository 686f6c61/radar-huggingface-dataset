# Xylolabs/Speed-2-Decider-GGUF

## Resumen

Speed-2-Decider es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para toma de decisiones tipadas: recibe un estado y un conjunto de opciones etiquetadas y selecciona la óptima junto con probabilidades calibradas. El repositorio analizado, Xylolabs/Speed-2-Decider-GGUF, es la conversión a formato GGUF para llama.cpp del modelo base, publicada por Xylolabs con licencia Apache 2.0.

La conversión se realizó sin pérdida desde la arquitectura original Speed2CausalLM a la clase estándar MixtralForCausalLM de llama.cpp, con una correlación de Pearson de 1.000000 y una divergencia KL de 1.25e-08 en FP32, lo que permite ejecutar el modelo con el ecosistema llama.cpp sin modificar el código. El repositorio ofrece 14 variantes de cuantización desde IQ2_XXS (0,251 GB) hasta Q8_0 (0,804 GB), lo que facilita su despliegue en equipos con memoria limitada.

El modelo es relevante ahora porque cubre un nicho poco común: la decisión estructurada con probabilidades calibradas (por ejemplo, decidir si reembolsar o no un pedido), en lugar de la generación abierta de texto. Su tamaño reducido y su formato GGUF lo hacen adecuado para inferencia local y en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), convertida a MixtralForCausalLM; originalmente Speed2CausalLM |
| Parametros totales | 746.280.448 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 746 millones de parámetros totales. El repositorio GGUF es una conversión de sKT-Ai-Labs/Speed-2-Decider (commit e2801430d4b3) desde la clase Speed2CausalLM a MixtralForCausalLM, realizada de forma sin pérdida: la correlación de Pearson entre la salida original y la convertida es de 1.000000, con una divergencia KL de 1.25e-08 en FP32. La cuantización utiliza imatrix, según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está entrenado específicamente para decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, produce la opción seleccionada y probabilidades normalizadas sobre todas las candidatas.

## Capacidades

- Generación de texto y toma de decisiones tipadas: selecciona la opción óptima entre un conjunto de opciones etiquetadas.
- Salida con probabilidades calibradas: el helper `decide` del autor calcula probabilidades normalizadas sobre todas las opciones candidatas.
- Conversacional: etiqueta `conversational` y formato de prompt con secciones `### User:` y `### Assistant:`.
- Compatible con endpoints de inferencia y con llama.cpp (`endpoints_compatible`).
- Soporte de cuantización con imatrix.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de solicitudes de atención al cliente: el modelo recibe el estado de la conversación y un conjunto de opciones (reembolsar, escalar, solicitar información) y devuelve la decisión con probabilidades, lo que permite umbralizar y escalar automáticamente los casos de baja confianza.
- Clasificación de tickets con etiquetas arbitrarias: gracias a que las opciones se definen en el prompt, se puede reutilizar el mismo modelo para distintas taxonomías sin reentrenar.
- Control de flujos en pipelines de automatización: decidir la siguiente acción en un workflow (aprobar, rechazar, revisar) a partir del estado actual, con probabilidades calibradas para auditar las decisiones.
- Filtrado previo en sistemas RAG: seleccionar entre opciones como responder con el contexto recuperado, pedir aclaración o rechazar la consulta, reduciendo llamadas a modelos mayores.
- Despliegue en el borde o en equipos con poca memoria: las variantes IQ2/IQ3 (0,25-0,42 GB) permiten ejecutar el modelo en dispositivos con menos de 1 GB de VRAM o en CPU.
- Evaluación de políticas de negocio: simular decisiones (por ejemplo, aplicar una promoción o no) y usar las probabilidades como señal de confianza antes de automatizar la acción.
- Moderación o triaje de contenido: decidir entre permitir, revisar o bloquear con un modelo pequeño y local, manteniendo los datos dentro de la infraestructura.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad de la cuantización respecto al modelo en FP32: divergencia KL media, acuerdo top-1 y acuerdo de decisión en 64 prompts.

| Cuantizacion | Pesos (GB) | KL media | Top-1 medio | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,250226 | 57,89% | 46/64 (71,9%) |
| IQ2_XS | 0,270 | 0,227064 | 59,39% | 45/64 (70,3%) |
| IQ2_S | 0,289 | 0,217285 | 60,16% | 47/64 (73,4%) |
| IQ2_M | 0,307 | 0,130067 | 67,63% | 45/64 (70,3%) |
| Q2_K | 0,310 | 0,124556 | 68,53% | 47/64 (73,4%) |
| IQ3_XXS | 0,343 | 0,110560 | 69,74% | 49/64 (76,6%) |
| IQ3_S | 0,371 | 0,103751 | 70,68% | 54/64 (84,4%) |
| Q3_K_M | 0,416 | 0,056122 | 78,60% | 59/64 (92,2%) |
| IQ4_XS | 0,451 | 0,051668 | 79,74% | 58/64 (90,6%) |
| Q4_K_S | 0,469 | 0,050604 | 79,70% | 56/64 (87,5%) |
| Q4_K_M | 0,527 | 0,021890 | 88,32% | 56/64 (87,5%) |
| Q5_K_M | 0,604 | 0,018250 | 89,52% | 61/64 (95,3%) |
| Q6_K | 0,658 | 0,017269 | 89,61% | 62/64 (96,9%) |
| Q8_0 | 0,804 | 0,016495 | 89,65% | 61/64 (95,3%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,25 GB (IQ2_XXS) y 0,80 GB (Q8_0) solo para los pesos; hay que sumar el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en iGPU o dispositivos integrados con las cuantizaciones más pequeñas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El autor menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.
- Formatos alternativos del mismo autor: MLX 8-bit, 6-bit, 4-bit y 3-bit, y NVFP4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en la clase MixtralForCausalLM de llama.cpp, por lo que es compatible con el mismo runtime que los modelos Mixtral, pero no se conocen alternativas directas de toma de decisiones tipadas con probabilidades calibradas en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Speed-2-Decider-GGUF | 746 M (MoE) | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo está diseñado para elegir entre opciones predefinidas; fuera de ese formato de prompt su comportamiento no está documentado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el copyright corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.
- Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la model card) están destinadas a entornos con memoria limitada y presentan una degradación notable: IQ2_XXS baja al 57,89% de acuerdo top-1 frente al 89,65% de Q8_0.
- Para producción se recomienda Q4_K_M o superior: Q4_K_M alcanza un 88,32% de top-1 y 56/64 decisiones correctas, mientras que Q3_K_M sube a 59/64 pero con peor KL.
- El modelo base requiere `trust_remote_code=True` en transformers por su clase personalizada Speed2CausalLM; la versión GGUF evita esa dependencia al usar MixtralForCausalLM.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
