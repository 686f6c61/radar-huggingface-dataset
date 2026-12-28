# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Xylolabs/granite-4.2-8b-GGUF es un repositorio de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo ibm-granite/granite-4.2-8b de IBM, publicadas por Xylolabs Inc. para su uso con llama.cpp y herramientas compatibles. Cubre 18 variantes de cuantizacion, desde IQ1_S (2,117 GB) hasta Q8_0 (9,346 GB), lo que permite desplegar un modelo de 8.791.592.960 parametros totales en hardware que va desde equipos con poca memoria hasta GPUs de 16 GB.

El interes practico del repositorio esta en que ofrece datos medidos de degradacion por cuantizacion (divergencia KL y acuerdo top-1 frente a una referencia BF16/F16 sobre WikiText-2), de modo que el desarrollador puede elegir el compromiso entre tamano y fidelidad con numeros concretos en lugar de estimaciones. El modelo base es un modelo de generacion de texto conversacional con licencia Apache 2.0, lo que elimina restricciones comerciales.

El repositorio tiene 19.586 descargas, fue creado el 3 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. No se han publicado datos sobre longitud de contexto, arquitectura interna ni idiomas del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card menciona que Q8_0 cabe en 16 GB con 32K de contexto |
| Tipos de cuantizacion | 18 variantes: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamano del repositorio | 78,3 GB (todas las variantes) |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento utilizados por IBM; los parametros totales (8.791.592.960) provienen de los metadatos del Hub. El trabajo propio de Xylolabs es la cuantizacion: genera variantes GGUF mediante calibracion con una matriz de importancia (imatrix) propia, publicada en el repositorio como `granite-4.2-8b-imat.imatrix`, que pondera los pesos segun su importancia medida para reducir el error introducido por la cuantizacion de baja precision. La metodologia de evaluacion emplea una configuracion `-ngl 99 -c 512` y compara frente a una referencia BF16/F16 con 80 bloques de WikiText-2 y 40 bloques reservados (held-out).

No hay informacion disponible sobre tipo de transformer, datos de preentrenamiento, numero de tokens, composicion del dataset ni fases de ajuste (RLHF, DPO o SFT) del modelo base.

## Capacidades

- Generacion de texto en modalidad conversacional (tag `conversational` en la ficha del Hub).
- Compatibilidad directa con llama.cpp mediante `llama-cli` y descarga integrada desde el Hub (`-hf Xylolabs/granite-4.2-8b-GGUF:<quant>`).
- Compatible con endpoints HTTP mediante la integracion de llama.cpp, segun la etiqueta `endpoints_compatible`.
- Seleccion fina del compromiso calidad/memoria con 18 niveles de cuantizacion, desde 2,117 GB hasta 9,346 GB.
- No constan capacidades de razonamiento extendido, vision, audio, tool calling ni uso de agentes en la informacion disponible para este modelo base.

## Casos de uso

- Despliegue en portatil o equipo con poca VRAM: con IQ3_S (3,965 GB) o Q3_K_M (4,347 GB) el modelo cabe en GPUs de 4 GB manteniendo un acuerdo top-1 con la referencia del 80 % sobre WikiText-2, adecuado para prototipado y tareas de baja exigencia.
- Servicio de chat en una GPU de consumo de 8-12 GB: Q4_K_M (5,348 GB, 89,56 % de top-1 en WikiText-2) ofrece un equilibrio razonable y deja margen en memoria para contexto y capa KV.
- Uso en una GPU de 16 GB con contexto largo: Q8_0 (9,346 GB) con 32K de contexto segun la model card, con KL de 0,0113 y 97,44 % de top-1, apropiado para pipelines que exigen maxima fidelidad al modelo base.
- Evaluacion comparativa de cuantizaciones: los ficheros `accuracy-by-size.csv` y `BENCHMARKS.md` permiten seleccionar la variante optima para un presupuesto de VRAM concreto sin desplegar todas.
- Integracion en aplicaciones con endpoints compatibles con llama.cpp: el modelo puede servirse como endpoint HTTP y consumirse desde clientes con formato OpenAI o similar.
- Automatizacion de agentes de codigo: la propia model card incluye un prompt de arranque rapido para que un agente instale y ejecute la cuantizacion en llama.cpp, util para entornos de desarrollo reproducibles.
- Inferencia en CPU: las variantes de menor tamano (IQ1_S, IQ2_*) permiten ejecutar el modelo en servidores sin GPU, con la perdida de calidad indicada en la tabla de rendimiento.

## Benchmarks y rendimiento

Resultados de cuantizacion publicados en la model card (configuracion `-ngl 99 -c 512`, WikiText-2 con 80 bloques y 40 bloques held-out):

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,346 GB | 0,0113 | 97,44 % | 0,0038 | 97,56 % |
| Q6_K | 7,216 GB | 0,0234 | 95,43 % | 0,0131 | 95,46 % |
| Q5_K_M | 6,254 GB | 0,0368 | 93,58 % | 0,0227 | 94,11 % |
| Q4_K_M | 5,348 GB | 0,0873 | 89,56 % | 0,0691 | 89,63 % |
| Q4_K_S | 5,091 GB | 0,1018 | 88,75 % | 0,0808 | 89,13 % |
| IQ4_NL | 5,077 GB | 0,1187 | 88,17 % | 0,0954 | 87,78 % |
| IQ4_XS | 4,820 GB | 0,1179 | 87,99 % | 0,0951 | 87,64 % |
| Q3_K_M | 4,347 GB | 0,2477 | 81,93 % | 0,2349 | 81,46 % |
| IQ3_M | 4,089 GB | 0,2655 | 80,54 % | 0,2607 | 80,06 % |
| IQ3_S | 3,965 GB | 0,2764 | 80,30 % | 0,2757 | 79,07 % |
| IQ3_XXS | 3,524 GB | 0,4170 | 75,55 % | 0,4260 | 74,16 % |
| Q2_K | 3,412 GB | 0,5257 | 72,46 % | 0,6405 | 68,30 % |
| IQ2_M | 3,159 GB | 0,6349 | 69,87 % | 0,6882 | 66,23 % |
| IQ2_S | 2,945 GB | 0,8457 | 65,16 % | 0,8909 | 60,73 % |
| IQ2_XS | 2,782 GB | 0,9210 | 63,03 % | 1,0422 | 56,84 % |
| IQ2_XXS | 2,546 GB | 1,1051 | 59,38 % | 1,4157 | 48,99 % |
| IQ1_M | 2,278 GB | 1,5945 | 50,48 % | 2,1241 | 35,49 % |
| IQ1_S | 2,117 GB | 2,1521 | 42,47 % | 2,8250 | 25,77 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion: ~2,1 GB (IQ1_S) hasta ~9,3 GB (Q8_0) solo para pesos; a ello hay que sumar la cache KV y el resto del estado de inferencia.
- La model card indica que Q8_0 cabe en una GPU de 16 GB con contexto de 32K.
- GPUs de consumo: Q4_K_M (5,348 GB de pesos) es apto para tarjetas de 8-12 GB; Q3_K_M (4,347 GB) e IQ3_S (3,965 GB) caben en tarjetas de 4-6 GB. Tarjetas de 16 GB (por ejemplo, RTX 4080/4090 o equivalentes) admiten Q8_0.
- GPUs de datacenter (A100, H100, L40S y similares): sobran para cualquier variante; el limite practico pasara a ser el rendimiento, no la memoria.
- Despliegue: llama.cpp principalmente (`llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`), servidor HTTP de llama.cpp y cualquier runtime compatible con GGUF (LM Studio, Ollama u otros no confirmados en la model card).
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de cuantizaciones rivales en la informacion proporcionada; la model card menciona comparativas con rivales en `BENCHMARKS.md`, pero esos datos no se han facilitado. Comparativa estructural conocida:

| Modelo | Parametros totales | Formato | Cuantizaciones | Licencia |
|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | 8.791.592.960 | GGUF | 18 (IQ1_S a Q8_0, con imatrix) | Apache 2.0 |
| ibm-granite/granite-4.2-8b (base) | 8.791.592.960 | no disponible | no disponible | Apache 2.0 |
| Alternativas de 8B en GGUF | no disponible | GGUF | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M muestran una degradacion severa: IQ1_S cae al 42,47 % de acuerdo top-1 en WikiText-2 y al 25,77 % en los bloques held-out, con KL superior a 2. No son recomendables para uso en produccion.
- Las variantes IQ2_* y IQ1_* presentan perdidas grandes en datos no vistos (held-out), lo que sugiere un riesgo alto de generacion degradada o incoherente en dominios distintos al de calibracion.
- No se han publicado datos sobre sesgos del modelo base ni sobre idiomas soportados; no se puede confirmar el rendimiento en castellano.
- No hay informacion sobre longitud de contexto real certificada mas alla de la mencion a 32K con Q8_0 en 16 GB.
- La evaluacion de calidad se limita a perplejidad y acuerdo top-1 sobre WikiText-2; no hay mediciones de tareas (razonamiento, codigo, matematicas), por lo que la fidelidad en esas tareas no esta verificada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base ibm-granite/granite-4.2-8b por si incorpora terminos adicionales.
- La model card no documenta el proceso de calibracion del imatrix mas alla de indicar que existe y se publica en el repositorio.
- Riesgo de alucinacion inherente a modelos de 8B en contextos abiertos; no hay evaluaciones publicadas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Matriz de importancia: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF (fichero `granite-4.2-8b-imat.imatrix`)
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF (ficheros `BENCHMARKS.md` y `accuracy-by-size.csv`)
