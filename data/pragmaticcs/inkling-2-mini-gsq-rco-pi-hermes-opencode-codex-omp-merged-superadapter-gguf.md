# pragmaticcs/Inkling-2-Mini-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

Inkling-2-Mini-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF es un checkpoint GGUF publicado por el usuario pragmaticcs que combina el modelo base Inkling-2-Mini de thinkingmachines con la cuantizacion GSQ-RCO de ISTA-DASLab y un SuperAdapter de rango 160 fusionado en los pesos de atencion. El resultado es un unico modelo listo para ejecutar en llama.cpp que integra adaptaciones para cinco harness de codigo agente (pi, Hermes Agent, OpenCode, Codex y Oh My Pi), sin necesidad de cargar un LoRA en tiempo de ejecucion.

El modelo subyacente es un MoE disperso con bucles (looped sparse MoE) de 26.400 millones de parametros totales, 3.400 millones unicos activos y 5.400 millones efectivos tras tres pasadas de bucle sobre las 12 capas centrales, con una ventana de contexto de 1 millon de tokens y soporte multimodal mediante un proyector de vision (mmproj). El repositorio incluye tambien dos modelos borrador de decodificacion especulativa DSpark.

Su relevancia radica en que ofrece un artefacto de despliegue local autocontenido para flujos de programacion agentica con contexto muy largo, manteniendo la asignacion de precision sensible a la sensibilidad de GSQ-RCO en los expertos MoE y evitando el ruido de cuantizacion en la atencion al fusionar el adaptador sobre pesos BF16 nativos almacenados en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped sparse MoE (transformer con bucles; 24 capas fisicas, 12 capas centrales repetidas 3 veces) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B unicos / 5,4 B efectivos (3 pasadas de bucle) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ3_S (~12,9 GB) e IQ3_XXS (~12,1 GB); atencion fusionada almacenada en F32; mmproj en BF16; borradores DSpark en Q8_0 y BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El backbone Inkling-2-Mini emplea un MoE disperso con bucles: 24 capas fisicas en las que las 12 centrales se ejecutan tres veces, lo que eleva los parametros activos efectivos de 3,4 B a 5,4 B sin aumentar el numero de parametros totales (26,4 B). El checkpoint incorpora un SuperAdapter de rango r = 160 con alpha = 320 (ratio alpha/r = 2,0) fusionado matematicamente en las 96 matrices de proyeccion de atencion ({q, k, v, o} en las 24 capas fisicas) mediante la formula W'_l = W_l,base + (alpha/r)·B_l·A_l, acumulada en float64 y almacenada en F32. Los 608 tensores restantes (expertos MoE, puertas de bucle, embeddings, convoluciones cortas, sesgos de posicion relativa, normas y LM head) se conservan intactos byte a byte con la cuantizacion GSQ-RCO original de ISTA-DASLab.

La cuantizacion GSQ-RCO asigna precision de forma no uniforme segun la sensibilidad de cada tensor, de modo que los expertos MoE mantienen su asignacion original sin recuantizar. El repositorio incluye ademas el proyector de vision mmproj en BF16 (~0,64 GB) y dos borradores DSpark de decodificacion especulativa (Q8_0 ~0,40 GB y BF16 ~0,75 GB), espejados del repositorio original de ISTA-DASLab. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con nivel de razonamiento alto (el autor recomienda usar reasoning level `high`).
- Programacion y codigo agente: adaptacion unificada para los harness pi, Hermes Agent, OpenCode, Codex y Oh My Pi (omp).
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y ejecucion de agentes.
- Capacidades multimodales de vision mediante el proyector mmproj incluido.
- Ventana de contexto de 1 millon de tokens para tareas de contexto largo.
- Soporte multilingue (etiquetado como en y multilingual).
- Decodificacion especulativa opcional con los modelos borrador DSpark.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.

## Casos de uso

- Programacion agentica local: el modelo puede operar como agente de codigo en entornos como OpenCode o Codex sin cambiar de adaptador, ya que el SuperAdapter fusiona las cinco adaptaciones de harness en un unico checkpoint.
- Refactorizacion de repositorios grandes: con 1 millon de tokens de contexto puede cargar ficheros y dependencias extensas en una sola ventana para tareas de analisis y modificacion cruzada.
- Asistentes de terminal (CLI) con tool calling: integrado en llama.cpp, puede invocar herramientas del sistema para ejecutar comandos, leer ficheros y encadenar pasos en flujos de Oh My Pi o Hermes Agent.
- Revision de codigo automatizada en CI/CD: el soporte de function calling y razonamiento multi-paso permite analizar diffs, detectar problemas y proponer parches dentro de pipelines.
- Analisis de capturas y diagramas tecnicos: el proyector de vision mmproj habilita la interpretacion de imagenes (diagramas de arquitectura, capturas de error) junto con el codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_S e IQ3_XXS (~12-13 GB) permiten ejecucion local en GPUs de 16-24 GB con llama.cpp.
- Generacion de documentacion tecnica multilingue: el soporte multilingue y el contexto largo facilitan resumir y traducir documentacion extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,1 GB (IQ3_XXS) y 12,9 GB (IQ3_S) solo para los pesos; hay que sumar el proyector de vision (~0,64 GB) si se usa vision y el borrador DSpark (~0,40 GB en Q8_0) si se activa decodificacion especulativa.
- GPU recomendadas: RTX 3090/4090 (24 GB) o superiores; A100 y H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con IQ3_XXS; en 24 GB con IQ3_S y margen para contexto y KV cache.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otros runners compatibles con GGUF segun soporte de la arquitectura looped MoE.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-GSQ-RCO-SuperAdapter (este) | 26,4 B totales / 3,4 B activos | 1M tokens | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B totales / 3,4 B activos | 1M tokens | no disponible | Hugging Face |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4 B totales / 3,4 B activos | 1M tokens | no disponible | GGUF en Hugging Face |
| pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter | 26,4 B totales / 3,4 B activos | 1M tokens | no disponible | Hugging Face (formato no GGUF) |

La diferencia principal frente a los modelos base es la fusion del SuperAdapter de cinco harness en los pesos de atencion y la inclusion de mmproj y borradores DSpark en el mismo repositorio. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, requiere verificacion en tareas criticas.
- Limitaciones de contexto o idioma: aunque se declara multilingue, la etiqueta principal es ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia de los modelos base y adaptadores fusionados.
- El autor recomienda usar reasoning level `high`; otros niveles pueden degradar el comportamiento esperado de los harness.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El checkpoint fusiona el adaptador sobre pesos BF16 y los almacena en F32, lo que incrementa el tamano respecto a una cuantizacion pura de atencion.
- Los borradores DSpark y el mmproj son espejos del repositorio de ISTA-DASLab; su disponibilidad depende del repositorio original.
- El modelo esta orientado a codigo y flujos agenticos; su comportamiento en dominios generales no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/pragmaticcs/Inkling-2-Mini-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GSQ-RCO GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- SuperAdapter sin fusionar: https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Coleccion de harness adapters: https://huggingface.co/collections/harness-hub/inkling-2-mini-harness-adapters-6b123a3810ba76a518e8d6f3
- Patreon del autor: https://www.patreon.com/pragmaticcs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
