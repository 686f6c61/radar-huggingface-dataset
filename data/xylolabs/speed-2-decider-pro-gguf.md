# Xylolabs/Speed-2-Decider-Pro-GGUF

## Resumen

Speed-2-Decider-Pro-GGUF es la distribucion cuantizada en formato GGUF del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un Mixture-of-Experts (MoE) ligero entrenado desde cero para un proposito muy concreto: la toma de decisiones tipadas. Dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa.

La relevancia de esta ficha radica en que Xylolabs convierte el modelo original (clase `Speed2CausalLM`) a la arquitectura estandar `MixtralForCausalLM` de forma sin perdida (PCC = 1,000000 y KL = 1,91e-08 en FP32), lo que permite ejecutarlo en cualquier runtime compatible con Mixtral sin codigo personalizado. El repositorio ofrece 13 niveles de cuantizacion, desde IQ2_XXS (0,251 GB) hasta Q8_0 (0,804 GB), con metricas de fidelidad por archivo.

El modelo base tiene 746.280.448 parametros totales y esta publicado bajo licencia Apache 2.0. La longitud de contexto, los idiomas soportados y los parametros activos del MoE no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), convertida a `MixtralForCausalLM` para llama.cpp |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs especificamente para decisiones tipadas: recibe una instruccion, un estado y una lista de opciones con identificadores, y genera la opcion elegida. La cuantizacion de Xylolabs convierte los pesos de la clase `Speed2CausalLM` a `MixtralForCausalLM` de manera sin perdida, verificado con PCC = 1,000000 y divergencia KL de 1,91e-08 en FP32, lo que garantiza equivalencia funcional con el modelo original en ese runtime.

Las cuantizaciones emplean tecnicas de imatrix y cuantizacion de bajo bit (IQ2, IQ3, IQ4) para reducir el peso hasta 0,251 GB en IQ2_XXS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas: selecciona la opcion optima de un conjunto etiquetado dado un estado y una instruccion.
- Probabilidades calibradas: el model card incluye una funcion `decide()` que normaliza las probabilidades sobre todas las opciones candidatas mediante log-probabilidades.
- Generacion de texto conversacional con plantilla `### User:` / `### Assistant:`.
- Compatible con endpoints de llama.cpp y con la libreria `transformers` mediante `trust_remote_code=True`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de decisiones en sistemas de negocio: el modelo puede recibir un estado (por ejemplo, una solicitud de reembolso) y un conjunto de opciones (`true: yes`, `false: no`) y devolver la decision con probabilidad calibrada, util para automatizar flujos de aprobacion.
- Clasificacion binaria o multiclase en pipelines de datos: dado un texto y un conjunto de etiquetas candidatas, el modelo puntua cada opcion y permite umbralizar decisiones con confianza cuantificada.
- Filtrado y moderacion de contenido: con opciones tipadas como `allow`, `review`, `block`, el modelo actua como clasificador ligero desplegable en CPU.
- Agentes de bajo coste en entornos con memoria limitada: las cuantizaciones IQ2_XXS (0,251 GB) y Q2_K (0,310 GB) permiten ejecutar el modelo en dispositivos con poca RAM o VRAM.
- Sistemas de recomendacion de siguiente accion: el prompt de ejemplo del model card (`Decide the next action.`) sugiere su uso en bucles de decision secuenciales.
- Evaluacion de politicas y simulacion de decisiones: las probabilidades calibradas permiten analizar la distribucion de respuestas del modelo ante distintos estados y opciones.
- Despliegue local en portatiles o edge: con Q4_K_M (0,527 GB) se obtiene un 88,02% de top-1 y un 90,6% de acuerdo en las 64 decisiones de prueba, con un peso inferior a 1 GB.

## Benchmarks y rendimiento

El model card proporciona metricas de fidelidad de cada cuantizacion frente al modelo original en FP32, medidas como divergencia KL media, top-1 medio y acuerdo en 64 decisiones:

| Archivo | Peso (GB) | KL medio | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,251306 | 58,00% | 46/64 (71,9%) |
| IQ2_XS | 0,270 | 0,230826 | 59,03% | 45/64 (70,3%) |
| IQ2_S | 0,289 | 0,221304 | 60,13% | 45/64 (70,3%) |
| IQ2_M | 0,307 | 0,132268 | 67,21% | 46/64 (71,9%) |
| Q2_K | 0,310 | 0,125229 | 67,99% | 52/64 (81,2%) |
| IQ3_XXS | 0,343 | 0,114105 | 69,52% | 50/64 (78,1%) |
| IQ3_S | 0,371 | 0,107446 | 70,55% | 53/64 (82,8%) |
| Q3_K_M | 0,416 | 0,058347 | 78,54% | 57/64 (89,1%) |
| IQ4_XS | 0,451 | 0,051667 | 79,57% | 57/64 (89,1%) |
| Q4_K_M | 0,527 | 0,022396 | 88,02% | 58/64 (90,6%) |
| Q5_K_M | 0,604 | 0,018663 | 89,23% | 60/64 (93,8%) |
| Q6_K | 0,658 | 0,018480 | 89,36% | 58/64 (90,6%) |
| Q8_0 | 0,804 | 0,017804 | 89,61% | 58/64 (90,6%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,25 GB (IQ2_XXS) y 0,80 GB (Q8_0) solo para pesos; anadir margen para el contexto KV.
- Cabe en cualquier GPU consumer, incluida una RTX 3060 de 12 GB o incluso GPUs integradas, y tambien en CPU.
- Recomendado Q4_K_M (0,527 GB) como punto de equilibrio calidad/tamano (88,02% top-1, 90,6% de acuerdo).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF/Mixtral.
- Existen formatos alternativos de Xylolabs: MLX 8-bit, 6-bit, 4-bit y 3-bit, y NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Speed-2-Decider-Pro-GGUF | 746 M | no disponible | Apache 2.0 | GGUF |
| Speed-2-Decider-Pro (original) | 746 M | no disponible | Apache 2.0 | safetensors (transformers) |
| Speed-2-Decider-Pro-MLX-8bit | 746 M | no disponible | Apache 2.0 | MLX |
| Speed-2-Decider-Pro-NVFP4 | 746 M | no disponible | Apache 2.0 | NVFP4 |

No se dispone de modelos comparables de otros autores en la informacion proporcionada; las unicas alternativas documentadas son las variantes de cuantizacion del mismo modelo publicadas por Xylolabs.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones tipadas; su uso como generador de texto general no esta validado.
- Las cuantizaciones por debajo de 4,5 bpw (IQ2 y IQ3, Q2_K) pierden calidad notablemente: IQ2_XXS cae al 58,00% de top-1 y al 71,9% de acuerdo en decisiones.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base incluye `trust_remote_code=True` en su carga con transformers, lo que implica ejecutar codigo del autor.
- El model card advierte que los archivos marcados con asterisco (por debajo de 4,5 bpw) estan pensados para entornos con memoria limitada, no para produccion de alta calidad.
- La fecha de creacion del repositorio (2026-12-20) y el copyright indican un proyecto reciente; no hay historial de mantenimiento ni comunidad (0 likes).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
