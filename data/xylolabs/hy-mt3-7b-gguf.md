# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática Hy-MT3-7B de Tencent, publicada por Xylolabs. El modelo se ha diseñado específicamente para la tarea de traducción multilingüe y cubre más de 100 idiomas, con especial atención a pares poco frecuentes (tibetano, yidis, cebuano, waray, etc.). Al estar empaquetado en GGUF, puede ejecutarse con llama.cpp en CUDA, Metal o CPU, lo que elimina la necesidad de GPU dedicada para inferencia.

La relevancia de esta ficha estriba en que Xylolabs no solo publica los cuantizados, sino que acompaña cada nivel de cuantización con datos de precisión (KL respecto a BF16 y chrF++ en WMT24++), lo que permite elegir el compromiso tamaño-fidelidad para cada escenario. El modelo base tiene 7.504.568.320 parámetros y licencia Apache 2.0, lo que facilita su uso comercial.

El repositorio, de 67,7 GB, recoge 18 variantes de cuantización que van desde 7,98 GB (Q8_0) hasta 1,85 GB (IQ1_S), e incluye una matriz de importancia (`Hy-MT3-7B.imatrix`) para las cuantizaciones de precisión reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: tencent/Hy-MT3-7B) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | 100+ (entre otros: es, ca, eu, gl, en, fr, de, it, pt, zh, ja, ko, ar, hi, ru, he, fa, ur, vi, th, id, ms, tr, uk, nl, pl, sv, da, fi, el, ca, cy, ga, gd, eu, gl, tibetano, yidis, cebuano, waray, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base tencent/Hy-MT3-7B) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base tencent/Hy-MT3-7B en la documentación proporcionada: no se especifica si emplea transformer denso, MoE, SSM o una arquitectura híbrida, ni el número de capas o cabezas de atención. Los metadatos del Hub indican 7.504.568.320 parámetros para el modelo denso de referencia. Tampoco se documentan el corpus de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO.

La parte propia de esta publicación es el proceso de cuantización GGUF. Xylolabs emplea una matriz de importancia (`Hy-MT3-7B.imatrix`, 10,07 MB) para guiar los cuantizados de baja precisión, y valida cada variante frente a la referencia BF16 midiendo la divergencia KL en WikiText-2, chat y texto reservado, además de chrF++ sobre 200 segmentos de WMT24++ por dirección. El tag `imatrix` del Hub y la presencia del fichero confirman este enfoque. También se etiqueta el modelo como `conversational`, y la tarjeta señala que el token EOS es 127960, lo que indica una capa de formato conversacional sobre la tarea de traducción.

## Capacidades

- Traducción automática entre más de 100 idiomas, con pipeline `translation` declarado.
- Cobertura de idiomas de bajos recursos (tibetano, yidis, cebuano, waray, criollo haitiano, hainanic, etc.), lo que la mayoría de traductores neuronales no ofrecen.
- Modo conversacional: la etiqueta `conversational` y la plantilla jinja (`--jinja`) habilitan interacción tipo chat con el modelo.
- Compatible con `llama.cpp` en CUDA, Metal y CPU, con cuantizaciones desde 1,85 GB.
- Matriz de importancia incluida para derivar nuevos cuantizados por parte del usuario.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible; el modelo está orientado a traducción.

## Casos de uso

- Traducción de documentación técnica en entornos sin GPU: con las variantes IQ3/IQ2 (2,5-3,5 GB) se puede ejecutar en CPU y traducir markdown o READMEs de forma local, manteniendo el contenido on-premise.
- Traducción local en estaciones de trabajo con una RTX 4080/4090 de 16 GB: la variable Q8_0 (7,98 GB) cabe con contexto de 32K según la propia tarjeta, lo que permite traducir informes largos por lotes sin salto a la nube.
- Traducción de chats de atención al cliente multilingües: el modo conversacional con `--jinja` permite integrar el modelo en un servicio llama-server y enrutar conversaciones entre usuario y agente cuando los idiomas no se cubren con APIs comerciales.
- Pipeline de localización de software: genera traducciones en decenas de idiomas desde un mismo fichero de claves, reduciendo la necesidad de distintos proveedores por idioma.
- Investigación en traducción de lenguas de bajos recursos: al cubrir tibetano, yidis o cebuano, es útil para comparar calidad entre variantes de cuantización sobre corpus como WMT24++.
- Traducción en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y ejecutable en local, se puede integrar en administraciones o sector sanitario donde no se permite enviar texto a servicios externos.
- Prototipado rápido con agentes de código: la propia tarjeta ofrece un prompt para que un agente de código lance llama-server con `-hf Xylolabs/Hy-MT3-7B-GGUF:Q4_K_M`, útil en demos y entornos de desarrollo.

## Benchmarks y rendimiento

Los datos publicados son métricas de fidelidad de la cuantización (KL frente a BF16 y chrF++ en WMT24++):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,0038 | 0,0029 | 0,0063 | 43,68 |
| Q6_K | 6,16 GB | 0,0086 | 0,0050 | 0,0117 | 43,70 |
| Q5_K_M | 5,37 GB | 0,0170 | 0,0095 | 0,0238 | 43,81 |
| Q4_K_M | 4,62 GB | 0,0420 | 0,0337 | 0,0589 | 43,73 |
| Q4_K_S | 4,40 GB | 0,0440 | 0,0372 | 0,0623 | 43,78 |
| IQ4_NL | 4,38 GB | 0,0755 | 0,0530 | 0,1164 | 43,71 |
| IQ4_XS | 4,17 GB | 0,0791 | 0,0512 | 0,1161 | 43,68 |
| Q3_K_M | 3,79 GB | 0,1847 | 0,1125 | 0,2345 | 43,82 |
| IQ3_M | 3,56 GB | 0,2041 | 0,1263 | 0,2563 | 43,64 |
| IQ3_S | 3,46 GB | 0,2213 | 0,1347 | 0,2717 | 43,53 |
| IQ3_XXS | 3,05 GB | 0,3480 | 0,2131 | 0,4119 | 43,60 |
| Q2_K | 3,01 GB | 0,5510 | 0,2967 | 0,5647 | 43,43 |
| IQ2_M | 2,72 GB | 0,4831 | 0,3268 | 0,6151 | 43,07 |
| IQ2_S | 2,53 GB | 0,6146 | 0,4031 | 0,7840 | 43,00 |
| IQ2_XS | 2,43 GB | 0,6973 | 0,4531 | 0,8205 | 43,03 |
| IQ2_XXS | 2,23 GB | 0,8900 | 0,5556 | 0,9683 | 42,40 |
| IQ1_M | 1,99 GB | 1,3377 | 0,9020 | 1,4929 | 41,06 |
| IQ1_S | 1,85 GB | 1,6111 | 1,0598 | 1,6886 | 39,54 |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K ni otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: desde aproximadamente 1,85 GB (IQ1_S) hasta 7,98 GB (Q8_0) de pesos; sumar overhead de contexto KV cache.
- La tarjeta del autor indica que Q8_0 cabe en una GPU de 16 GB con contexto de 32K; Q4_K_M (4,62 GB) y Q5_K_M (5,37 GB) caben con holgura en 8-12 GB.
- GPU recomendadas según tamaño: RTX 4090/4080 (16 GB) para Q8_0 con 32K; RTX 3060 12 GB o similar para Q4_K_M/Q5_K_M; GPUs Apple Silicon (Metal) para variantes Q3/IQ3 con 8-16 GB unificados.
- Cabe en GPU de consumo: sí, todas las variantes en GPUs de 8 GB o más, y las variantes IQ2/IQ3 en GPUs de 4-6 GB o incluso CPU.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (por el formato GGUF), y cualquier backend compatible con GGUF; el comando de la tarjeta es `llama-server -hf Xylolabs/Hy-MT3-7B-GGUF:Q4_K_M --jinja -ngl 99 -c 8192`.
- Latencia y throughput: no disponibles en la documentación proporcionada.
- El modelo está etiquetado como `endpoints_compatible` en el Hub, lo que indica compatibilidad con endpoints de inferencia sin necesidad de configuración adicional.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de benchmarks comparativos con otros modelos de traducción (por ejemplo, NLLB-200, MADLAD-400 o SeamlessM4T). La única comparación explícita es entre las variantes de cuantización del propio modelo, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-GGUF | 7,5B | no disponible | 100+ | Apache 2.0 | GGUF |
| tencent/Hy-MT3-7B | 7,5B | no disponible | 100+ | Apache 2.0 | safetensors |
| Alternativas de traducción (NLLB-200, MADLAD-400, SeamlessM4T) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base en la información proporcionada.
- Riesgo de alucinación: como en cualquier modelo de traducción neuronal, existe riesgo de omitir o añadir contenido; no hay estudios de evaluación de fidelidad semántica publicados en la ficha.
- La versión del 2026-12-28 corrigió el token de parada en Q4_K_S, Q4_K_M, Q5_K_M y Q6_K: con los ficheros antiguos la respuesta podía terminar en un `$` sin espacio previo (por ejemplo, `US$25`). Es necesario volver a descargar esos cuatro ficheros. Los pesos y el resto de archivos no cambian.
- La longitud de contexto no está publicada; el ejemplo de la tarjeta usa `-c 8192` y la referencia a 32K corresponde a Q8_0 en GPU de 16 GB.
- Las cuantizaciones IQ1/IQ2 muestran degradación severa en KL (hasta 1,69 en IQ1_S) y chrF++ cae a 39,54 en IQ1_S; no son recomendables para producción si la calidad es prioritaria.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar `NOTICE` por las atribuciones requeridas.
- No se documentan restricciones idiomáticas más allá de la lista de idiomas soportados; el rendimiento por idioma puede variar y solo hay datos de chrF++ agregados en WMT24++.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Tabla de precisión por tamaño: accuracy-by-size.csv en el repositorio del modelo
