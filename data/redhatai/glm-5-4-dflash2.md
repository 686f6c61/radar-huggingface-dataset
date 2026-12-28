# RedHatAI/GLM-5.4-DFlash2

## Resumen

GLM-5.4-DFlash2 es un modelo borrador (drafter) de 1.921.442.432 parametros en BF16 disenado para decodificacion especulativa sobre el modelo verificador zai-org/GLM-5.4. Lo publica RedHatAI y se entrena con la libreria Speculators del proyecto vLLM. Su funcion no es generar respuestas finales, sino proponer hasta siete tokens en paralelo que el modelo verificador valida en un unico paso, reduciendo la latencia de decodificacion del modelo base.

Tecnicamente es un decoder compacto de cinco capas con convoluciones locales y atencion con ventana deslizante de 2.048 tokens, alimentado por los estados ocultos de cinco capas concretas del verificador (82, 88, 94, 100 y 106). El bloque de borrador consta de un token ancla mas siete predicciones, con un selector de candidatos de rango 256 y top 16 sobre un vocabulario de 154.880 entradas.

Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal para mejorar el throughput de modelos grandes en produccion, y este borrador esta publicado con configuracion lista para vLLM (metodo dflash) y metricas de aceptacion medidas por posicion sobre conjuntos como GSM8K, HumanEval, MATH-500, MBPP, MT-Bench, SPEED-Bench y MRCR de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de 5 capas Qwen3 con convoluciones locales; atencion con 96 cabezas de query, 12 cabezas KV, dimension de cabeza 64 y ventana deslizante de 2.048 tokens; hidden size 6.144, FFN 12.288 |
| Parametros totales | 1.921.442.432 (BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atencion del borrador de 2.048 tokens; el modelo verificador GLM-5.4 se sirvio con max-model-len 32.768 y se probo con ventanas de hasta 1.048.576 tokens en MRCR |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el ejemplo de vLLM usa kv_cache_dtype auto para el borrador) |
| Idiomas soportados | No disponibles (la model card solo reporta una categoria Multilingua en SPEED-Bench, sin listado de idiomas) |
| Licencia | other |
| Formato de pesos | safetensors, con custom_code y libreria speculators |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa, no un modelo generativo autonomo. Toma como entrada los estados ocultos del verificador GLM-5.4 en las capas [82, 88, 94, 100, 106] y los procesa con cinco capas decoder de tipo Qwen3 con convoluciones locales. La atencion usa 96 cabezas de query y 12 cabezas KV con dimension de cabeza 64 y una ventana deslizante de 2.048 tokens, lo que limita el coste computacional del borrador independientemente de la longitud del contexto del verificador.

El bloque de borrador emite un token ancla mas siete predicciones por paso, con `sample_from_anchor=false`. Un selector de candidatos de rango 256 y top 16 restringe el espacio de busqueda sobre un vocabulario de 154.880 entradas, con token de mascara en el ID 154856. El entrenamiento se realizo con la libreria Speculators del proyecto vLLM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Proposicion paralela de hasta siete tokens por paso de verificacion, con ancla y bloque de siete predicciones.
- Integracion nativa con vLLM mediante `--speculative-config` con metodo `dflash`, backend de atencion FLASH_ATTN y metodo de rechazo por bloque.
- Aceptacion probabilistica (`draft_sample_method: probabilistic`) y rechazo por bloque (`rejection_sample_method: block`).
- Funcionamiento con verificadores servidos en tensor-parallel-size 8, max-model-len 32.768 y 128 secuencias concurrentes segun el ejemplo de la model card.
- Soporte de contexto largo: se midio aceptacion en peticiones MRCR de ocho agujas con ventana de 1.048.576 tokens y prompts de hasta 1.048.033 tokens.
- Rendimiento de aceptacion medido en tareas de codigo, matematicas, razonamiento, RAG, resumen, escritura, humanidades, STEM, QA, roleplay y multilingue a traves de SPEED-Bench.
- No realiza generacion final de respuestas, tool calling, agentes ni vision por si mismo: esas capacidades pertenecen al verificador GLM-5.4.

## Casos de uso

- Aceleracion de inferencia de GLM-5.4 en produccion: desplegar el verificador con `--speculative-config` apuntando a RedHatAI/GLM-5.4-DFlash2 y `num_speculative_tokens: 7` para reducir el tiempo por token generado, con aceptacion medida del 77,25% en GSM8K y longitud de aceptacion de 6,4076 tokens.
- Servicio de generacion de codigo de baja latencia: el borrador mantiene una aceptacion del 71,11% en HumanEval y del 58,59% en la categoria Coding de SPEED-Bench, adecuado para asistentes de autocompletado donde el coste dominante es la latencia por token.
- Pipelines de RAG sobre documentos largos: con una aceptacion del 61,02% en la categoria RAG de SPEED-Bench y del 60,34% en resumen, el borrador acelera respuestas basadas en material de referencia sin tocar la calidad del verificador.
- Razonamiento matematico por lotes: aceptacion del 66,63% en MATH-500 y 61,42% en MBPP, util en tareas offline de evaluacion o generacion masiva donde interesa el throughput agregado.
- Atencion al cliente con contexto muy largo: en MRCR con ventana de 1.048.576 tokens se mantiene una longitud de aceptacion entre 4,77 y 5,56 tokens segun el tramo de prompt, lo que permite servir conversaciones de cientos de miles de tokens sin degradacion severa de la aceleracion.
- Despliegues multilingues y de resumen: aceptacion del 56,93% en Multilingua y del 60,34% en resumen en SPEED-Bench, adecuado para servicios de sintesis y traduccion sobre GLM-5.4.
- Evaluacion comparativa de tecnicas especulativas: el modelo sirve como referencia reproducible para medir aceptacion por posicion (Pos 1 a Pos 7) frente a otros borradores o a verificacion adaptativa desactivada.

## Benchmarks y rendimiento

La model card no puntua precision de tarea, sino eficiencia de decodificacion: longitud de aceptacion (un token del verificador mas los tokens de borrador aceptados) y tasa de aceptacion de borrador. Se midieron 2.643 peticiones, todas completadas con exito, con verificacion adaptativa desactivada.

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion de borrador | Pos 1 | Pos 4 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 6,4076 | 77,25% | 94,04% | 76,82% | 61,34% |
| HumanEval | 164 | 5,9775 | 71,11% | 91,97% | 70,01% | 53,06% |
| MATH-500 | 500 | 5,6638 | 66,63% | 88,83% | 64,86% | 48,73% |
| MBPP | 500 | 5,2992 | 61,42% | 88,58% | 59,31% | 39,26% |
| MT-Bench | 160 | 3,8672 | 40,96% | 78,84% | 35,29% | 17,19% |

SPEED-Bench (split cualitativo, 11 categorias, 1.138 peticiones):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion de borrador |
|---|---:|---:|---:|
| Coding | 89 | 5,1012 | 58,59% |
| Humanities | 88 | 3,4053 | 34,36% |
| Math | 98 | 3,7576 | 39,39% |
| Multilingual | 80 | 4,9851 | 56,93% |
| QA | 80 | 3,8547 | 40,78% |
| RAG | 105 | 5,2712 | 61,02% |
| Reasoning | 190 | 4,2124 | 45,89% |
| Roleplay | 158 | 2,9586 | 27,98% |
| STEM | 86 | 3,6625 | 38,04% |
| Summarization | 80 | 5,2240 | 60,34% |
| Writing | 84 | 3,4445 | 34,92% |
| Pooled | 1.138 | 3,8125 | 40,18% |

El informe AIPerf por categoria pondera cada categoria por igual y obtiene una longitud media de aceptacion de 4,17.

Contexto largo (MRCR de ocho agujas, ventana de 1.048.576 tokens, dos clientes concurrentes, prompt mas largo de 1.048.033 tokens):

| Tokens de prompt | Peticiones completadas | Longitud de aceptacion | Aceptacion de borrador |
|---|---:|---:|---:|
| 0-8.192 | 107 | 5,5599 | 65,14% |
| 8.193-16.384 | 95 | 4,8567 | 55,10% |
| 16.385-32.768 | 98 | 4,8328 | 54,75% |
| 32.769-65.536 | 99 | 4,7724 | 53,8 |

## Requisitos de hardware

- El borrador pesa 1.921.442.432 parametros en BF16 y el repositorio ocupa 3,8 GB, por lo que cabe holgadamente en una GPU de consumo de 8-12 GB si se sirve aislado.
- En el ejemplo de la model card el borrador se ejecuta junto a GLM-5.4 con `--tensor-parallel-size 8`, `--max-model-len 32768` y `--max-num-seqs 128`; el requisito real de VRAM lo domina el verificador, no el borrador.
- El despliegue del verificador en ese ejemplo usa `--attention-backend FLASHINFER_MLA_SPARSE` y `--kv-cache-dtype nvfp4_ds_mla`, mientras que el borrador emplea FLASH_ATTN y `kv_cache_dtype: auto`.
- Motor de inferencia: vLLM con la libreria speculators y configuracion `speculative-config` de metodo dflash. No se documentan opciones para llama.cpp, Ollama ni TGI.
- GPU concretas recomendadas: no disponibles en la informacion proporcionada. La configuracion de referencia asume un nodo de 8 GPUs con tensor-parallel-size 8.
- Latencia y throughput: no disponibles como valores absolutos; las metricas publicadas son de aceptacion por posicion, no de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros borradores de decodificacion especulativa ni resultados comparativos frente a alternativas.

## Limitaciones y advertencias

- La model card mide solo eficiencia de decodificacion; la precision de tarea no fue evaluada en estos experimentos.
- No es un modelo autonomo: sin el verificador GLM-5.4 y la configuracion de vLLM con metodo dflash no produce respuestas utiles.
- La aceptacion cae de forma marcada en tareas abiertas y conversacionales: roleplay (27,98%), humanidades (34,36%) y escritura (34,92%) se situan muy por debajo de GSM8K (77,25%). El beneficio de velocidad no es uniforme entre cargas.
- Los resultados se obtuvieron con verificacion adaptativa desactivada, factor que debe replicarse para reproducir las cifras.
- Requiere `custom_code` y la libreria speculators, lo que anade dependencias de ejecucion especificas frente a un despliegue vLLM estandar.
- La licencia es `other`, sin terminos de uso comercial explicitados en la informacion disponible: es necesario revisar el texto completo de la licencia en el repositorio antes de un uso en produccion.
- No se enumeran sesgos conocidos, idiomas soportados ni riesgos de alucinacion propios del borrador en la informacion disponible; el borrador no decide el contenido final, que depende del verificador.
- La ventana de atencion del borrador es de 2.048 tokens y depende de estados ocultos especificos de las capas [82, 88, 94, 100, 106] de GLM-5.4, por lo que no es portable a otro verificador sin reentrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RedHatAI/GLM-5.4-DFlash2
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Revision concreta del modelo base citada en la model card: https://huggingface.co/zai-org/GLM-5.4/tree/e123c583d8cea643b7fec941d9b4b925a4ca4c2b
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
- Dataset MRCR (OpenAI), revision usada en las pruebas: https://huggingface.co/datasets/openai/mrcr/tree/f4c69fae7cf81f7ca26b9fee34b392a50f6b8a1d/8needle
- Resultados SPEED-Bench del repositorio (ruta relativa `eval/speed_bench_qualitative.csv`)
- Medias AIPerf por categoria (rutas relativas `eval/acceptance_length_by_category.csv` y `eval/acceptance_rate_by_category.csv`)
