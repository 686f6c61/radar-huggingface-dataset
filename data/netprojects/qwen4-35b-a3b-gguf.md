# netprojects/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, desarrollada por NetProjects para su uso con llama.cpp. El modelo original procede del equipo Qwen (Alibaba) y se distribuye bajo licencia Apache 2.0. La nomenclatura "35B-A3B" indica un modelo de arquitectura MoE con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, si bien el recuento real reportado en safetensors asciende a 56.376.690.560 parámetros totales. Es un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imágenes como entrada.

La relevancia de esta publicación radica en el trabajo de cuantización: cada tensor recibe un tipo de cuantización propio, asignando más bits a las capas sensibles y menos a las que no lo son, siguiendo el esquema dinámico de Unsloth adaptado a los pesos BF16 e importance matrix propios de NetProjects. Cada archivo se compara contra una build estándar de llama-quantize del mismo tipo para justificar su publicación, con métricas de divergencia KL (KLD) y coincidencia del token más probable frente a Q8_0.

La colección cubre desde IQ2_M (27,1 GB) hasta Q8_0 (60,0 GB), con Q4_K_XL marcado como recomendado (38,8 GB, KLD 0,0236). Todos los archivos se actualizaron el 8 de diciembre de 2026 para incorporar los nuevos pesos MTP (multi-token prediction) que Qwen publicó el 7 de diciembre de 2026, y se acompañan de un proyector multimodal mmproj en BF16 de 0,9 GB que funciona con todos ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con atención lineal y hyper-connections (según los tensores mencionados en la model card) |
| Parametros totales | 56.376.690.560 (dato real de safetensors); nombre comercial 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa -c 32768) |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención lineal y hyper-connections, según se desprende de los tensores que la model card indica mantener en Q8_0 en las cuantizaciones más agresivas (atención, atención lineal, experto compartido e hyper-connections). Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La innovación destacable de esta publicación es el proceso de cuantización por tensor: se convirtió BF16 GGUF desde los safetensors oficiales, se calculó una importance matrix propia sobre texto general de calibración (300 × 512 tokens) y se aplicó el layout dinámico de Unsloth leído desde las cabeceras de sus archivos, combinándolo con el BF16 e imatrix propios mediante llama.cpp estándar. En IQ2_M, Q2_K_XL y Q3_K_XL se mantienen en Q8_0 los pesos por los que pasa cada token. Los archivos incorporan además los pesos MTP (multi-token prediction) publicados por Qwen el 7 de diciembre de 2026.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en Hugging Face).
- Entrada multimodal image-text-to-text: descripción y comprensión de imágenes mediante el proyector mmproj.
- Tool calling / function calling: cada archivo se validó con una llamada a herramienta antes de subirse.
- Razonamiento multi-step y uso como agente: la presencia de pesos MTP sugiere soporte de decodificación especulativa multi-token.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información proporcionada).
- Integración con llama.cpp mediante plantilla Jinja (--jinja) y servidor llama-server.

## Casos de uso

- Asistente conversacional local: desplegado con llama-server, el modelo gestiona diálogos multi-turno en una máquina de gama alta con GPU única, sin depender de APIs externas.
- Descripción y análisis de imágenes: gracias al proyector mmproj, se puede usar para alt-text automático, moderación de contenido visual o extracción de información de capturas y documentos escaneados.
- Agentes con tool calling: la validación explícita de llamadas a herramienta permite integrarlo en flujos de automatización que consultan APIs, bases de datos o servicios internos.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, es adecuado para equipos que no pueden enviar código a servicios en la nube.
- Prototipado en estaciones de trabajo con una sola GPU: la variante Q4_K_XL (38,8 GB) cabe en GPUs de 48 GB y permite iterar sin infraestructura de clúster.
- Evaluación de cuantizaciones: la tabla de KLD y coincidencia de token permite a investigadores elegir el compromiso óptimo tamaño/calidad para sus pipelines.
- Despliegue en Apple Silicon: las builds LayerFit MLX del mismo autor (2,5 a 8 bits) cubren el caso de equipos Mac con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta métricas de fidelidad de cuantización frente a Q8_0:

| Archivo | Tamano | KLD | Mismo token top | Build estandar (tipo: tamano, KLD) | Reduccion KLD |
|---|---|---|---|---|---|
| IQ2_M | 27,1 GB | 0,0964 | 87,5% | IQ2_M: 23,8 GB, 0,3892 | 75% |
| Q2_K_XL | 28,0 GB | 0,0879 | 87,7% | Q2_K: 25,2 GB, 1,1871 | 93% |
| IQ3_XXS | 28,7 GB | 0,0673 | 89,1% | IQ3_XXS: 25,8 GB, 0,2075 | 68% |
| Q3_K_XL | 30,9 GB | 0,0514 | 91,0% | Q3_K_M: 29,0 GB, 0,7454 | 93% |
| Q4_K_M | 37,7 GB | 0,0275 | 93,6% | Q4_K_M: 36,0 GB, 0,0579 | 53% |
| Q4_K_XL (recomendado) | 38,8 GB | 0,0236 | 93,8% | Q4_K_M: 36,0 GB, 0,0581 | 59% |
| Q5_K_XL | 41,9 GB | 0,0183 | 94,8% | Q5_K_M: 40,9 GB, 0,0292 | 37% |
| Q6_K_XL | 44,5 GB | 0,0157 | 95,4% | Q6_K: 51,1 GB, 0,0187 | 16% |
| Q8_0 | 60,0 GB | 0,0124 | 95,4% | build estandar | — |

KLD = divergencia KL media frente a los logits de Q8_0 sobre texto de calibración reservado (llama-perplexity, 16 × 512 tokens); menor es más fiel al original.

## Requisitos de hardware

- VRAM estimada: desde unos 27-28 GB para las variantes de 2-3 bits hasta 60 GB para Q8_0; el recomendado Q4_K_XL requiere unos 39 GB solo de pesos, más overhead de contexto KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para Q8_0 y Q6_K_XL; RTX 4090 (24 GB) no cabe ninguna variante completa, ni siquiera IQ2_M (27,1 GB), salvo con offload parcial a RAM.
- Consumer GPU: no cabe en GPUs de 24 GB sin offload; en GPUs de 48 GB (RTX A6000, L40S) entra Q4_K_XL con margen ajustado.
- Despliegue: llama.cpp (llama-server, build b12974 probada), con soporte de plantilla Jinja y proyector mmproj; también disponible en MLX para Apple Silicon mediante las builds LayerFit del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con 3B activos, el coste por token es inferior al de un denso de 56B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (NetProjects GGUF) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF, MLX LayerFit | Cuantización dinámica por tensor con imatrix propia |
| Qwen4-35B-A3B (Unsloth GGUF) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF | Layout dinámico de referencia; NetProjects reutiliza su esquema |
| Qwen4-35B-A3B (original BF16) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Safetensors en HF | Pesos completos; requiere ~113 GB en BF16 |

No se dispone de datos de benchmarks que permitan comparar rendimiento de tareas frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben evaluarse por separado en el modelo original de Qwen.
- Riesgo de alucinación inherente a los modelos generativos; las cuantizaciones de 2-3 bits (KLD entre 0,05 y 0,10) se alejan más del modelo original y pueden aumentar la degradación en tareas sensibles.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción en castellano.
- Longitud de contexto no confirmada; el ejemplo oficial usa 32768 tokens, pero no se garantiza como máximo.
- Aunque la licencia es Apache 2.0, la model card indica que NetProjects no está afiliado a Alibaba ni al equipo Qwen; el uso comercial debe atenerse a los términos del modelo original.
- Las cuantizaciones de 2-3 bits mantienen en Q8_0 los pesos críticos, pero su fidelidad (87-91% de coincidencia de token top) implica divergencias medibles frente a Q8_0 en generación libre.
- El tamaño del repositorio (774,1 GB) obliga a descargar archivos individuales, no el repo completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Builds MLX LayerFit 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Builds MLX LayerFit 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Builds MLX LayerFit 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Builds MLX LayerFit 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Builds MLX LayerFit 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Builds MLX LayerFit 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Sitio del autor: https://netprojects.com
