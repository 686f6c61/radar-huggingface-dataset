# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion tencent/Hy-MT3-7B, publicada por Xylolabs. El modelo base, de 7.504.568.320 parametros, esta disenado especificamente para tareas de traduccion automatica (pipeline `translation`) y cubre mas de 100 idiomas, entre ellos espanol, ingles, chino, arabe, hindi, coreano, japones y una larga cola de lenguas de bajos recursos como camboyano, birmano o tibetano.

La relevancia de esta publicacion reside en que ofrece 18 niveles de cuantizacion (desde `Q8_0` de 7,98 GB hasta `IQ1_S` de 1,85 GB) con metricas objetivas de degradacion respecto a la referencia BF16: divergencia KL sobre WikiText-2, chat y texto retenido, y chrF++ sobre 200 segmentos WMT24++ por direccion. Esto permite escoger el compromiso tamano/calidad de forma informada y ejecutar el modelo en llama.cpp con CUDA, Metal o CPU.

El repositorio ocupa 67,7 GB en total (suma de todas las cuantizaciones) e incluye un fichero de importance matrix (`Hy-MT3-7B.imatrix`, 10,07 MB) usado para las cuantizaciones de tipo `IQ`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de 7B, segun el modelo base) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | mas de 100 (zh, en, es, fr, de, it, pt, ru, ar, hi, ja, ko, yue, etc.; incluye lenguas de bajos recursos como km, my, bo, ug, ckb, war, ceb) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar `Hy-MT3-7B.imatrix` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada. Los metadatos indican que es un transformer de 7.504.568.320 parametros con funcion principal de traduccion y soporte conversacional (tag `conversational`), derivado de `tencent/Hy-MT3-7B` mediante cuantizacion.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: uso de importance matrix (`imatrix`) para los formatos `IQ*`, y una evaluacion sistematica de fidelidad frente a la referencia BF16 mediante divergencia KL en tres dominios (WikiText-2, chat y texto retenido) y chrF++ en 200 segmentos WMT24++ por direccion. El token EOS es 127960 (end-of-turn) y la plantilla de chat requiere `--jinja`.

## Capacidades

- Traduccion automatica multilingue en mas de 100 idiomas, incluidas combinaciones entre lenguas de bajos recursos.
- Generacion de texto y formato conversacional (multi-turno).
- Compatibilidad con la plantilla de chat Jinja de llama.cpp (`--jinja`).
- Ejecucion en CPU, CUDA y Metal mediante llama.cpp.
- Cuantizaciones desde 1,85 GB (`IQ1_S`) hasta 7,98 GB (`Q8_0`) para ajustar calidad y memoria.
- Capacidades de razonamiento, codigo o tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica en local: con `Q5_K_M` (5,37 GB) el modelo ofrece KL de 0,017/0,0095/0,0238 y chrF++ 43,79, adecuado para traducir manuales o guias sin depender de APIs externas.
- Traduccion de atencion al cliente multilingue: el formato conversacional permite integrar el modelo en un servidor llama.cpp (`llama-server`) para traducir turnos de conversacion en tiempo real entre espanol y otros idiomas.
- Localizacion de contenido en lenguas de bajos recursos: el modelo cubre idiomas como camboyano, birmano, tibetano uigur o cebuano, escenarios donde pocos modelos de 7B ofrecen cobertura.
- Despliegue en hardware limitado: la version `IQ2_M` (2,72 GB) o `Q2_K` (3,01 GB) permite ejecutar traduccion en portatiles o CPU sin GPU, con KL de 0,48-0,55 en WikiText-2 y chrF++ 43,42 en `Q2_K`.
- Traduccion de texto en pipelines de datos: para preprocesar corpus multilingues en lote con llama.cpp en CUDA y procesar grandes volumenes con throughput alto.
- Integracion en aplicaciones de escritorio: con `Q4_K_M` (4,62 GB) cabe en GPUs de consumo y mantiene chrF++ 43,83, practicamente igual al `Q8_0`.
- Prototipado de sistemas de traduccion offline en entornos sin conexion (aeronave, sanidad, defensa) gracias a la licencia Apache 2.0 y la ejecucion local.

## Benchmarks y rendimiento

Datos de cuantizacion publicados por el autor (KL respecto a BF16 y chrF++ en 200 segmentos WMT24++ por direccion):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,0038 | 0,0029 | 0,0063 | 43,69 |
| Q6_K | 6,16 GB | 0,0086 | 0,0050 | 0,0117 | 43,74 |
| Q5_K_M | 5,37 GB | 0,0170 | 0,0095 | 0,0238 | 43,79 |
| Q4_K_M | 4,62 GB | 0,0420 | 0,0337 | 0,0589 | 43,83 |
| Q4_K_S | 4,40 GB | 0,0440 | 0,0372 | 0,0623 | 43,77 |
| IQ4_NL | 4,38 GB | 0,0755 | 0,0530 | 0,1164 | - |
| IQ4_XS | 4,17 GB | 0,0791 | 0,0512 | 0,1161 | 43,73 |
| Q3_K_M | 3,79 GB | 0,1847 | 0,1125 | 0,2345 | 43,81 |
| IQ3_M | 3,56 GB | 0,2041 | 0,1263 | 0,2563 | - |
| IQ3_S | 3,46 GB | 0,2213 | 0,1347 | 0,2717 | - |
| IQ3_XXS | 3,05 GB | 0,3480 | 0,2131 | 0,4119 | - |
| Q2_K | 3,01 GB | 0,5510 | 0,2967 | 0,5647 | 43,42 |
| IQ2_M | 2,72 GB | 0,4831 | 0,3268 | 0,6151 | - |
| IQ2_S | 2,53 GB | 0,6146 | 0,4031 | 0,7840 | - |
| IQ2_XS | 2,43 GB | 0,6973 | 0,4531 | 0,8205 | - |
| IQ2_XXS | 2,23 GB | 0,8900 | 0,5556 | 0,9683 | - |
| IQ1_M | 1,99 GB | 1,3377 | 0,9020 | 1,4929 | - |
| IQ1_S | 1,85 GB | 1,6111 | 1,0598 | 1,6886 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible.

## Requisitos de hardware

- VRAM para `Q8_0`: ~8 GB; `Q6_K`: ~6,2 GB; `Q5_K_M`: ~5,4 GB; `Q4_K_M`: ~4,6 GB; `IQ2_M`: ~2,7 GB; `IQ1_S`: ~1,85 GB. Sumar margen para la KV cache segun contexto (el ejemplo arranca con `-c 8192`).
- Cabe en GPUs de consumo: `Q4_K_M` (4,62 GB) en RTX 3060/4060 de 8 GB o superior; `IQ3_S` o `Q2_K` en GPUs de 4 GB; `IQ2_M`/`IQ1_S` en iGPU o CPU.
- GPUs de datacenter (A100, H100, L40S) sobredimensionadas para 7B, recomendables solo por throughput en inferencia por lotes.
- Despliegue con llama.cpp (`llama-server` o `llama-cli`) en CUDA, Metal o CPU; soporte de `--jinja`. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada. El arranque recomendado es `llama-server -m Hy-MT3-7B-Q4_K_M.gguf --jinja -ngl 99 -c 8192`, que coloca todas las capas en GPU (`-ngl 99`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF | 7,50B | no disponible | >100 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-7B (base) | 7,50B | no disponible | >100 | Apache 2.0 | no disponible |
| Otras alternativas de traduccion GGUF de ~7B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos comparativos con modelos rivales concretos en la informacion proporcionada; la model card menciona un fichero `BENCHMARKS.md` con "full splits and rivals" no incluido en el extracto.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: propio de modelos generativos; en traduccion puede manifestarse como omisiones o adiciones de contenido, especialmente en cuantizaciones agresivas.
- Cuantizaciones bajas (`IQ1_*`, `IQ2_*`, `IQ3_*`): la divergencia KL supera 0,2 en `IQ3_S` y 0,9 en `IQ2_XXS`; para produccion se recomienda `Q4_K_M` o superior, donde el chrF++ se mantiene en torno a 43,8.
- Contexto: no se publica la longitud maxima de contexto del modelo base; usar `-c 8192` como referencia del ejemplo de arranque.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye `NOTICE` con copyright de Jiyong Youn (hletrd) y Xylolabs Inc., y del modelo base de Tencent; revisar y respetar atribuciones.
- El repositorio suma 67,7 GB; descargar solo el fichero de cuantizacion necesario.
- Dependencia de llama.cpp y de su soporte de plantilla Jinja para el modo conversacional (`--jinja`); sin ella la calidad de las traducciones con formato de chat puede degradarse.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero la compatibilidad con otros runtimes (vLLM, TGI, Ollama) no esta documentada en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio auxiliar de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
