# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Gemma-4-26B-A4B-it es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Google, con 25.233.142.046 parametros totales y, segun la nomenclatura del identificador, aproximadamente 4.000 millones de parametros activos por token (el sufijo "A4B" asi lo indica). Se distribuye como modelo instruction-tuned y multimodal en origen, aunque esta ficha concreta corresponde a una cuantizacion GGUF publicada por Xylolabs que omite la torre de vision y conserva unicamente los pesos de texto.

El problema que resuelve esta publicacion es el de poner a disposicion un modelo MoE de ~26B en formato GGUF optimizado para llama.cpp, con un conjunto amplio de cuantizaciones (de Q8_0 a Q2_K, incluyendo IQ4_XS) y una matriz de importancia (imatrix) propia para mejorar la calidad en cuantizaciones bajas. La relevancia practica es que permite ejecutar un modelo de esta categoria en GPUs de consumo (RTX 4090/3090 con Q4_K_M, RTX 5090 con Q6_K) manteniendo una divergencia KL frente a BF16 muy contenida.

La licencia declarada es Apache-2.0, lo que facilita el uso comercial, si bien conviene verificar las condiciones del modelo base de Google. El repositorio ocupa 145,4 GB e incluye todos los ficheros de cuantizacion junto con el imatrix de 113,89 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo del autor con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); sin torre de vision |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts, segun se deduce del identificador "A4B" (arquitectura de activacion dispersa con ~4B parametros activos sobre 25,2B totales). La model card de esta ficha no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning supervisado; esos datos corresponden a la model card de google/gemma-4-26B-A4B-it, no incluida en la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs genera una matriz de importancia (imatrix) propia de 113,89 MB y publica una tabla de evaluacion de calidad que mide divergencia KL y top-1 agreement frente a BF16 en cuatro conjuntos (chat-template, WikiText-2, raw chat y held-out), ademas de una comprobacion de respuestas (7/7 en todos los ficheros). El autor indica que en texto crudo la KL se situa entre 0,6 y 1,0 en todas las pilas, incluido Q8_0 de llama.cpp, y que la columna comparable es la de chat-template.

## Capacidades

- Generacion de texto conversacional e instruction-following (modelo -it).
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base es instruction-tuned; no se detalla el modo thinking en esta ficha).
- Generacion de codigo y matematicas (capacidad esperable del modelo base, no verificada con benchmarks en la informacion disponible).
- Capacidades multilingues: no disponibles en esta ficha (los idiomas del modelo base no se detallan).
- Vision: el modelo base es multimodal, pero esta cuantizacion GGUF omite explicitamente la torre de vision, por lo que no soporta entrada de imagenes.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (17,7 GB) cabe en una RTX 4090/3090 de 24 GB y permite conversaciones multi-turno con hasta 32K tokens de contexto, adecuado para prototipado y uso personal sin depender de la nube.
- Generacion de codigo en local para desarrolladores: un MoE de ~4B activos ofrece un coste de inferencia bajo por token, lo que lo hace viable para autocompletado y refactorizacion en IDE con llama.cpp como backend.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir contratos, informes tecnicos o articulos extensos en una sola pasada en hardware de consumo.
- Despliegue en servidores con una sola GPU: con Q8_0 (26,9 GB) se ejecuta en una H100, H200, B200 o B300, o en GPUs de 48 GB en adelante, para servir a varios usuarios con calidad cercana a BF16 (KL 0,0078 en chat-template).
- Evaluacion y benchmarking de cuantizaciones: la tabla de calidad publicada (KL, top-1, held-out) permite comparar ficheros y elegir el punto de equilibrio tamano/calidad para un pipeline concreto.
- Entornos con memoria unificada: en Mac Studio M5 Max/Ultra o DGX Spark (128-512 GB unificados) se puede cargar Q8_0 completo y mantener contexto de 32K sin desbordar memoria.
- Filtrado y clasificacion de texto a gran escala: el bajo coste por token del MoE y la opcion Q2_K (11,9 GB) permiten procesar volumenes altos en hardware modesto, aceptando la perdida de calidad (KL 0,17 en chat-template).

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL chat-template | Top-1 chat-template | KL WikiText-2 | Top-1 WikiText-2 |
|---|---:|---:|---:|---:|---:|
| BF16 | 50,505 GB | referencia | referencia | referencia | referencia |
| Q8_0 | 26,860 GB | 0,007752 | 96,991% | 0,734945 | 74,824% |
| Q6_K | 23,172 GB | 0,008201 | 97,065% | 0,761321 | 74,304% |
| Q5_K_M | 19,882 GB | 0,012776 | 96,673% | 0,894163 | 72,637% |
| Q4_K_M | 17,725 GB | 0,020625 | 95,572% | 0,995949 | 70,216% |
| Q4_K_S | 16,440 GB | 0,021641 | 95,377% | 1,025057 | 70,010% |
| IQ4_XS | 14,965 GB | 0,030095 | 94,154% | 1,213326 | 67,284% |
| Q3_K_M | 14,386 GB | 0,061478 | 92,490% | 1,425497 | 63,765% |
| Q2_K | 11,872 GB | 0,169775 | 86,840% | 2,265193 | 53,529% |

La model card incluye ademas comparativas con cuantizaciones de Unsloth, bartowski y ggml-org Q4_0, con resultados similares o ligeramente inferiores en las versiones de Xylolabs en algunos casos (por ejemplo, bartowski Q5_K_M obtiene KL 0,016932 frente a 0,012776 de Xylolabs Q5_K_M). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~11,9 GB (Q2_K) hasta ~26,9 GB (Q8_0); BF16 requiere ~50,5 GB.
- GPU de consumo: RTX 4090/3090 (24 GB) con Q4_K_M y contexto de 32K; RTX 5090 (32 GB) con Q6_K.
- GPU profesional: RTX 6000 Ada o 2 x 24 GB con Q8_0; una H100 (80 GB), H200 (141 GB), B200 (192 GB) o B300 (288 GB) con Q8_0.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) con Q8_0.
- Opciones de despliegue: llama.cpp (commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior), con `llama-server` y flag `--jinja`; tambien compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it-GGUF (esta ficha) | ~25,2B totales / ~4B activos | 32K | Apache-2.0 | GGUF | Sin vision; imatrix propia |
| google/gemma-4-26B-A4B-it (base) | ~25,2B totales / ~4B activos | no disponible | Apache-2.0 (declarada) | safetensors | Incluye vision; BF16 ~50,5 GB |
| Unsloth UD-Q4_K_M (misma base) | ~25,2B totales / ~4B activos | 32K | Apache-2.0 | GGUF | 16,948 GB; KL chat 0,022593 |
| bartowski Q4_K_M (misma base) | ~25,2B totales / ~4B activos | 32K | Apache-2.0 | GGUF | 17,035 GB; KL chat 0,035275 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sin vision: la torre de vision del modelo base se ha omitido, por lo que esta cuantizacion no procesa imagenes.
- Idiomas no especificados: la ficha no documenta el soporte multilingue real; conviene validar el comportamiento en castellano antes de produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en esta publicacion.
- Sesgos: no documentados en la informacion disponible; el modelo base de Google puede heredar sesgos de sus datos de entrenamiento.
- Perdida de calidad en cuantizaciones bajas: Q2_K presenta KL 0,169775 y top-1 86,840% en chat-template, con caida notable en WikiText-2 (53,529% top-1); no recomendable para tareas sensibles a la precision.
- Licencia: Apache-2.0 declarada por el cuantizador, pero conviene verificar los terminos del modelo base google/gemma-4-26B-A4B-it antes de uso comercial.
- Requiere llama.cpp reciente (commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior); versiones antiguas pueden no cargar correctamente el GGUF.
- El repositorio ocupa 145,4 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en los tags: arxiv:2607.02770 (no verificable en la informacion disponible)
