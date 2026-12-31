# Xylolabs/gemma-4-12B-GGUF

## Resumen

`Xylolabs/gemma-4-12B-GGUF` es un conjunto de cuantizaciones en formato GGUF del modelo base `google/gemma-4-12B`, publicadas por Xylolabs para su uso con `llama.cpp` y otras herramienta compatibles con GGUF. El modelo base cuenta con 11.907.350.576 parametros y esta orientado a generacion de texto en ingles y coreano, con soporte multimodal mediante proyectores separados (Q8_0 y BF16).

La coleccion cubre un rango amplio de precisiones, desde `IQ1_S` (3,12 GB) hasta `Q8_0` (12,67 GB), calibradas con un fichero imatrix especifico (`gemma-4-12B.imatrix`, 15 MB). Esto permite desplegar el modelo desde equipos con poca VRAM hasta GPU de 16 GB con contexto de 32K usando `Q8_0`.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, disponibilidad de proyectores multimodales cuantizados y una tabla detallada de degradacion por cuantizacion (KL divergence y top-1 frente a BF16), lo que facilita elegir el compromiso tamano-calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B; el repo solo distribuye pesos GGUF) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 32K indicado en la seccion de hardware para Q8_0 en GPU de 16 GB; no se detalla el maximo nativo |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores multimodales en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar imatrix `gemma-4-12B.imatrix` (15,00 MB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base; solo indica que deriva de `google/gemma-4-12B` y que se trata de cuantizaciones calibradas con imatrix. No se especifican numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: uso de imatrix para calibrar los formatos IQ y Q, y evaluacion sistematica de la degradacion frente a la referencia BF16 mediante KL divergence y top-1 agreement sobre WikiText-2 (40 chunks de calibracion, 20 chunks held-out, `-ngl 99 -c 512`). Se incluyen tambien proyectores multimodales cuantizados (Q8_0 y BF16) para usar con `llama-mtmd-cli`.

## Capacidades

- Generacion de texto en ingles y coreano.
- Capacidades multimodales mediante proyectores separados (Q8_0 y BF16), invocables con `llama-mtmd-cli`.
- Ejecucion en `llama.cpp` version `b8730` o superior.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Despliegue en equipos con GPU de 16 GB: usar `Q8_0` (12,67 GB) con contexto de 32K segun las notas del autor, manteniendo una fidelidad cercana a BF16 (KL 0,0026, top-1 98,20 % en WikiText-2).
- Servidores con VRAM limitada (8-10 GB): emplear `Q5_K_M` (8,55 GB) o `Q6_K` (9,79 GB), con perdidas de top-1 de 4,18 % y 2,93 % respectivamente frente a BF16.
- Portatiles o estaciones sin GPU dedicada: usar `Q4_K_M` (7,38 GB) en CPU, aceptando una caida de top-1 de aproximadamente 6,6 % en WikiText-2.
- Entornos de recursos muy restringidos: `IQ2_M` (4,51 GB) o `Q2_K` (4,83 GB) permiten ejecucion en memoria de 8 GB, con calidad claramente inferior (top-1 de 75,75 % y 76,70 %).
- Flujos multimodales locales: cargar los proyectores Q8_0/BF16 con `llama-mtmd-cli` para entrada texto-imagen en aplicaciones de escritorio.
- Pipelines de CI o prototipado rapido con agentes: el prompt "Run ... in llama.cpp. Follow 'Slowstart for humans'" permite a un agente de codigo levantar el modelo con `llama-completion -hf Xylolabs/gemma-4-12B-GGUF:Q4_K_M`.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de cuantizacion frente a BF16 (WikiText-2, 40 chunks de calibracion y 20 held-out, `-ngl 99 -c 512`):

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 12,67 GB | 0,0026 | 98,20 % | 0,0042 | 98,08 % |
| Q6_K | 9,79 GB | 0,0061 | 97,07 % | 0,0085 | 96,57 % |
| Q5_K_M | 8,55 GB | 0,0125 | 95,82 % | 0,0172 | 95,41 % |
| Q4_K_M | 7,38 GB | 0,0367 | 93,36 % | 0,0487 | 92,45 % |
| Q4_K_S | 7,02 GB | 0,0430 | 92,79 % | 0,0578 | 91,49 % |
| IQ4_NL | 6,98 GB | 0,0483 | 92,22 % | 0,0713 | 89,67 % |
| IQ4_XS | 6,64 GB | 0,0513 | 92,08 % | 0,0690 | 89,00 % |
| Q3_K_M | 6,09 GB | 0,1272 | 86,87 % | 0,1742 | 83,84 % |
| IQ3_M | 5,73 GB | 0,1206 | 87,32 % | 0,1662 | 84,94 % |
| IQ3_S | 5,53 GB | 0,1418 | 86,37 % | 0,1872 | 82,77 % |
| IQ3_XXS | 4,98 GB | 0,2254 | 82,61 % | 0,3172 | 77,02 % |
| Q2_K | 4,83 GB | 0,4365 | 76,70 % | 0,6072 | 69,80 % |
| IQ2_M | 4,51 GB | 0,4348 | 75,75 % | 0,6564 | 69,06 % |
| IQ2_S | 4,21 GB | 0,6354 | 68,14 % | 0,8484 | 61,45 % |
| IQ2_XS | 4,02 GB | 0,8236 | 64,21 % | 1,1039 | 57,16 % |
| IQ2_XXS | 3,70 GB | 1,4068 | 52,72 % | 2,7878 | 32,73 % |
| IQ1_M | 3,34 GB | 2,5240 | 38,64 % | 3,2616 | 27,90 % |
| IQ1_S | 3,12 GB | 3,8299 | 26,18 % | 4,9726 | 13,96 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- `Q8_0` (12,67 GB) cabe en una GPU de 16 GB con contexto de 32K segun el autor.
- GPU de 12-16 GB (RTX 4080, RTX 4070 Ti Super, A4000): recomendable `Q6_K` o `Q5_K_M`.
- GPU de 8-10 GB (RTX 4070, RTX 3080, RTX 3060 Ti): usar `Q4_K_M` o `IQ4_XS` con contexto reducido.
- GPU consumer mas modestas (6-8 GB): `IQ3_M` o `Q3_K_M`, con degradacion de top-1 en torno al 12-13 %.
- Ejecucion en CPU: `llama.cpp` con `-ngl 0` y cuantizaciones Q4 o inferiores; no se especifican latencias ni throughput estimados.
- Despliegue: `llama.cpp` (comandos `llama-completion` y `llama-mtmd-cli` documentados) y cualquier runtime compatible con GGUF (por ejemplo, `llama-cpp-python`, Ollama, LM Studio, TGI con backend GGUF); no se indican estos ultimos explicitamente en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-GGUF | ~11,9 B (base) | 32K (indicado para Q8_0 en 16 GB) | GGUF (IQ1_S..Q8_0) | Apache 2.0 | Incluye proyectores multimodales Q8_0/BF16 |
| google/gemma-4-12B | ~11,9 B | no disponible en la info | pesos originales (no disponible) | no disponible en la info | Modelo base del anterior |
| Otras cuantizaciones GGUF de gemma-4-12B | ~11,9 B | no disponible | GGUF | variable | No disponibles en la info proporcionada |
| thebloke/llama-3-8B-GGUF (referencia GGUF) | ~8 B | 8K | GGUF | Llama 2/3 (no comercial) | Comparativa generica de formato, no de calidad |

No se dispone de comparativas de rendimiento entre cuantizaciones rivales dentro de la informacion proporcionada; la card referencia `BENCHMARKS.md` y `accuracy-by-size.csv` del propio repo, pero no se publican valores de terceros.

## Limitaciones y advertencias

- El modelo base solo declara ingles y coreano; no se garantiza calidad en castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las cuantizaciones por debajo de Q4 pierden capacidad rapidamente: `IQ3_XXS` baja a 82,61 % top-1 en WikiText-2 y `IQ2_XXS` a 52,72 %; no son recomendables para tareas de razonamiento o fidelidad alta.
- `IQ1_S` e `IQ1_M` presentan degradaciones severas (top-1 de 26,18 % y 38,64 % en WikiText-2), por lo que solo son utiles para pruebas.
- Requiere `llama.cpp` `b8730` o superior para los formatos IQ y las funcionalidades multimodales descritas.
- Se recomienda revisar `BENCHMARKS.md#replaced-files`: el 21 de diciembre de 2026 el autor sustituyo 10 ficheros entre `IQ4_NL` e `IQ1`; descargas anteriores deben rehacerse.
- No se documentan sesgos sociales, culturales o de genero concretos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, aunque se recomienda conservar avisos de copyright y licencia del fichero `LICENSE` del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-12b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla comparativa: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md
- Dataset de precisión: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/accuracy-by-size.csv
- Sidecar imatrix: `gemma-4-12B.imatrix` (15,00 MB) dentro del repo.
