# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su ejecucion con llama.cpp. El modelo base es un transformer de 27B de parametros (26.895.998.464 segun los metadatos del Hub) con capacidad multimodal de tipo image-text-to-text, orientado a generacion de texto, razonamiento y conversacion.

La publicacion es relevante porque ofrece 15 variantes de cuantizacion entre 7,150 GB (IQ1_S) y 28,596 GB (Q8_0), con tablas de divergencia KL frente a los pesos BF16 de referencia, lo que permite elegir el compromiso entre memoria, velocidad y fidelidad al modelo original. Los ficheros incluyen los pesos de texto del modelo base y dos proyectores de vision opcionales, y requieren llama.cpp b12343 o posterior.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repo ocupa 210,3 GB y acumula 29.086 descargas. Los idiomas declarados en los metadatos son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.6-27B con proyectores de vision opcionales (detalles arquitectonicos no disponibles en la informacion proporcionada) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No disponible (no consta como modelo MoE en la informacion proporcionada) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor (32K en configuraciones de 24 GB y 32 GB; 128K con 48 GB y Q8_0) |
| Tipos de cuantizacion | Q8_0 (28,596 GB), Q6_K (22,431 GB), Q5_K_M (19,219 GB), Q4_K_M (16,817 GB), IQ4_NL (15,802 GB), Q4_K_S (15,586 GB), Q3_K_M (13,301 GB), IQ3_S (12,419 GB), IQ3_XXS (11,186 GB), Q2_K (10,712 GB), IQ2_M (10,005 GB), IQ2_S (9,363 GB), IQ2_XXS (8,433 GB), IQ1_M (7,631 GB), IQ1_S (7,150 GB) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B en la documentacion proporcionada, salvo que se trata de un modelo de 27B de parametros con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Xylolabs indica que los ficheros llama.cpp incluyen el modelo de texto y dos proyectores de vision opcionales, y que el fichero Q4_K_M no incluye capa MTP (multi-token prediction).

Respecto al proceso de cuantizacion, la model card documenta el uso de imatrix (etiqueta `imatrix` en los metadatos del Hub) y, en el changelog de 2026-12-07, la reconstruccion del fichero Q8_0 mediante OBS/GPTQ por bloques. Los pesos de referencia son BF16 y el autor publica metricas de divergencia KL y acuerdo top-1 frente a esa referencia para cada cuantizacion. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento configurable mediante el flag `--reasoning off` de llama.cpp.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante los dos proyectores de vision incluidos; para imagenes se recomienda usar `llama-mtmd-cli` con las cuantizaciones Q8_0 o Q6_K.
- Comprension y generacion en ingles y coreano.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el modo `--jinja` de llama.cpp.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Descripcion y analisis de imagenes en local: mediante `llama-mtmd-cli` con Q6_K o Q8_0 y los proyectores de vision, se pueden generar descripciones o extraer informacion de capturas y fotografias sin salir del entorno del usuario.
- Asistente conversacional multilingue coreano-ingles: el modelo declara soporte para en y ko, por lo que encaja en aplicaciones de atencion al cliente o soporte que alternen ambos idiomas.
- Generacion de texto con requisitos de privacidad: al ejecutarse con llama.cpp en hardware propio, los datos no salen de la maquina; adecuado para documentos internos en empresas con restricciones de cumplimiento.
- Razonamiento en ventanas largas: con Q8_0 en 48 GB de memoria se pueden mantener hasta 128K tokens de contexto, util para resumen de informes extensos o analisis de repositorios de codigo.
- Despliegue en estaciones de trabajo de 24-32 GB: la tabla del autor indica que Q4_K_M (16,8 GB) funciona con 32K de contexto en 24 GB y Q6_K (22,4 GB) en 32 GB, lo que permite prototipos en GPUs de consumo o workstations economicas.
- Integracion en pipelines de generacion de codigo o documentacion: el modelo responde una pipeline de text-generation y es compatible con `--jinja`, por lo que puede invocarse desde scripts y agentes de programacion mediante llama.cpp.
- Experimentacion en investigacion: la disponibilidad de 15 niveles de cuantizacion con metricas KL permite estudiar el impacto de la compresion en la calidad de salida sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). El autor publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770 % | 0,000940 | 98,873 % |
| Q6_K | 22,431 GB | 0,005024 | 97,873 % | 0,002893 | 97,833 % |
| Q5_K_M | 19,219 GB | 0,008608 | 96,941 % | 0,006594 | 97,157 % |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569 % | 0,019468 | 95,510 % |
| IQ4_NL | 15,802 GB | 0,025565 | 94,093 % | 0,029174 | 94,176 % |
| Q4_K_S | 15,586 GB | 0,025950 | 94,343 % | 0,028311 | 94,618 % |
| Q3_K_M | 13,301 GB | 0,064062 | 89,877 % | 0,082064 | 90,137 % |
| IQ3_S | 12,419 GB | 0,071541 | 89,892 % | 0,092404 | 89,461 % |
| IQ3_XXS | 11,186 GB | 0,104523 | 86,946 % | 0,138226 | 87,020 % |
| Q2_K | 10,712 GB | 0,157420 | 83,627 % | 0,214781 | 82,990 % |
| IQ2_M | 10,005 GB | 0,175375 | 83,074 % | 0,228335 | 82,167 % |
| IQ2_S | 9,363 GB | 0,262097 | 79,549 % | 0,301953 | 79,922 % |
| IQ2_XXS | 8,433 GB | 0,338402 | 75,951 % | 0,401169 | 75,667 % |
| IQ1_M | 7,631 GB | 0,636677 | 66,853 % | 0,692522 | 68,480 % |
| IQ1_S | 7,150 GB | 0,883643 | 61,284 % | 0,920365 | 62,529 % |

## Requisitos de hardware

- VRAM estimada: entre 7,150 GB (IQ1_S) y 28,596 GB (Q8_0) solo para pesos; hay que anadir la memoria del contexto KV y, en su caso, los proyectores de vision.
- Configuraciones recomendadas por el autor: 24 GB de memoria con Q4_K_M (16,8 GB) y contexto de 32K; 32 GB con Q6_K (22,4 GB) y contexto de 32K; 48 GB con Q8_0 (28,6 GB) y contexto de 128K.
- GPU de consumo: con 24 GB (por ejemplo, RTX 4090) cabe Q4_K_M a 32K de contexto; con 16 GB o menos solo caben cuantizaciones de Q3_K_M hacia abajo, con perdida apreciable de fidelidad segun la tabla KL.
- GPU de datacenter: A100 de 40/80 GB, H100 y similares permiten Q8_0 con contexto largo (128K en 48 GB o mas).
- Despliegue: llama.cpp (version b12343 o posterior), `llama-cli` para texto y `llama-mtmd-cli` para imagenes; tambien es posible descargar directamente con `llama-cli -hf Xylolabs/Qwen3.6-27B-GGUF:Q6_K --jinja --reasoning off`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | 26,9B | Hasta 128K (segun configuracion) | GGUF (15 cuantizaciones) | Apache 2.0 | Incluye proyectores de vision y metricas KL por cuantizacion |
| Qwen/Qwen3.6-27B | No disponible en la informacion proporcionada | No disponible | Pesos BF16 de referencia | No disponible en la informacion proporcionada | Modelo base a partir del cual se cuantiza |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M muestran un acuerdo top-1 inferior al 90 % frente a la referencia BF16 (IQ1_S baja al 61,284 %), por lo que no son adecuadas para tareas sensibles a la precision.
- Para entrada de imagenes el autor recomienda usar Q8_0 o Q6_K con `llama-mtmd-cli`; usar cuantizaciones bajas con vision puede degradar la calidad de forma no medida.
- El fichero Q4_K_M no incluye capa MTP, segun la model card.
- Los idiomas declarados son solo ingles y coreano; no hay datos sobre el comportamiento en castellano.
- Requiere llama.cpp b12343 o posterior; versiones anteriores pueden no cargar los ficheros correctamente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y los terminos del modelo base Qwen/Qwen3.6-27B antes de desplegarlo en produccion.
- El repo ocupa 210,3 GB; descargar solo el fichero de cuantizacion necesario con la sintaxis `:Q6_K` de llama.cpp evita descargar el total.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3.6-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release b12343 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repositorio): ./BENCHMARKS.md
