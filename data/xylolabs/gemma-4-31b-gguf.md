# Xylolabs/gemma-4-31B-GGUF

## Resumen

Gemma 4 31B GGUF es la distribucion cuantizada en formato GGUF del modelo google/gemma-4-31B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 30.700 millones de parametros (30.697.345.596 segun los pesos en safetensors) desarrollado por Google, y esta distribucion se centra en ofrecer pesos de texto optimizados para inferencia local, omitiendo la torre de vision del modelo original.

El repositorio incluye un conjunto amplio de cuantizaciones que van desde Q8_0 (32,64 GB) hasta IQ1_S (7,16 GB), ademas de un fichero imatrix y dos proyectores multimodales (mmproj) en BF16 y Q8_0 que permiten recuperar la entrada de imagen mediante llama-mtmd-cli. Esta pensado para desarrolladores que necesitan ejecutar un modelo de 31B en hardware de consumo o estaciones de trabajo con memoria unificada, sacrificando precision de forma controlada.

La relevancia actual del lanzamiento radica en la disponibilidad de cuantizaciones de muy baja tasa de bits (por debajo de 4,5 bpw) para entornos con memoria limitada, junto con una tabla de precision que mide la divergencia KL y la coincidencia top-1 frente a los pesos BF16, lo que permite elegir el fichero adecuado con criterios cuantitativos. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B); distribucion GGUF para llama.cpp |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de recomendacion de hardware de la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ4_NL, IQ3_M, IQ3_S, Q2_K, IQ2_XS, IQ3_XXS, IQ2_M, IQ2_XXS, IQ1_S, IQ2_S, IQ1_M |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B parametros de la familia Gemma 4 de Google. La distribucion de Xylolabs no reentrena el modelo: convierte los pesos originales a GGUF para llama.cpp y omite la torre de vision, que se suministra por separado como proyectores mmproj en BF16 (1,201 GB) y Q8_0 (0,810 GB) para su uso con llama-mtmd-cli. El repositorio incluye un fichero imatrix (27,56 MB) empleado para guiar la cuantizacion de los formatos IQ.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Las cuantizaciones de muy baja tasa de bits (por debajo de 4,5 bpw, marcadas como "pending") estan destinadas a configuraciones con memoria limitada y su publicacion figura como pendiente en la model card. Se requiere llama.cpp b8730 o superior.

## Capacidades

- Generacion de texto y modelado de lenguaje general.
- Entrada multimodal de imagenes mediante los proyectores mmproj y llama-mtmd-cli (la torre de vision no esta incluida en los pesos de texto).
- Soporte multilingue limitado a ingles y coreano segun los metadatos del repositorio.
- Ejecucion en CPU y GPU a traves de llama.cpp, con soporte de offload de capas (-ngl).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades especificas de tool calling, agentes, modo de razonamiento explicito ni audio.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q3_K_M (15,3 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, lo que permite desplegar un modelo de 31B sin infraestructura de datacenter.
- Asistentes de texto en ingles y coreano: el modelo declara soporte para ambos idiomas, por lo que resulta adecuado para aplicaciones de generacion y resumen en esos mercados.
- Procesamiento de documentos con imagenes: usando llama-mtmd-cli con el mmproj BF16 o Q8_0 se puede alimentar el modelo con capturas, diagramas o paginas escaneadas junto a texto.
- Despliegue en hardware Apple Silicon: la tabla de la model card indica que un Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o mas puede ejecutar Q8_0 (32,6 GB) con 32K de contexto.
- Servicios con requisito de maxima fidelidad: Q8_0 alcanza una coincidencia top-1 del 98,647% en WikiText-2 y 98,843% en held-out respecto a BF16, adecuado cuando la precision prima sobre el coste de memoria.
- Entornos con memoria muy restringida: las cuantizaciones IQ2 e IQ1 (desde 7,16 GB) permiten probar el modelo en GPUs de gama media o sistemas con poca VRAM, aceptando la perdida de precision documentada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y graficas de KL y top-1 que facilitan seleccionar el fichero segun el compromiso precision/memoria.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,001502 | 98,647% | 0,001466 | 98,843% | 5/7 |
| Q6_K | 25,201 GB | 0,003033 | 97,765% | 0,003066 | 98,078% | 5/7 |
| Q5_K_M | 21,846 GB | 0,005631 | 97,078% | 0,006455 | 96,941% | 5/7 |
| Q4_K_M | 18,687 GB | 0,017493 | 94,775% | 0,017948 | 95,098% | 5/7 |
| Q4_K_S | 17,763 GB | 0,020118 | 94,647% | 0,021706 | 94,529% | 5/7 |
| IQ4_XS | 16,736 GB | 0,023972 | 93,588% | 0,030353 | 93,333% | 5/7 |
| Q3_K_M | 15,287 GB | 0,065676 | 90,039% | 0,075044 | 90,020% | 5/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 7,16 GB (IQ1_S) hasta 32,64 GB (Q8_0), segun la cuantizacion elegida.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q3_K_M (15,3 GB) con contexto de 32K.
  - RTX 5090 (32 GB): Q5_K_M (21,8 GB) con contexto de 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 (32,6 GB) con contexto de 32K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB): Q8_0 con 32K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) pueden ejecutar Q8_0 con 32K.
- Cabe en GPU de consumo: si, desde una RTX 3090/4090 con Q3_K_M hasta una RTX 5090 con Q5_K_M.
- Opciones de despliegue: llama.cpp b8730 o superior (llama-completion, llama-mtmd-cli para multimodal); el tag endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-GGUF | 30,7B | 32K | Apache 2.0 | GGUF | Cuantizaciones de 7,16 a 32,64 GB; vision via mmproj |
| google/gemma-4-31B | 30,7B | no disponible | Apache 2.0 (segun este repo) | safetensors | Modelo base original, incluye torre de vision |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La distribucion omite la torre de vision en los pesos de texto; para entrada de imagen es obligatorio cargar el mmproj correspondiente con llama-mtmd-cli.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Las cuantizaciones por debajo de 4,5 bpw presentan degradacion notable: Q3_K_M baja al 90,039% de coincidencia top-1 en WikiText-2 frente al 98,647% de Q8_0.
- Varias cuantizaciones de baja tasa (IQ4_NL, IQ3_M, IQ3_S, Q2_K, IQ2_XS, IQ3_XXS, IQ2_M, IQ2_XXS, IQ1_S, IQ2_S, IQ1_M) figuran como "pending" en la model card; su disponibilidad efectiva debe verificarse.
- El "answer check" se mantiene en 5/7 en todas las cuantizaciones medidas, lo que sugiere un limite comun independiente del tamano del fichero.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar los ficheros.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
