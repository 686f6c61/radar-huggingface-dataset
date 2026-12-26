# Xylolabs/Ling-3.2-flash-Uncensored-GGUF

## Resumen
Ling-3.2-flash-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF para llama.cpp del modelo Ling-3.2-flash, un moe nativo multimodal desarrollado por inclusionAI (Arbol/antgroup). Esta version, publicada por Xylolabs, parte del modelo "abliterated" o "uncensored" de hletrd, que elimina las capas de rechazo del modelo original para permitir respuestas sin filtros.

El modelo original cuenta con 560.000 millones de parametros totales, de los cuales se activan 25.000 millones por token, con una arquitectura MoE hibrida lineal y una ventana de contexto de 1 millon de tokens. La cuantizacion aqui publicada requiere hardware de gran escala: incluso la variante Q4_K_M ocupa 345,84 GB y necesita al menos 384 GB de RAM de host con capas no expertas en una GPU de 24 GB o superior.

Su relevancia radica en ofrecer una distribucion practica del modelo para llama.cpp (b13072+) con sidecars MTP de prediccion multi-token para decodificacion especulativa, incluyendo una cuantizacion IQ2_XXS de 168,16 GB, la mas ligera del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (mixture-of-experts con capas KDA y MLA gated) |
| Parametros totales | 563.946.483.520 (metadatos del Hub, ~560B) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens (modelo original); ejemplos de la model card usan `-c 4096` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (167 GB a 600 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), multihilo en archivos por split |

## Arquitectura y entrenamiento
El modelo base original, inclusionAI/Ling-3.2-flash, emplea una arquitectura MoE hibrida "Hybrid-linear MoE" con 63 capas KDA y 9 capas MLA gated, relacion 7:1, ademas de 4 capas densas y experts enrutados. El modelo es nativo multimodal y soporta entradas de texto, imagen y video en una ventana de 1M de tokens. No se especifican datos sobre el conjunto de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

El repositorio de Xylolabs ofrece cuantizaciones GGUF del modelo "abliterated" (hletrd/Ling-3.2-flash-Uncensored), que parte del modelo original y elimina la capa de alineacion para evitar rechazos. La distribucion incluye sidecars MTP (Multi-Token Prediction) de la capa 72 para decodificacion especulativa en llama.cpp, con tasas de aceptacion del 59,0% y mejoras de hasta 1,12x en velocidad de decodificacion (11,00 a 12,28 tok/s) frente a estos sidecars.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de tareas de ingenieria multistep (segun el modelo original, 72,1% en DeepSWE).
- Tareas terminales cientificas (19,1% en Terminal-Bench-Science 0.1).
- Extraccion de texto, tablas y formulas de documentos profesionales (92,1 en OmniDocBench 1.5).
- Capacidad multimodal nativa en el modelo base (texto, imagen y video), aunque esta cuantizacion es de texto para llama.cpp.
- Soporte de tool calling y function calling propio del modelo original (no se detalla en la informacion del repositorio GGUF).
- Multi-step reasoning y capacidad de agente.
- Decodificacion especulativa con sidecar MTP.
- Idiomas: no disponibles.

## Casos de uso
- Aplicaciones conversacionales sin filtros: la version abliterated evita rechazos (0/20 en la tabla de refusal), adecuada para entornos de investigacion que necesitan respuestas sin cercenar contenido.
- Extraccion de datos de documentos largos: el contexto de 1M tokens del modelo base permite procesar expedientes, informes o contratos completos, extrayendo texto y tablas.
- Generacion de codigo asistida en pipelines: llama.cpp con MTP puede integrarse en herramientas de desarrollo para autocompletado y generacion a partir de descripciones.
- Automatizacion de flujos de agentes: la ventana larga y la capacidad multistep permiten ejecutar tareas encadenadas con tool calling sobre codigo base real.
- Investigacion de alineacion y seguridad: el modelo abliterated sirve para estudiar el comportamiento sin guardrails y comparar contra el modelo original alineado.
- Analisis de documentos cientificos: las puntuaciones en document understanding (OmniDocBench) lo avalan para extraer formulas y tablas en lotes.
- Asistentes de escritura creativa sin censura: la ausencia de rechazos permite generar contenido variado sin bloqueos por parte del modelo.

## Benchmarks y rendimiento
Las metricas del repositorio GGUF se refieren a calidad de cuantizacion y no a benchmarks de capacidades del modelo. Datos del modelo base original (Ling-3.2-flash):

| Benchmark | Resultado |
|---|---|
| DeepSWE (tareas de ingenieria) | 72,1% |
| Terminal-Bench-Science 0.1 | 19,1% |
| Artificial Analysis Intelligence Index v5.0.2 | 33 |
| GDP.pdf (all-pass rate) | 24,8% |
| OmniDocBench 1.5 | 92,1 |
| AA-Briefcase v1.1 (Elo) | 1,534 |

Comparativa de cuantizaciones (segun la model card, medida en llama.cpp contra Q8_0):

| Cuantizacion | Tamano | Bits/peso | Mean KL | Top-1 | Aciertos | Rechazos (20) | Archivos |
|---|---:|---:|---:|---:|---:|---:|---|
| IQ2_XXS | 168,16 GB | 2,39 | 0,55101 | 78,00% | 5/7 | 0/20 | 4 |
| IQ2_S | 202,38 GB | 2,87 | 0,45299 | 80,34% | 7/7 | 0/20 | 5 |
| IQ3_M | 264,06 GB | 3,75 | 0,29154 | 85,48% | 7/7 | 0/20 | 6 |
| Q3_K_M | 286,54 GB | 4,06 | 0,18603 | 88,61% | 6/7 | 0/20 | 7 |
| IQ4_XS | 317,92 GB | 4,51 | 0,13187 | 91,04% | 7/7 | 0/20 | 8 |
| Q4_K_M | 345,84 GB | 4,91 | 0,12407 | 91,41% | 7/7 | 0/20 | 8 |
| Q5_K_M | 415,23 GB | 5,89 | 0,09324 | 92,75% | 6/7 | 0/20 | 10 |
| Q8_0 | 599,64 GB | 8,51 | 0,00000 | 100,00% | 6/7 | 0/20 | 14 |

Rendimiento MTP (sidecars contra Q8_0 en una NVIDIA H200):

| Sidecar | Tamano | Tasa de aceptacion | Decodificacion (tok/s) |
|---|---:|---:|---:|
| mtp-Ling-3.2-flash-Uncensored-Q4_K_M.gguf | 6,20 GB | 59,0% | 1,12x (11,00 -> 12,28) |
| mtp-Ling-3.2-flash-Uncensored-Q8_0.gguf | 10,07 GB | 59,0% | 0,89x (11,00 -> 9,81) |

## Requisitos de hardware
- **Q4_K_M**: 384 GB+ de RAM de host con las capas no expertas en una GPU de 24 GB o mas; el repositorio recomienda `-ngl 99 -ot 'exps=CPU'`.
- **Q8_0**: 599,64 GB de almacenamiento; probado en una NVIDIA H200 con 11,00 tok/s de decodificacion sin MTP.
- **IQ2_XXS**: 168,16 GB, la opcion para hosts con memoria limitada (por debajo de 4,5 bits por peso).
- No cabe en GPU de consumo: las cuantizaciones minimas superan ampliamente los 24-48 GB de las RTX 4090/3090; se requiere hospedaje en CPU con offloading parcial a GPU o servidores con H200/A100 de 80 GB.
- Opciones de despliegue: llama.cpp b13072+ (llama-cli y llama-server), con endpoints compatibles.
- Sidecars MTP para decodificacion especulativa: `--spec-type draft-mtp`, `--spec-draft-ngl 99`, `--spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Ling-3.2-flash-Uncensored (este repo) | 560B totales / 25B activos | 1M tokens (modelo base) | MIT | Hugging Face, GGUF parcela |
| Ling-3.1-flash-1019 | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| GLM-5.3-Flash (max effort) | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

Segun los datos de la model card, Ling-3.2-flash supera a Ling-3.1-flash-1019 en DeepSWE (72,1% frente a 59,7%), Terminal-Bench-Science (19,1% frente a 4,3%) y GDP.pdf (24,8% frente a 12,6%), y a GLM-5.3-Flash (max effort) en AA-Briefcase v1.1 (Elo 1.534 frente a 1.448).

## Limitaciones y advertencias
- Modelo "abliterated": la eliminacion de guardrails puede generar contenido sensible, peligroso o inexacto; no se recomienda su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; los benchmarks muestran aciertos de 5/7 o 6/7 en tareas controladas, no un rendimiento perfecto.
- Licencia MIT que hereda del modelo original; revisar los archivos LICENSE y NOTICE del repositorio.
- El modelo cuantizado esta enfocado solo a texto para llama.cpp; las capacidades multimodales del modelo base (imagen, video) no estan disponibles en esta distribucion.
- Requisitos de hardware extremos: incluso IQ2_XXS ocupa 168 GB; no es viable en estaciones de trabajo convencionales.
- La tabulacion de idiomas no esta disponible; no se garantiza cobertura multilingue concreta en este repositorio.
- Los splits deben mantenerse juntos en una misma carpeta; el uso incorrecto de archivos puede corromper la cuantizacion.
- La cuantizacion por debajo de 4,5 bits/peso degrada notablemente la calidad (Mean KL entre 0,29 y 0,55 frente a 0 en Q8_0).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF
- Modelo base alineado: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Modelo uncensored upstream: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Repositorio GGUF de referencia: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- InclusionAI en Hugging Face: https://huggingface.co/inclusionAI
