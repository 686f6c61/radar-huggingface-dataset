# Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF

## Resumen

NeoHorse-1-9B-MTP-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-9B (8.953.803.264 parametros, es decir, aproximadamente 9B), publicada por el usuario Soulfate24. El paquete no contiene un modelo nuevo, sino una familia de ficheros cuantizados con la metodologia Paretrix, un esquema de cuantizacion hibrida guiado por activaciones y por busqueda de Pareto, orientado a llama.cpp y gguf-py. Incluye tambien variantes con capa MTP (multi-token prediction) para decodificacion especulativa.

La relevancia practica reside en la tabla de escalones (rungs) publicada: cada tamano se presenta con su perplejidad, delta de PPL, KLD, RMS delta p y top-p frente a los logits BF16, de modo que el usuario puede elegir un punto de la frontera de Pareto segun su presupuesto de VRAM. El repo ocupa 101,9 GB y ofrece ficheros desde 3.803 MiB (Femto-21pc) hasta 9.086 MiB (Q8_0 stock), con un modulo draft ligero de 1.072 MiB para MTP.

La model card esta etiquetada como agentic, tool-use, coding, reasoning, instruction-following y vision, y se distribuye bajo licencia Apache 2.0. El modelo base lleva el identificador NeoHorse-1-9B de TokenRhythm; la model card menciona ademas la capa MTP de Qwen3.5-9B como origen del modulo draft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es un transformer de 9B y el paquete incluye capa MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona "el mayor contexto posible" con KV cache q5_1 y draft cache q8_0, y los benchmarks del modulo MTP se hicieron con prefijo de 16.000 tokens (`-c 16384`) |
| Tipos de cuantizacion | Paretrix hibrida (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) y referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx; modulo MTP en BF16 y Paretrix-Balanced |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el repo se declara tambien como transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, composicion del dataset ni proceso de entrenamiento o alineacion). Los metadatos del Hub indican 8.953.803.264 parametros y el pipeline text-generation.

La contribucion tecnica documentada es la cuantizacion Paretrix: un esquema empirico y sensible a activaciones en el que, alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo y se mide frente a los logits BF16; despues un problema de mochila exacto planifica cada escalon y un duelo en el regimen de veredicto (contexto 4096 x 2) decide si el plan sustituye al campeon. La model card afirma 33 dominaciones estrictas de Pareto y que lo medido en un modelo se hereda en el siguiente de la familia.

El paquete incluye ademas una variante MTP con decodificacion especulativa. El modulo `mtp-lite32K` combina la capa MTP de Qwen3.5-9B, el embedding del propio modelo y una cabeza de vocabulario recortada a los 32.768 tokens mas generados mediante una tabla `d2t` (llama.cpp PR #29143, build b13009 en adelante). Con Quality-36pc y `n_max` 5, la model card reporta 89,8 t/s (x2,48 frente al objetivo solo) con `mtp-lite32K`, frente a 72,7 t/s (x2,00) con la cabeza fusionada de 171 MiB, medido en una RTX 4060 de 8 GB con prefijo de 16.000 tokens.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y seguimiento de instrucciones, segun las etiquetas reasoning e instruction-following.
- Generacion de codigo (tag coding).
- Uso de herramientas y function calling (tag tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Capacidades de vision declaradas en las etiquetas (tag vision); no se detalla el soporte en la model card.
- Decodificacion especulativa mediante capa MTP y modulo draft `mtp-lite32K`.
- Cuantizacion hibrida con seleccion por escalones de tamano y calidad medida (PPL, KLD, RMS delta p, top-p).

## Casos de uso

- Despliegue local en GPU de consumo: los escalones Nano-27pc (4.793 MiB) y Pico-24pc (4.305 MiB) permiten ejecutar el modelo en tarjetas de 8 GB con llama.cpp y KV cache q5_1, manteniendo un KLD de 0,0291 y 0,0579 respectivamente.
- Aceleracion de inferencia con decodificacion especulativa: emparejando un escalon plano (por ejemplo Quality-36pc) con `mtp-lite32K-Paretrix-Balanced.gguf` y `--spec-type draft-mtp --spec-draft-n-max 5`, la model card reporta x2,48 de velocidad en RTX 4060 8 GB, util para servir chat interactivo con baja latencia.
- Servidores de agentes con tool calling: el modelo esta etiquetado como agentic y tool-use, por lo que puede integrarse en bucles de funcionamiento con herramientas externas mediante `llama-server` y plantillas de chat.
- Asistencia de programacion en local: la etiqueta coding y el tamano de 9B permiten autocompletado y generacion de codigo en entornos sin conexion, eligiendo el escalon segun VRAM disponible.
- Evaluacion de calidad de cuantizacion: la tabla publicada de PPL, delta de PPL, KLD, RMS delta p y top-p sirve como referencia para comparar cuantizaciones propias del mismo modelo base frente a los escalones Paretrix.
- Seleccion de compromiso tamano-calidad en produccion: con escalones desde 3.803 MiB hasta 9.086 MiB se puede fijar un presupuesto de memoria (por ejemplo Compact-33pc con 5.765 MiB y KLD 0,0131) y justificar la eleccion con metricas medidas.
- Flujos con contexto largo: la configuracion recomendada (KV cache q5_1, draft cache q8_0) maximiza la ventana disponible; los benchmarks MTP se realizaron con prefijos de 16.000 tokens, adecuado para documentos largos y conversaciones multi-turno extensas.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion frente a los logits BF16 (PPL, delta de PPL, KLD, RMS delta p y top-p). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 7,3519 | +0,0010 | 0,0056 | 2,24% | 98,3% |
| Fidelity-48pc | 8212 | 7,3379 | -0,0130 | 0,0047 | 1,82% | 97,9% |
| Precision-42pc | 7227 | 7,3554 | +0,0045 | 0,0060 | 2,15% | 97,6% |
| Q6_K-imx (stock) | 7018 | 7,3647 | +0,0138 | 0,0124 | 2,60% | 97,1% |
| Quality-36pc | 6296 | 7,3987 | +0,0478 | 0,0099 | 2,94% | 96,5% |
| Q5_K_M-imx (stock) | 6194 | 7,4726 | +0,1217 | 0,0134 | 3,01% | 96,2% |
| Compact-33pc | 5765 | 7,4088 | +0,0579 | 0,0131 | 3,14% | 95,7% |
| Mini-30pc | 5280 | 7,3970 | +0,0461 | 0,0212 | 3,97% | 94,4% |
| IQ4_XS-imx (stock) | 5016 | 7,5858 | +0,2349 | 0,0370 | 5,15% | 93,1% |
| Nano-27pc (recomendado) | 4793 | 7,5375 | +0,1866 | 0,0291 | 4,80% | 92,3% |
| Pico-24pc | 4305 | 7,4968 | +0,1459 | 0,0579 | 6,22% | 90,8% |
| IQ3_M-imx (stock) | 4262 | 7,6286 | +0,2777 | 0,1019 | 8,91% | 87,8% |
| Femto-21pc | 3803 | 7,6436 | +0,2927 | 0,1027 | 9,05% | 87,0% |

Rendimiento MTP medido en RTX 4060 8 GB, prefijo de 16.000 tokens, plantilla de chat activa:

| Objetivo | MTP | Modulo | n_max | KV q8_0 |
|---|---|---|---:|---|
| NeoHorse-1-9B Quality-36pc | cabeza fusionada (`mtp/`) | 171 MiB | 5 | 72,7 t/s (x2,00) |
| NeoHorse-1-9B Quality-36pc | `mtp-lite32K` | 1072 MiB | 5 | 89,8 t/s (x2,48) |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del escalon elegido, desde unos 3,8 GiB de pesos (Femto-21pc) hasta 9,1 GiB (Q8_0), mas la KV cache. Con KV cache q5_1 y draft cache q8_0 se maximiza el contexto.
- El modulo `mtp-lite32K` pesa 1.072 MiB, pero su embedding (796 MiB) permanece en memoria host, por lo que ocupa unos 280 MiB de VRAM.
- GPU recomendadas: la model card reporta mediciones en RTX 4060 de 8 GB. Para los escalones grandes (Fidelity-48pc, Q8_0) conviene una GPU de 12 GB o superior, o bien offload parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con escalones de hasta aproximadamente 5-6 GiB (Nano-27pc, Mini-30pc, Compact-33pc), considerando el espacio de KV cache.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y gguf-py; el repo declara tambien compatibilidad con transformers y endpoints.
- Latencia y throughput: con Quality-36pc y `mtp-lite32K` en RTX 4060 8 GB, 89,8 t/s con `n_max` 5 y prefijo de 16.000 tokens (x2,48 frente al modelo solo). Para los escalones sin MTP no se publican cifras.
- Requisito de version: `mtp-lite32K` necesita llama.cpp b13009 o posterior (PR #29143); las builds anteriores deben usar la variante `mtp/`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de calidad. La comparativa disponible es interna al propio paquete, frente a cuantizaciones stock del mismo modelo base:

| Escalon | Tamano (MiB) | KLD | Frente a stock equivalente |
|---|---:|---:|---|
| Fidelity-48pc | 8212 | 0,0047 | Mejor KLD que Q8_0 stock (0,0056) con 874 MiB menos |
| Precision-42pc | 7227 | 0,0060 | KLD cercano a Q8_0 stock con 1.859 MiB menos |
| Quality-36pc | 6296 | 0,0099 | Mejor KLD que Q6_K-imx stock (0,0124) con 722 MiB menos |
| Compact-33pc | 5765 | 0,0131 | KLD similar a Q5_K_M-imx stock (0,0134) con 429 MiB menos |
| Nano-27pc | 4793 | 0,0291 | Mejor KLD que IQ4_XS-imx stock (0,0370) con 223 MiB menos |
| Pico-24pc | 4305 | 0,0579 | Mejor KLD que IQ3_M-imx stock (0,1019) con 43 MiB mas |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alulcinacion no cuantificado: no hay benchmarks de tareas ni evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento multilingue.
- La longitud de contexto no se declara de forma explicita; la configuracion recomendada (KV cache q5_1, draft cache q8_0) busca maximizarla, pero el valor nominal no se indica.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base TokenRhythm/NeoHorse-1-9B y la capa MTP de Qwen3.5-9B (mencionada en la model card) tengan condiciones compatibles.
- El modulo `mtp-lite32K` requiere llama.cpp b13009 o superior; en builds anteriores hay que usar la variante `mtp/`.
- La variante MTP no debe ejecutarse simultaneamente con un draft model DFlash o DSpark.
- Las metricas de calidad publicadas (PPL, KLD, RMS delta p, top-p) son frente a los logits BF16 del propio modelo base, no evaluaciones de tareas; no sustituyen a una evaluacion propia en el caso de uso concreto.
- El repo ocupa 101,9 GB en total; descargar solo el escalon y el modulo necesario.
- El modelo base tiene 9B de parametros; los escalones pequenos (Femto-21pc, Pico-24pc) presentan KLD de 0,1027 y 0,0579 respectivamente, con degradacion perceptible frente a los escalones altos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-9B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-9B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla del escalon mod 3: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
