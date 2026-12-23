# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una coleccion de cuantizaciones GGUF en formato solo texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs para su uso con llama.cpp. El modelo base pertenece a la familia GLM-4.6V de Zhipu AI (zai-org) y aqui se distribuye con los pesos de vision eliminados, de modo que la inferencia se limita a generacion de texto. Los pesos completos declarados en los metadatos del Hub suman 9.400.279.040 parametros (aproximadamente 9,4 mil millones), lo que situa al modelo en la categoria de 9-10B densos.

La relevancia de esta publicacion radica en que ofrece 18 variantes de cuantizacion (desde Q8_0 de 9,996 GB hasta IQ1_S de 3,118 GB) acompanadas de mediciones de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el compromiso tamano/calidad con datos objetivos. Segun la model card, las variantes Q4_K_M (6,15 GB) e IQ4_XS-imat (5,26 GB) caben en GPUs de 12 GB o superiores y en Apple Silicon con contextos de hasta 128K.

La licencia es MIT, lo que facilita el uso comercial, y el repositorio acumula 23.508 descargas. El modelo esta etiquetado para ingles y coreano, con soporte conversacional y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.6V-Flash; cuantizacion GGUF solo texto) |
| Parametros totales | 9.400.279.040 (9,4B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K segun la model card (con Q4_K_M o IQ4_XS-imat) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (18 variantes) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); sidecar imatrix de 11,02 MB |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base GLM-4.6V-Flash en la informacion disponible. Los metadatos indican que se trata de un modelo de la familia GLM-4.6V de zai-org, del que esta publicacion deriva como cuantizacion con relacion "quantized". El proceso de cuantizacion emplea una matriz de importancia (imatrix) de 11,02 MB y produce variantes K-quant e I-quant (IQ1 a IQ4).

La model card documenta el proceso de evaluacion de la cuantizacion: divergencia KL y acuerdo top-1 frente a la referencia BF16, medidos con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks) y un conjunto held-out de 40 chunks. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Compatibilidad con llama.cpp (`llama-cli -m ... --jinja -ngl 99`), lo que habilita el uso de plantillas de chat via Jinja.
- Soporte de contextos largos de hasta 128K tokens segun la model card (con cuantizaciones Q4_K_M o IQ4_XS-imat).
- Capacidad multimodal eliminada: esta es una version "text-only", por lo que no procesa imagenes pese a derivar de un modelo V (vision).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo thinking ni procesamiento de audio.

## Casos de uso

- Despliegue local en equipos de sobremesa con GPU de 12 GB: usando Q4_K_M (6,15 GB) el modelo cabe en tarjetas como RTX 3060 12GB, RTX 4070 o superiores, permitiendo inferencia de texto sin dependencia de la nube.
- Ejecucion en Apple Silicon: las variantes Q4_K_M e IQ4_XS-imat estan indicadas para Macs con memoria unificada, aprovechando Metal a traves de llama.cpp.
- Generacion de texto en ingles y coreano: el etiquetado de idiomas (en, ko) lo hace adecuado para aplicaciones conversacionales o de generacion de contenido en esos dos idiomas, no en castellano.
- Integracion en pipelines con llama.cpp: al ser GGUF y usar `--jinja`, puede integrarse en servidores locales compatibles con la API de llama.cpp para prototipado de asistentes conversacionales.
- Escenarios con restricciones de memoria muy estrictas: las variantes IQ2 (3,4-3,9 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o en CPUs, aceptando una perdida notable de calidad (acuerdo top-1 del 68-80% segun la tabla).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para investigadores que quieran medir el impacto de la cuantizacion en un modelo de ~9,4B.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica son metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out:

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,996 GB | 0,0007 | 98,59% | 0,0023 | 98,47% |
| Q6_K | 8,246 GB | 0,0020 | 97,68% | 0,0125 | 97,11% |
| Q5_K_M | 6,988 GB | 0,0052 | 96,36% | 0,0195 | 95,44% |
| Q4_K_M | 6,146 GB | 0,0154 | 94,22% | 0,0394 | 93,38% |
| Q4_K_S | 5,751 GB | 0,0171 | 93,95% | 0,0407 | 92,65% |
| IQ4_NL | 5,465 GB | 0,0231 | 93,04% | 0,0698 | 90,92% |
| IQ4_XS-imat | 5,262 GB | 0,0197 | 93,53% | 0,0731 | 92,08% |
| Q3_K_M | 4,967 GB | 0,0538 | 89,25% | 0,0872 | 87,80% |
| IQ3_M | 4,721 GB | 0,0532 | 89,38% | 0,0854 | 87,77% |
| IQ3_S | 4,598 GB | 0,0583 | 89,03% | 0,0941 | 87,03% |
| IQ3_XXS | 4,226 GB | 0,0994 | 85,34% | 0,1503 | 83,53% |
| Q2_K | 4,006 GB | 0,1824 | 80,50% | 0,2639 | 77,96% |
| IQ2_M | 3,946 GB | 0,1583 | 81,93% | 0,2030 | 79,61% |
| IQ2_S | 3,783 GB | 0,2159 | 79,48% | 0,2787 | 76,87% |
| IQ2_XS | 3,626 GB | 0,2534 | 77,79% | 0,3471 | 74,14% |
| IQ2_XXS | 3,443 GB | 0,3427 | 73,97% | 0,5107 | 68,97% |
| IQ1_M | 3,240 GB | 0,5949 | 65,25% | 0,8739 | 60,01% |
| IQ1_S | 3,118 GB | 0,7186 | 62,56% | 1,0391 | 55,22% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,1 GB (IQ1_S) y 10 GB (Q8_0) solo para pesos; el contexto adicional consume memoria KV.
- GPU recomendadas: segun la model card, las variantes Q4_K_M (6,15 GB) e IQ4_XS-imat (5,26 GB) caben en GPUs de 12 GB o superiores, permitiendo hasta 128K de contexto.
- Cabe en consumer GPU: si, en tarjetas de 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090); las variantes IQ2/IQ3 podrian caber en GPUs de 6-8 GB con perdida de calidad.
- Apple Silicon: soportado, segun la model card, en Macs con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli -m GLM-4.6V-Flash-Text-Q4_K_M.gguf --jinja -ngl 99`); no se documentan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de la misma categoria en la informacion disponible. El repositorio menciona "Full rival comparisons: BENCHMARKS.md", pero su contenido no esta incluido en la informacion proporcionada. Como referencia de categoria, el modelo tiene ~9,4B parametros en formato GGUF con licencia MIT, comparable en tamano a modelos densos de 8-10B, pero no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Capacidad multimodal eliminada: al ser una version "text-only", no procesa imagenes aunque el modelo base sea de vision.
- Idiomas limitados: solo ingles y coreano segun el etiquetado; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de alucinacion.
- Perdida de calidad en cuantizaciones bajas: por debajo de Q4_K_M el acuerdo top-1 cae por debajo del 94%, y en IQ2/IQ1 baja al 55-80%, lo que desaconseja esas variantes para uso en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-4.6V-Flash, ya que la cuantizacion hereda sus origenes.
- Caveat de produccion: el repositorio tiene 0 likes y fue creado en noviembre de 2026; no se documenta soporte ni mantenimiento continuado.
- Contexto largo: la afirmacion de 128K procede de la model card y no se acompana de mediciones de calidad en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-text-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/accuracy-by-size.csv
