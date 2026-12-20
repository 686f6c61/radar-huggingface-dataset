# RESMP-DEV/LFM2.5-2.6B-MLX-GPTQ-MXFP4

## Resumen

LFM2.5-2.6B-MLX-GPTQ-MXFP4 es una conversion cuantizada en formato MXFP4 del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario RESMP-DEV. Se trata de un checkpoint de generacion de texto de 2,6 mil millones de parametros, orientado a despliegue en Apple Silicon mediante la libreria MLX, que aplica GPTQ con calibracion por activaciones sobre 166 capas lineales en lugar de un redondeo ingenuo.

El valor diferencial de esta ficha es la metodologia de cuantizacion: el autor reporta una perplejidad en WikiText-2 de 48,4551 frente a 48,3791 del modelo BF16 original (una degradacion del 0,157%), muy por debajo del 14,50% que obtiene un repack MXFP4 por redondeo directo. El checkpoint conserva la cabeza de salida y los embeddings en BF16 y usa escalas E8M0 nativas, una por cada 32 pesos.

Es relevante porque demuestra que la cuantizacion de 4 bits con calibracion puede acercarse al modelo original en modelos pequenos, habilitando inferencia local en equipos Apple con memoria unificada limitada. No obstante, los benchmarks publicados muestran caidas notables frente a la referencia de Liquid (por ejemplo, 26,67% frente a 51,87% en AIME25), lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (modelo base LiquidAI/LFM2.5-2.6B); detalles de arquitectura interna no disponibles en la informacion proporcionada |
| Parametros totales | 2,6B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1) con escalas E8M0, una por cada 32 pesos; GPTQ calibrado con 166 capas lineales cuantizadas; embeddings y cabeza de salida en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (tensores block-scaled nativos de MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint LiquidAI/LFM2.5-2.6B, no un entrenamiento nuevo. La cuantizacion se realizo con GPTQ secuencial: las 166 capas lineales se resolvieron una a una usando Hessianos de activacion y busqueda nativa de escalas E8M0, con amortiguacion (damping) de 0,01 y un mecanismo de respaldo sin regresion. La calibracion empleo 128 ventanas disjuntas de 1.024 tokens, 131.072 tokens en total, con semilla 17. No se aplicaron sesgos empaquetados.

La arquitectura subyacente corresponde a LFM2, el modelo base de LiquidAI, cuyos detalles internos (tipo de atencion, capas, etc.) no se especifican en la informacion disponible. El checkpoint usa tensores block-scaled nativos de MLX y se ejecuta con MLX y mlx-lm en Apple Silicon. Para la campana de calidad en CUDA, los tensores calibrados se de-cuantizaron exactamente, se restauraron al layout de convolucion LFM2 de Hugging Face, se almacenaron en BF16 y se sirvieron con vLLM 0.26.0.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline text-generation.
- Razonamiento matematico evaluado en AIME25 (26,67% en esta conversion).
- Seguimiento de instrucciones evaluado en IFBench (47,33%).
- Generacion de codigo evaluada en LiveCodeBench v6 (51,47%).
- Tool calling / function calling evaluado con BFCL v4 en 20 categorias ejecutables localmente (43,06%).
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint usa tensores MXFP4 nativos de MLX y se ejecuta con mlx-lm, lo que permite desplegar un modelo de 2,6B en equipos con memoria unificada moderada sin GPU dedicada.
- Asistentes conversacionales en ingles: el pipeline es text-generation y conversational, adecuado para chatbots de proposito general en entornos de escritorio o prototipado.
- Generacion de codigo asistida en local: con un 51,47% en LiveCodeBench v6, puede usarse como autocompletado o generador de fragmentos en editores y scripts de desarrollo.
- Integracion en pipelines con tool calling: las 20 categorias ejecutables de BFCL v4 indican soporte de llamadas a funciones, util para agentes que consultan APIs locales.
- Evaluacion y experimentacion con cuantizacion: el checkpoint incluye recibos de integridad y scripts reproducibles, por lo que sirve como referencia para estudiar GPTQ frente a RTN en formatos MXFP4.
- Despliegue en servidores CUDA con vLLM: el autor reporta 1.410,6 tokens de salida por segundo agregados en una RTX PRO 6000 Blackwell con ocho peticiones concurrentes de 64 tokens, tras de-cuantizar a BF16.

## Benchmarks y rendimiento

| Benchmark | Ambito | GPTQ MXFP4 | Referencia publicada por Liquid |
|---|---:|---:|---:|
| AIME25 | 30 problemas x 4 muestras | 26,67% | 51,87% |
| IFBench | 300 ejemplos | 47,33% | 59,17% |
| BFCL v4 | 20 categorias ejecutables; 4.906 ejemplos puntuados | 43,06% | 56,88% |
| LiveCodeBench v6 | 1.055 problemas | 51,47% | 59,41% |

| Comprobacion de calidad | Perplejidad | Relativo a BF16 |
|---|---:|---:|
| BF16 original | 48,3791 | linea base |
| MXFP4 RTN nativo | 55,3957 | +14,50% |
| GPTQ MXFP4 | 48,4551 | +0,157% |

Notas de evaluacion: AIME25 e IFBench usan el harness Liquid OpenBench con temperatura 0,6, 32.768 tokens maximos de salida y semilla local 42. La puntuacion de BFCL es el parcial oficial del harness y excluye `web_search_base` y `web_search_no_snippet` por falta de credenciales de SerpAPI; la referencia de Liquid si incluye esas categorias. Multi-IF esta en reevaluacion y no se reporta como puntuacion final.

## Requisitos de hardware

- El repositorio ocupa 1,8 GB, lo que da una referencia del tamano de los pesos cuantizados; la VRAM exacta no esta disponible.
- Inferencia nativa en Apple Silicon con MLX y mlx-lm; no se especifican modelos concretos de Mac compatibles.
- En CUDA, el autor evaluo con vLLM 0.26.0 tras de-cuantizar a BF16 en una RTX PRO 6000 Blackwell, con 1.410,6 tokens/s agregados en ocho peticiones concurrentes de 64 tokens.
- No se reportan requisitos para GPU de consumo como RTX 4090 ni opciones con llama.cpp, Ollama o TGI.
- El formato MXFP4 block-scaled es nativo de MLX; el rendimiento empaquetado en CUDA no esta medido (la prueba CUDA uso acumulacion BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-MLX-GPTQ-MXFP4 (esta ficha) | 2,6B | no disponible | AIME25 26,67%; IFBench 47,33%; BFCL v4 43,06%; LiveCodeBench v6 51,47% | lfm1.0 | Hugging Face, MLX |
| LiquidAI/LFM2.5-2.6B (BF16 original) | 2,6B | no disponible | AIME25 51,87%; IFBench 59,17%; BFCL v4 56,88%; LiveCodeBench v6 59,41% | lfm1.0 | Hugging Face |
| MXFP4 RTN nativo (control del autor) | 2,6B | no disponible | Perplejidad WikiText-2 55,3957 (+14,50% frente a BF16) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de rendimiento frente a la referencia de Liquid en todos los benchmarks reportados: AIME25 baja de 51,87% a 26,67% y LiveCodeBench v6 de 59,41% a 51,47%.
- Solo soporta ingles declarado; no hay evidencia de capacidades multilingues.
- La licencia lfm1.0 es "other"; deben revisarse sus terminos antes de uso comercial.
- El checkpoint es nativo de MLX; en CUDA requiere de-cuantizacion a BF16, por lo que no ofrece el ahorro de memoria ni el rendimiento de MXFP4 empaquetado.
- La evaluacion BFCL excluye dos categorias por falta de credenciales, por lo que la comparacion con la referencia no es exactamente equivalente.
- Multi-IF, IFStruct y otras filas de la release de Liquid estan incompletas o en reevaluacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son esperables en un modelo de 2,6B.
- El recuento de parametros no esta verificado y la longitud de contexto no se especifica.

## Enlaces

- Hugging Face: https://huggingface.co/RESMP-DEV/LFM2.5-2.6B-MLX-GPTQ-MXFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
