# Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF

## Resumen

NeoHorse-1-9B-MTP-Paretrix-GGUF es una cuantizacion GGUF del modelo base TokenRhythm/NeoHorse-1-9B, publicada por el usuario Soulfate24 bajo el marco de trabajo Paretrix Quantization Suite. El modelo original cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta orientado a tareas agenticas, uso de herramientas, generacion de codigo, razonamiento e instrucciones, con soporte declarado de vision. Esta version concreta incorpora la variante MTP (multi-token prediction) y ofrece un conjunto de cuantizaciones planificadas mediante un procedimiento empirico de asignacion de bits por clase de tensor.

La relevancia de esta publicacion reside en su metodologia de cuantizacion: en lugar de aplicar una familia de bitwidth uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantizacion frente a los logits de referencia en BF16 y resuelve un problema de mochila exacto para planificar cada nivel de compresion. El resultado es un conjunto de variantes (desde Fidelity-48pc hasta Femto-21pc) que buscan dominar en el frente de Pareto a las cuantizaciones estandar de llama.cpp en terminos de perplejidad, divergencia KL y RMS de probabilidad.

El repositorio ocupa 98 GB e incluye multiples niveles de cuantizacion, todos bajo licencia Apache 2.0. La model card reporta mediciones de calidad (PPL, KLD, RMS Δp, top-p) para cada variante, con un regimen de verificacion fijado en contexto 4096 y llama.cpp build 12420. No se dispone de informacion sobre la longitud de contexto nativa del modelo base ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline text-generation) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la verificacion de cuantizacion se realiza a 4096 tokens) |
| Tipos de cuantizacion | GGUF: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc, mas referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base TokenRhythm/NeoHorse-1-9B en la informacion proporcionada: no se especifica si es un transformer denso, un modelo MoE, un hibrido o si emplea atencion lineal. El pipeline declarado es text-generation y los tags incluyen vision, lo que sugiere capacidades multimodales, pero no se detalla el componente visual. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion Paretrix. El proceso parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada clase de tensor se prueba cada tipo de cuantizacion de forma aislada y se mide frente a los logits BF16; a continuacion, una mochila exacta planifica cada nivel de compresion a partir de esas celdas, y un duelo en el regimen de verificacion (contexto 4096) decide si el plan sustituye al campeon. La model card indica 25 dominaciones estrictas en el frente de Pareto. Ademas, la variante MTP incorpora decodificacion especulativa integrada y debe ejecutarse sin un modelo draft DFlash o DSpark simultaneo. La configuracion recomendada para MTP es cache KV en q5_1 y cache de draft en q8_0, lo que maximiza la ventana de contexto con velocidad igual o superior cuando el contexto esta muy cargado.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Razonamiento y seguimiento de instrucciones (tags reasoning, instruction-following).
- Generacion de codigo (tag coding).
- Uso de herramientas y function calling (tag tool-use).
- Comportamiento agentico y razonamiento multi-paso (tag agentic).
- Capacidades de vision declaradas en los tags (no se detalla el modulo visual).
- Decodificacion especulativa mediante MTP integrado en la variante MTP.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo en pipelines de CI/CD: el modelo declara soporte de tool-use y coding, por lo que puede integrarse como generador de parches o revisor automatizado invocando herramientas del repositorio mediante function calling.
- Asistentes de desarrollo en local: las variantes Pico-24pc (4305 MiB) y Nano-27pc (4793 MiB) permiten desplegar el modelo en estaciones de trabajo con GPU de consumo, manteniendo un KLD de 0.0579 y 0.0291 respectivamente frente a la referencia.
- Automatizacion de atencion al cliente: el tag conversational y el soporte de instrucciones permiten gestionar dialogos multi-turno; la ventana efectiva dependera del contexto nativo, no documentado, y de la cache KV configurada.
- Razonamiento agentico multi-paso: con tool-use y agentic declarados, es adecuado para orquestar llamadas a APIs y encadenar pasos intermedios en flujos de automatizacion.
- Procesamiento de documentos con componente visual: el tag vision sugiere uso en tareas que combinen texto e imagen, aunque la model card no detalla el soporte real ni los formatos admitidos.
- Despliegue en entornos con VRAM limitada: la escala de cuantizaciones (desde 3803 MiB en Femto-21pc hasta 9086 MiB en Q8_0) permite elegir el punto de la curva calidad/tamano segun el hardware disponible, con metricas objetivas para justificar la eleccion.
- Servicio de inferencia de baja latencia: la variante MTP con decodificacion especulativa integrada reduce el coste por token generado en contextos cargados, segun la model card.

## Benchmarks y rendimiento

La model card reporta metricas de calidad de cuantizacion medidas frente a los logits BF16 en contexto 4096 con llama.cpp build 12420. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|:---|
| Q8_0 (stock) | 9086 | 7.3519 | +0.0010 | 0.0056 | 2.24% | 98.3% | si |
| Fidelity-48pc | 8212 | 7.3379 | −0.0130 | 0.0047 | 1.82% | 97.9% | si |
| Precision-42pc | 7227 | 7.3554 | +0.0045 | 0.0060 | 2.15% | 97.6% | si |
| Q6_K-imx (stock) | 7018 | 7.3647 | +0.0138 | 0.0124 | 2.60% | 97.1% | no |
| Quality-36pc | 6296 | 7.3987 | +0.0478 | 0.0099 | 2.94% | 96.5% | si |
| Q5_K_M-imx (stock) | 6194 | 7.4726 | +0.1217 | 0.0134 | 3.01% | 96.2% | si |
| Compact-33pc | 5765 | 7.4088 | +0.0579 | 0.0131 | 3.14% | 95.7% | si |
| Mini-30pc | 5280 | 7.3970 | +0.0461 | 0.0212 | 3.97% | 94.4% | si |
| IQ4_XS-imx (stock) | 5016 | 7.5858 | +0.2349 | 0.0370 | 5.15% | 93.1% | no |
| Nano-27pc | 4793 | 7.5375 | +0.1866 | 0.0291 | 4.80% | 92.3% | si |
| Pico-24pc | 4305 | 7.4968 | +0.1459 | 0.0579 | 6.22% | 90.8% | si |
| IQ3_M-imx (stock) | 4262 | 7.6286 | +0.2777 | 0.1019 | 8.91% | 87.8% | si |
| Femto-21pc | 3803 | 7.6436 | +0.2927 | 0.1027 | 9.05% | 87.0% | si |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3803 MiB (Femto-21pc) y 9086 MiB (Q8_0) solo para los pesos; hay que anadir la cache KV y el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, las variantes de 4-6 GB caben en GPU de consumo con 8 GB o mas; las de 7-9 GB requieren 12-16 GB para dejar margen a cache KV y contexto.
- Cabe en GPU de consumo: si, al menos las variantes Mini-30pc, Nano-27pc, Pico-24pc, IQ3_M-imx y Femto-21pc.
- Opciones de despliegue: llama.cpp (build 12420 como referencia de verificacion), gguf-py, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere integracion con servidores de inferencia compatibles.
- Latencia y throughput: no disponible. La model card indica que la variante MTP con cache KV q5_1 y draft cache q8_0 ofrece velocidad igual o superior a la version sin MTP cuando el contexto esta muy cargado, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada. La unica comparacion documentada es interna: las cuantizaciones Paretrix frente a las cuantizaciones estandar de llama.cpp del mismo modelo base (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx), con las metricas de la tabla de benchmarks. No se puede establecer comparacion con otros modelos de aproximadamente 9B porque no se aportan datos de rendimiento en tareas ni de contexto.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas, vision), por lo que el rendimiento real en esas capacidades no esta verificado en la informacion disponible.
- La longitud de contexto nativa no esta documentada; la verificacion de cuantizacion se limita a 4096 tokens y no garantiza el comportamiento en ventanas mayores.
- Los idiomas soportados no estan disponibles, lo que impide confirmar la calidad en castellano u otros idiomas.
- La variante MTP no debe ejecutarse simultaneamente con un modelo draft DFlash o DSpark; hacerlo puede degradar o romper la inferencia.
- Las metricas de calidad de cuantizacion (PPL, KLD) se miden frente a los logits BF16 del modelo base; no sustituyen una evaluacion en las tareas objetivo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, comun a los modelos generativos de este tamano.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base TokenRhythm/NeoHorse-1-9B, ya que la model card no detalla su licencia original.
- El repositorio ocupa 98 GB e incluye multiples variantes; descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-9B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Seccion de benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
