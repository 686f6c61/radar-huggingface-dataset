# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados en formato GGUF pensada para su uso con llama.cpp y ecosistemas compatibles. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 34.660.610.688 parametros totales, del que se activa una fraccion por token (el sufijo A3B sugiere aproximadamente 3.000 millones de parametros activos).

La relevancia de esta publicacion reside en la escalera de cuantizaciones ofrecida, que abarca desde IQ2_M (11,523 GB) hasta Q8_0 (36,845 GB), con metricas de divergencia KL frente al modelo BF16 de referencia. Esto permite a desarrolladores con recursos de VRAM limitados elegir un compromiso concreto entre tamano y fidelidad, con datos objetivos de perdida (KL medio, KL en wiki, KL en chat y KL en held-out) para cada nivel.

El modelo base esta publicado bajo licencia Apache 2.0 y declara soporte para ingles y coreano. La cuantizacion se ha realizado con tecnicas de Full-Hessian Block-OBS e Intra-Block GPTQ, e incluye ficheros con metadatos imatrix. La fecha de creacion del repositorio es 2026-11-14 y la ultima actualizacion 2026-12-08.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones (inferido del sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 34.660 millones de parametros totales. El sufijo A3B del nombre indica que se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: se emplean Full-Hessian Block-OBS e Intra-Block GPTQ para generar pesos de precision mixta. La model card documenta una actualizacion del 2026-12-08 en la que se mejoro Q8_0 con salida BF16 y proyecciones densas para lograr monotonicidad estricta en las tres particiones de evaluacion, y se regeneraron Q8_0, Q6_K e IQ3_XXS mediante un proceso de dos pasadas. Los ficheros incluyen metadatos imatrix.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.6, aunque no se detallan en la informacion disponible.
- Soporte multilingue limitado a ingles y coreano segun los metadatos declarados.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en entornos con VRAM limitada: la variante IQ2_M (11,523 GB) permite ejecutar un modelo MoE de 34.660 millones de parametros totales en GPUs de consumo con 12-16 GB, a costa de un KL medio de 0,141775.
- Inferencia en servidor con llama.cpp: la variante Q4_K_M (22,123 GB) ofrece un KL medio de 0,014858 y encaja en GPUs de 24 GB, siendo adecuada para servicios de generacion de texto en produccion con un equilibrio razonable entre calidad y memoria.
- Evaluacion de compromiso calidad/tamano: las metricas KL por particion (wiki, chat, held-out) permiten seleccionar la cuantizacion segun el dominio de la aplicacion; por ejemplo, para uso conversacional la columna Chat KL muestra que Q2_K (0,071933) degrada menos en chat que en held-out (0,171652).
- Prototipado local de asistentes en ingles y coreano: el modelo declara soporte para ambos idiomas, lo que lo hace util para pruebas de conversacion multilingue en estaciones de trabajo con una sola GPU.
- Fine-tuning o experimentacion con llama.cpp: los ficheros GGUF con imatrix permiten reproducir evaluaciones y comparar tecnicas de cuantizacion en pipelines de investigacion.
- Distribucion de modelos en entornos air-gapped: al ser ficheros GGUF autocontenidos, se pueden desplegar sin dependencias de frameworks de servido complejos, usando llama-cli o llama-server.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente al modelo BF16 de referencia (evaluado con `-ngl 99` y KL propio de 0,000000) en tres particiones de texto con igual peso: wiki, chat y held-out.

| Cuantizacion | Tamano (GB) | KL medio | KL wiki | KL chat | KL held |
|---|---:|---:|---:|---:|---:|
| IQ2_M | 11,523 | 0,141775 | 0,134445 | 0,086403 | 0,204478 |
| Q2_K | 12,291 | 0,117136 | 0,107824 | 0,071933 | 0,171652 |
| IQ3_XXS | 13,211 | 0,081447 | 0,068922 | 0,043709 | 0,131711 |
| Q3_K_M | 16,839 | 0,035828 | 0,030494 | 0,022506 | 0,054484 |
| IQ4_XS-Q8_0 | 19,536 | 0,019853 | 0,017360 | 0,012276 | 0,029922 |
| Q4_K-Q8_0 | 20,543 | 0,018408 | 0,015488 | 0,011777 | 0,027959 |
| Q4_K_M | 22,123 | 0,014858 | 0,012551 | 0,011227 | 0,020796 |
| Q5_K_M | 26,456 | 0,008724 | 0,007332 | 0,006504 | 0,012336 |
| Q6_K | 29,308 | 0,006908 | 0,006163 | 0,004780 | 0,009782 |
| Q8_0 | 36,845 | 0,004220 | 0,003856 | 0,003284 | 0,005521 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 12 GB para IQ2_M hasta aproximadamente 37 GB para Q8_0, segun el tamano de fichero indicado en la model card (el consumo real anade overhead de contexto y de la libreria).
- GPU recomendadas: para IQ2_M y Q2_K, GPUs de consumo con 12-16 GB (por ejemplo, RTX 4070 Ti o RTX 4080); para Q4_K_M y Q4_K-Q8_0, GPUs de 24 GB (RTX 4090, A10G, L4); para Q6_K y Q8_0, GPUs de 32-48 GB (A100 40 GB, L40S, H100).
- Cabe en GPU de consumo: si, las variantes IQ2_M, Q2_K y potencialmente IQ3_XXS en GPUs de 12-16 GB; Q4_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, herramientas del ecosistema como Ollama o interfaces basadas en llama-cpp-python. La etiqueta "endpoints_compatible" sugiere integracion con servicios de endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-GGUF | 34.660.610.688 | No disponible | Apache 2.0 | GGUF | Cuantizaciones de 11,5 a 36,8 GB con KL documentado |
| Qwen/Qwen3.6-35B-A3B (base) | 34.660.610.688 | No disponible | Apache 2.0 | Safetensors (presumiblemente) | Modelo de referencia BF16 |
| Otras cuantizaciones GGUF del mismo base | No disponible | No disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al modelo BF16; incluso Q8_0 presenta un KL medio de 0,004220, y las variantes de 2-3 bits superan un KL medio de 0,08, lo que puede degradar tareas sensibles.
- El soporte de idiomas declarado se limita a ingles y coreano; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- La longitud de contexto no esta documentada en esta ficha; debe consultarse la model card del modelo base antes de usarlo en produccion con contextos largos.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Qwen/Qwen3.6-35B-A3B para confirmar compatibilidad en uso comercial.
- El repositorio tiene 0 likes y 11.062 descargas en el momento de la consulta; se recomienda validar la calidad de las cuantizaciones en el caso de uso concreto antes de adoptarlas.
- Las metricas KL se han calculado frente a un GGUF BF16 del mismo modelo, no frente al modelo original en safetensors, lo que puede introducir diferencias respecto a la referencia oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
