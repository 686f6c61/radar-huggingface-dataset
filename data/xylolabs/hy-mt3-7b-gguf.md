# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la distribucion cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-7B, publicada por Xylolabs. El modelo base, desarrollado por Tencent, es un transformer denso de 7.504.568.320 parametros (aproximadamente 7,5 mil millones) especializado en traduccion multilingue y orientado a tareas conversacionales de traduccion. Esta version GGUF esta pensada para su ejecucion en llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegar el modelo en hardware de consumo sin necesidad de GPUs de datacenter.

El interes de esta publicacion reside en la combinacion de un modelo especializado en traduccion con una cobertura de mas de 90 idiomas, incluyendo lenguas de bajos recursos como el khmer, el birmano, el tibetano, el cebuano, el waray o el yiddish, y un empaquetado GGUF con cuantizaciones que van desde Q8_0 (7,98 GB) hasta Q2_K (3,01 GB). El autor incluye una matriz de importancia (imatrix) y mediciones de divergencia KL frente a BF16, lo que permite elegir el nivel de cuantizacion con criterios objetivos de perdida de calidad.

La relevancia actual es practica: ofrece un pipeline de traduccion local, con licencia Apache 2.0, que puede ejecutarse en una unica GPU de consumo o incluso en CPU, sin depender de APIs externas, y con temperaturas de muestreo recomendadas de 0 para traduccion determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base tencent/Hy-MT3-7B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 7.504.568.320 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Mas de 90 idiomas, entre ellos zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, bn, ta, te, mr, gu, pa, ur, th, vi, id, ms, tl, km, my, bo, mn, yue, kk, ug, el, cy, si, ro, ca, hu, gl, sd, bg, eu, as, sr, af, or, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero `.imatrix` de 10,07 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 7,5 mil millones de parametros especializado en traduccion, del que esta publicacion solo distribuye los pesos cuantizados. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original de Tencent.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: el autor emplea una matriz de importancia (`Hy-MT3-7B.imatrix`) generada para los niveles cuantizados y aplica, en la actualizacion del 6 de diciembre de 2026, una combinacion de Full-Hessian Block-OBS e Intra-Block GPTQ para los niveles Q6_K, Q5_K_M, Q4_K_M y Q4_K_S. El token EOS es el 127960 (end-of-turn) y se requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior, con soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, con especial cobertura de lenguas de bajos recursos (km, my, bo, ceb, war, yi, sd, ckb, ug, etc.).
- Traduccion determinista: el autor recomienda temperatura 0 y limitar la salida a la traduccion pura, sin explicaciones adicionales.
- Generacion de texto conversacional (etiqueta `conversational` en la model card).
- Formato de prompt instructivo compatible con plantilla Jinja en llama.cpp.
- Capacidad de ejecucion en CUDA, Metal y CPU mediante llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica en local: con Q4_K_M (4,62 GB) el modelo cabe en una GPU de consumo y permite traducir lotes de documentacion sin enviar contenido a APIs externas, algo critico para material propietario.
- Localizacion de productos a idiomas de bajos recursos: la cobertura de km, my, bo, ceb, war o yi permite abordar mercados que las APIs comerciales suelen cubrir con menor calidad o no cubren.
- Traduccion en tiempo real en aplicaciones de escritorio: al ejecutarse sobre Metal o CPU con llama.cpp, puede integrarse en herramientas de escritorio que traduzcan texto seleccionado sin conexion.
- Preprocesado de datasets multilingues: para investigacion en NLP, permite traducir corpus de forma masiva y reproducible con temperatura 0, generando pares paralelos para entrenamiento o evaluacion.
- Atencion al cliente multilingue: con contexto de 8192 tokens en el ejemplo de ejecucion, puede gestionar conversaciones multi-turno y traducir respuestas de soporte en varios idiomas.
- Traduccion de subtitulos y contenido audiovisual: el formato GGUF y la ejecucion en CPU facilitan integrarlo en pipelines por lotes donde no hay GPU dedicada disponible.
- Traduccion de correo y comunicaciones internas en entornos con requisitos de privacidad: el despliegue totalmente local evita la exfiltracion de datos a terceros.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion: divergencia KL frente a BF16 en WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens), y chrF++ sobre 200 segmentos de WMT24++ por direccion.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,003794 | 0,002337 | 0,006260 | 43,69 |
| Q6_K | 6,16 GB | 0,008636 | 0,004969 | 0,011686 | 43,74 |
| Q5_K_M | 5,37 GB | 0,017033 | 0,009475 | 0,023824 | 43,79 |
| Q4_K_M | 4,62 GB | 0,041989 | 0,033675 | 0,058861 | 43,83 |
| Q4_K_S | 4,40 GB | 0,043985 | 0,037175 | 0,062311 | 43,77 |
| IQ4_XS | 4,17 GB | 0,079126 | 0,029411 | 0,116065 | 43,73 |
| Q3_K_M | 3,79 GB | 0,184679 | 0,076294 | 0,234513 | 43,81 |
| Q2_K | 3,01 GB | 0,550986 | 0,212235 | 0,564730 | 43,42 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad de traduccion del modelo base (tipo MMLU, HumanEval o GSM8K), ni comparaciones con otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero GGUF mas el contexto. Q8_0 ronda 8 GB; Q4_K_M ronda 4,7-5,5 GB con contexto de 8192 tokens; Q2_K ronda 3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); para Q4_K_M basta con 6 GB (RTX 2060, RTX 3050, GTX 1660 Super). En datacenter, A100 o H100 permiten ejecutar varias instancias en paralelo.
- Cabe en GPU de consumo: si, en todos los niveles de cuantizacion desde Q4_K_M hacia abajo; Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`), y por compatibilidad de formato GGUF, tambien Ollama y otros frontends basados en llama.cpp. El autor no menciona soporte de vLLM ni TGI para estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo del autor usa `-ngl 99` para descargar todas las capas en GPU y `-c 8192` como contexto.
- CPU: ejecutable en CPU con llama.cpp, con latencia mayor; adecuado para traduccion por lotes sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF (esta ficha) | 7,5 B | no disponible (ejemplo con 8192) | mas de 90 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-7B (base) | 7,5 B | no disponible | mas de 90 | Apache 2.0 | safetensors |
| Alternativas de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos competidores de traduccion de tamano comparable, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: Q2_K presenta una KL de 0,55 en WikiText-2 frente a 0,0038 de Q8_0, lo que supone una degradacion notable; para produccion se recomienda Q5_K_M o superior.
- El modelo esta especializado en traduccion; no debe esperarse un rendimiento competitivo en tareas generales de razonamiento, codigo o matematicas.
- Riesgo de alucinacion y de anadir explicaciones no solicitadas: el autor recomienda temperatura 0 y prompts que exijan solo el resultado traducido.
- La calidad en idiomas de bajos recursos puede ser inferior a la de idiomas mayoritarios; no se publican metricas por idioma en la informacion disponible.
- Requiere una version concreta o posterior de llama.cpp y soporte de plantilla Jinja; versiones antiguas pueden fallar con el token EOS 127960.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero `NOTICE` y la atribucion correspondiente.
- No se documentan politicas de seguridad, filtrado de contenido ni evaluaciones de sesgo en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL medio por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de chrF++ por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-chrf-dark.png
