# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs para su uso con llama.cpp y entornos compatibles. El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta orientado a generacion de texto conversacional, con licencia MIT.

La relevancia de esta publicacion radica en que ofrece cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, acompanadas de metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite a desarrolladores elegir el compromiso entre tamano en disco y fidelidad de salida. Con 12.609 descargas y un repositorio de 85,9 GB, es una opcion practica para desplegar el modelo en GPUs de consumo y Apple Silicon.

La informacion disponible no incluye detalles sobre la arquitectura interna, datos de entrenamiento ni benchmarks estandar del modelo base; esta ficha se limita a los datos verificables de la publicacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en 24 GB+ o Apple Silicon) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base ornith-ai/Ornith-1.5-9B (transformer, MoE u otra), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo unico verificable es el recuento de parametros (8.953.803.264) y que el pipeline es text-generation con etiqueta conversational.

La contribucion tecnica de esta publicacion es la cuantizacion calibrada con imatrix del checkpoint base (referencia 489cb979) para llama.cpp. La model card reporta metricas de fidelidad frente a la referencia BF16 GGUF en WikiText-2 y en prosa reservada (held-out), lo que permite evaluar la perdida de calidad por nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con llama.cpp en GPUs de 24 GB o Apple Silicon con contexto de hasta 32K, adecuado para chatbots de escritorio sin dependencia de la nube.
- Prototipado en estaciones de trabajo: la cuantizacion Q4_K_M (5,78 GB) permite iterar rapido en una RTX 4090 o similar manteniendo un 92,09% de acuerdo top-1 con la referencia.
- Despliegue en entornos con memoria limitada: la variante Q2_K (3,91 GB) o Q3_K_M (4,74 GB) permite ejecutar el modelo en hardware modesto aceptando mayor divergencia (KL 0,312 y 0,139 respectivamente).
- Evaluacion de calidad de cuantizaciones: las metricas de KL y top-1 publicadas sirven para seleccionar la cuantizacion optima segun presupuesto de VRAM y tolerancia a perdida de fidelidad.
- Servicio de generacion de texto via API compatible con endpoints: el tag endpoints_compatible facilita integrarlo en backends tipo servidor de inferencia.
- Generacion de prosa y resumenes en local: el modelo base esta orientado a texto conversacional y las cuantizaciones altas (Q6_K, Q8_0) preservan mas del 96% de acuerdo top-1, aptas para tareas de redaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta metricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,91 GB | 0,312257 | 76,89% | 0,303031 | 77,53% |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95% | 0,128388 | 85,04% |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04% | 0,046336 | 90,92% |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50% | 0,038525 | 91,46% |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09% | 0,033990 | 92,08% |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40% | 0,010532 | 95,75% |
| Q6_K | 7,56 GB | 0,012215 | 96,14% | 0,005495 | 96,75% |
| Q8_0 | 9,79 GB | 0,005353 | 97,90% | 0,002106 | 98,13% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 4 GB (Q2_K) hasta aproximadamente 10 GB (Q8_0) para los pesos, mas el espacio de contexto KV.
- La model card indica que cabe en GPUs de 24 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto usando Ornith-1.5-9B-Q8_0.gguf.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con Q8_0 y contexto amplio; en tarjetas de 8-12 GB con cuantizaciones Q2_K a Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere soporte para endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base ornith-ai/Ornith-1.5-9B en BF16, frente al cual estas cuantizaciones ofrecen menor tamano (3,91-9,79 GB) a cambio de una perdida de fidelidad medible en KL y top-1.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-9B-GGUF (esta publicacion) | 8,95B | hasta 32K | MIT | GGUF |
| ornith-ai/Ornith-1.5-9B (base) | 8,95B | no disponible | MIT (segun modelo base) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modelo base no reporta evaluaciones de factualidad.
- Limitaciones de contexto o idioma: los idiomas soportados no estan especificados; el contexto maximo verificado es de 32K con Q8_0 en hardware adecuado.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion segun los terminos estandar de MIT.
- Caveats para produccion: las cuantizaciones bajas (Q2_K, Q3_K_M) presentan divergencia KL elevada (0,312 y 0,139) y acuerdo top-1 por debajo del 85%, por lo que no son recomendables para tareas sensibles a la precision; para produccion se sugiere Q5_K_M o superior.
- La model card no documenta la arquitectura ni los datos de entrenamiento del modelo base, lo que limita la evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
