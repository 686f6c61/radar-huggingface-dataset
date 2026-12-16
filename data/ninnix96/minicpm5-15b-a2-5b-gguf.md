# Ninnix96/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y 2.500 millones activos por token. Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario Ninnix96 bajo la receta "antirez", un esquema de cuantizacion mixta que combina Q4_K, MXFP4, Q8_0 y F32 para reducir el peso del modelo a 8,41 GiB manteniendo una fidelidad alta respecto al BF16 original.

El modelo base resuelve el problema de desplegar un MoE de 15B en hardware con recursos limitados: al activar solo 2,5B parametros por token, la inferencia es mas rapida que la de un modelo denso de tamano equivalente, y la cuantizacion mixta preserva las capas sensibles (atencion, embeddings, expertos compartidos) en Q8_0 mientras comprime los expertos enrutados. Su relevancia actual radica en la combinacion de contexto largo (524.288 tokens), licencia Apache 2.0 permisiva y un formato GGUF compatible con llama.cpp para despliegue en CPU y GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa + 27 capas MoE) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q4_K, MXFP4, Q8_0, F32 (cuantizacion mixta); BF16 disponible en el modelo base |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Q4K-MXFP4-Q8 de 8,41 GiB); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con una capa densa inicial seguida de 27 capas MoE. Cada capa MoE dispone de 160 expertos enrutados, de los cuales se activan 16 por token, mas un experto compartido adicional. Esta configuracion da lugar a los 15B parametros totales con solo 2,5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 15B.

La cuantizacion publicada emplea la receta "antirez": los expertos enrutados usan Q4_K para las proyecciones gate/up (54 tensores) y MXFP4 para la proyeccion down (27 tensores); los expertos compartidos, MLP denso, atencion, embeddings y cabeza de salida se mantienen en Q8_0 (226 tensores); routers, normalizaciones y sesgos permanecen en F32 (111 tensores). Se cuantizo directamente desde el BF16 de bartowski con llama.cpp v1.2.0 y una imatrix v6 de calibracion (550 chunks x 512 tokens con cobertura completa de expertos). El encoder nativo MXFP4 de llama.cpp ignora los pesos de importancia, por lo que el ajuste con imatrix se aplica solo a las proyecciones gate/up. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades propias de un LLM de proposito general; no hay benchmarks publicados en la informacion disponible que las cuantifiquen).
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Inferencia eficiente por activacion dispersa de expertos (2,5B activos de 15B totales).
- Compatible con llama.cpp: llama-cli para chat interactivo y llama-server para despliegue como API HTTP.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 524.288 tokens, manteniendo el contexto de la sesion sin truncar.
- Procesamiento de documentos largos: analisis y resumen de informes, contratos o articulos de gran extension en una sola pasada, aprovechando el contexto de 524k tokens y el bajo coste por token del MoE.
- Despliegue en servidor local con llama-server: exposicion del modelo como endpoint HTTP en una maquina con GPU de consumo o CPU, gracias al GGUF de 8,41 GiB y la licencia Apache 2.0.
- Asistente de codigo en ingles y chino: generacion y explicacion de codigo en entornos de desarrollo para equipos que trabajan en ambos idiomas.
- Chat interactivo en estacion de trabajo: uso con llama-cli en contextos de 8192 tokens para prototipado rapido sin infraestructura dedicada.
- Investigacion sobre cuantizacion MoE: el archivo sirve como referencia reproducible de la receta antirez, con metricas de KL, PPL y coincidencia top-1 frente al BF16.
- Aplicaciones con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de validacion de la cuantizacion frente al BF16:

| Modelo | Tamano | BPW | KL ↓ | Mismo top token ↑ | ln PPL ↓ | PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 27,97 GiB | 16,01 | — | — | 2,24779 | 9,4668 |
| Q4K-MXFP4-Q8 | 8,41 GiB | 4,82 | 0,03343 | 91,52% | 2,26850 | 9,6649 |

Medido con llama-perplexity en CPU sobre los primeros 8 chunks del test de WikiText-2 con contexto de 512 tokens. La cuantizacion eligio el mismo top token que BF16 en 1.867 de 2.040 predicciones (91,52%). El incremento de perplejidad respecto al BF16 es de 0,1981 puntos (9,6649 frente a 9,4668).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GiB para los pesos en Q4K-MXFP4-Q8, mas la cache KV; con contexto de 8192 tokens el consumo total se situa en torno a 9-10 GiB segun la implementacion.
- GPU recomendadas: cualquier GPU con 10-12 GiB de VRAM o mas (RTX 3080 12GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). El modelo tambien puede ejecutarse en CPU, como demuestran las mediciones de llama-perplexity en CPU de la model card.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GiB de VRAM para el archivo Q4K-MXFP4-Q8; el BF16 (27,97 GiB) requiere GPUs de 32 GiB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, version v1.2.0 o posterior por el soporte de MXFP4), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Q4K-MXFP4-Q8) | 15B | 2,5B | 524.288 | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B (BF16, bartowski) | 15B | 2,5B | 524.288 | Apache 2.0 | GGUF BF16 |
| MiniCPM5-15B-A2.5B (original OpenBMB) | 15B | 2,5B | 524.288 | Apache 2.0 | safetensors (formato original) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse principalmente en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino como idiomas soportados; el contexto maximo de 524.288 tokens no ha sido validado en la model card de la cuantizacion (las pruebas de perplejidad usan contexto de 512 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: la cuantizacion mixta Q4K-MXFP4-Q8 introduce una perdida de perplejidad de 0,1981 puntos frente al BF16 y una coincidencia top-1 del 91,52%; el encoder MXFP4 nativo de llama.cpp ignora los pesos de importancia, por lo que la calidad depende de la imatrix aplicada solo a gate/up. El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria. Requiere llama.cpp v1.2.0 o posterior para soportar MXFP4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Ninnix96/MiniCPM5-15B-A2.5B-GGUF
- Archivo Q4K-MXFP4-Q8: https://huggingface.co/Ninnix96/MiniCPM5-15B-A2.5B-GGUF/resolve/main/MiniCPM5-15B-A2.5B-Q4K-MXFP4-Q8.gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- BF16 de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/blob/main/MiniCPM5-15B-A2.5B-bf16.gguf
- Imatrix de calibracion: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/blob/main/MiniCPM5-15B-A2.5B-imatrix.gguf
- llama.cpp v1.2.0: https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0
- Coleccion receta antirez: https://huggingface.co/collections/Ninnix96/antirezs-moe-recipe
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
