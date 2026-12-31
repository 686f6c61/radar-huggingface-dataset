# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen
NemoChonk-Flash-422B-A24B-Preview-GGUF es la version cuantizada en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (tambien conocido como Mistral 5 Flash Preview), publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de arquitectura mixture-of-experts con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. El problema que resuelve es ofrecer capacidades de nivel frontera en tareas agneticas y de programacion con un coste computacional por token reducido gracias a su diseno MoE, y la version GGUF permite ejecutarlo en hardware mas modico que el requerido por los pesos nativos.

La relevancia de esta publicacion radica en que Xylolabs ofrece cuantizaciones calibradas con metodo imatrix que permiten bajar el modelo original (que exige configuraciones como 8xH100, 4xH200, 2xB200 o 2xB300) hasta ficheros de 91,7 GB en IQ1_S, con lo que puede ejecutarse en plataformas de 128 GB como DGX Spark o Apple Mac Studio de 256 GB. El modelo base soporta entrada multimodal de texto e imagen, una ventana de contexto de hasta 1 millon de tokens y tres niveles de esfuerzo de razonamiento (low, high y max).

Con 99.673 descargas y actualizacion el 29 de diciembre de 2026, esta ficha recoge las especificaciones del modelo cuantizado, las metricas de fidelidad frente a la referencia nativa MXFP4+BF16 y los requisitos de hardware recomendados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), tipo transformer, diseno Mistral 5 / NemoChonk |
| Parametros totales | 422.234.747.987 (422,1 B) |
| Parametros activos | 24,1 B |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en GGUF varia segun cuantizacion (64K a 256K segun la tabla del autor) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | GGUF (multiples ficheros por cuantizacion, formato de 4 partes por ejemplo en IQ3_XXS) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura mixture-of-experts con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token. Segun la model card del modelo original incluida en esta ficha, fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262.000 tokens. El modelo acepta entrada multimodal (texto e imagen) y produce texto, con un mecanismo de esfuerzo de razonamiento en tres niveles (low, high, max, siendo high el valor por defecto).

Xylolabs publica cuantizaciones calibradas con imatrix del checkpoint `9f04c09b04` del modelo base. Las metricas de fidelidad frente a la referencia nativa MXFP4 + BF16 GGUF se calculan con `llama-perplexity` sobre 160x512 tokens de WikiText-2, Mistral v15 chat y texto reservado. Los resultados publicados por el autor son: MXFP4_MOE con 0,00255 de KL media y 98,20% de top-1; Q3_K_XL con 0,07063 y 91,50%; IQ3_XXS con 0,12602 y 88,16%; IQ2_XS con 0,47461 y 75,97%; IQ2_XXS con 0,69238 y 70,43%; IQ1_M con 0,84132 y 67,83%; e IQ1_S con 1,13488 y 62,11%. No se dispone de informacion sobre composicion exacta del dataset de entrenamiento, datos de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con tres niveles configurables de esfuerzo (`reasoning_effort` en low, high, max; por defecto high).
- Programacion y tareas agneticas, con enfasis declarado por el autor en uso de herramientas multi-paso y tareas de horizonte largo.
- Soporte de tool calling / function calling en el modelo base, si bien la model card cuantizada no documenta detalles adicionales de la plantilla.
- Entrada multimodal (texto e imagen) en el modelo base; las cuantizaciones GGUF publicadas son de pesos de texto, no se detalla el soporte de vision en el formato cuantizado.
- Ventana de contexto de hasta 1 millon de tokens en el modelo base, reducida en las cuantizaciones GGUF a 64K, 128K o 256K segun la tabla de hardware del autor.
- Plantilla de chat incluida en todos los ficheros GGUF (corregida el 28 y 29 de diciembre de 2026), con soporte de `--jinja` y fichero `chat_template.jinja`.
- No dispone de modo sin thinking: pasar `none` como `reasoning_effort` equivale a `low`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Copiloto de programacion en IDE: el modelo base esta optimizado para cargas de codigo y agentes, con 24,1B activos por token, lo que reduce latencia frente a densos de 400B. Su ventana de hasta 1M tokens en el original permite indexar repositorios completos; en GGUF se limita a 64K-256K segun la cuantizacion elegida.
- Agentes multi-paso con uso de herramientas: la combinacion de tool calling y `reasoning_effort=max` encaja en tareas de largo horizonte, con la salvedad de que no existe modo sin thinking y cada respuesta consume presupuesto de razonamiento.
- Analisis de documentos extensos: los 256K de contexto del firmware IQ1_M o MXFP4_MOE permiten ingerir informes largos o contratos enteros en una sola pasada, evitando troceado y recuperacion.
- Asistentes conversacionales empresariales: la plantilla de chat Mistral v15 incluida y los modos low/high permiten ajustar tiempo de respuesta frente a precision por peticion.
- Evaluacion comparativa de cuantizaciones en I+D: el autor publica KL media y top-1 por cuantizacion (de 0,00255 a 1,13488), lo que permite a investigadores medir el compromiso calidad/tamano antes de desplegar.
- Despliegue en hardware de borde con gran capacidad: la cuantizacion IQ1_M de 104,6 GB cabe en DGX Spark de 128 GB con contexto de 256K, adecuada para prototipos en laboratorio o entornos con restricciones de red.
- Tareas multimodales sobre el modelo base (no sobre la cuantizacion GGUF): clasificacion o respuesta a preguntas sobre imagenes junto con texto, siempre en servidores con los requisitos del modelo original.

## Benchmarks y rendimiento
El autor no reporta benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Publica, en su lugar, metricas de fidelidad de cada cuantizacion frente a la referencia MXFP4 + BF16 GGUF:

| Cuantizacion | Tamano total | Pesos | KL media | Top-1 |
|---|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 231,8 GB | 0,00255 | 98,20% |
| Q3_K_XL | 196,70 GB | 195,1 GB | 0,07063 | 91,50% |
| IQ3_XXS | 175,21 GB | 173,6 GB | 0,12602 | 88,16% |
| IQ2_XS | 138,22 GB | 136,6 GB | 0,47461 | 75,97% |
| IQ2_XXS | 120,30 GB | 118,7 GB | 0,69238 | 70,43% |
| IQ1_M | 104,62 GB | 103,0 GB | 0,84132 | 67,83% |
| IQ1_S | 91,70 GB | 90,5 GB | 1,13488 | 62,11% |

Medicion con `llama-perplexity`, 160x512 tokens, sobre WikiText-2, Mistral v15 chat y texto reservado. El detalle por corpus esta en BENCHMARKS.md y accuracy-by-size.csv.

## Requisitos de hardware
- Configuracion recomendada por el autor segun memoria disponible:

| Memoria | Fichero | Contexto |
|---|---|---:|
| 128 GB (DGX Spark) | IQ1_M (104,6 GB) | 256K |
| 141 GB (H200) | IQ2_XS (138,2 GB) | 64K |
| 180 GB (B200) o Mac Studio de 256 GB | IQ3_XXS (175,2 GB) | 128K |
| 288 GB (B300) o superior | MXFP4_MOE (233,3 GB) | 256K |

- El modelo original requiere 8xH100, 4xH200, 2xB200 o 2xB300; las cuantizaciones GGUF permiten ejecutarlo en una unica maquina con capacidad de memoria unificada o VRAM suficiente.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 48-96 GB; las opciones minimas pasan por DGX Spark (128 GB), Mac Studio con 256 GB o GPUs de centro de datos con 141 GB o mas.
- Despliegue: llama.cpp b13445 o superior con `llama-server`, `-ngl 99 -fa on -fit off`. Ejemplo del autor: `llama-server -m IQ3_XXS/NemoChonk-Flash-422B-A24B-Preview-IQ3_XXS-00001-of-00004.gguf -ngl 99 -fa on -fit off -c 32768`.
- Descarga con `hf download` incluyendo el patron de la cuantizacion deseada, p. ej. `--include 'IQ3_XXS/*'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de espacio en disco: repo total de 1061,4 GB; conviene descargar solo la cuantizacion objetivo.

## Comparativa con modelos similares
No se dispone de informacion detallada sobre modelos comparables publicada junto a esta ficha. El autor solo declara que el modelo base "iguala el rendimiento frontera de otros modelos abiertos de nivel frontera" y destaca que su numero total de parametros (422,1B) es menor que el de alternativas de la misma categoria, sin nombrarlas ni aportar cifras.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview) | 422,1 B | 24,1 B | 1M (nativo) | Mistral 5 Ecosystem Open-Weight License | no disponible para terceros en esta ficha |
| Alternativas de nivel frontera abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun indica la model card.
- No existe modo sin razonamiento: pasar `none` a `reasoning_effort` equivale a `low`, por lo que todas las respuestas consumen tokens de thinking.
- Los tokens de thinking pueden agotar presupuesto en tareas simples; conviene ajustar `reasoning_effort` segun el caso.
- Alucinaciones y sesgos: no se publican metrics de seguridad, sesgo ni evaluaciones de alucinacion en la informacion disponible.
- Idiomas soportados no documentados en esta ficha.
- Licencia Mistral 5 Ecosystem Open-Weight License: requiere revisar LICENSE.md y NOTICE para condiciones de uso comercial y redistribucion antes de produccion.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la fidelidad: top-1 cae por debajo del 68% en IQ1_M y al 62,11% en IQ1_S; no recomendables para tareas sensibles a precision.
- La model card reporta que los ficheros carecian de plantilla de chat hasta el 28-29 de diciembre de 2026, lo que causaba respuestas sin terminacion; si se descargo antes de esas fechas, conviene volver a bajar la primera parte o usar `--jinja --chat-template-file chat_template.jinja`.
- El soporte multimodal (entrada de imagen) no esta documentado en esta version GGUF; asumir solo texto.
- Contexto reducido en la practica: aunque el modelo base llega a 1M tokens, las cuantizaciones GGUF solo verifican 64K-256K segun la memoria disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/accuracy-by-size.csv
- chat_template.jinja: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/chat_template.jinja
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/NOTICE
