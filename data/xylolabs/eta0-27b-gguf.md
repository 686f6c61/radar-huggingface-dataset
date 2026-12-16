# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la versión cuantizada en formato GGUF del modelo OpenMOSS-Team/ETA0-27B, un modelo multimodal de 27.000 millones de parámetros (26.895.998.464 pesos según los metadatos del Hub) desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo está diseñado como agente encarnado (embodied agent): lee múltiples vistas de cámara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el entorno ejecuta, devolviendo observaciones para que el modelo compruebe el resultado y ajuste su acción siguiente.

Se trata de un derivado afinado de Qwen3.8-27B, con soporte de entrada imagen-texto (pipeline `image-text-to-text`). Esta ficha se centra en el repositorio de cuantizaciones de Xylolabs, que publica el rango completo de cuantizaciones GGUF (desde Q8_0 hasta IQ1_S) para ejecutar el modelo con `llama.cpp` en hardware con memoria limitada, incluyendo proyectores de visión BF16 y Q8_0 (`mmproj`).

El interés actual del repositorio radica en que ofrece una tabla de precisión medida experimentalmente (divergencia KL frente a BF16, top-1 de acuerdo y comprobación de respuestas) para cada cuantización sobre WikiText-2, chat y texto reservado, lo que permite evaluar el compromiso entre tamaño en disco y degradación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (configuracion `Qwen3_5ForCond...` segun la model card del modelo base); derivado de Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S; proyectores de vision BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`); el checkpoint base usa Safetensors (18 shards numerados + `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un checkpoint BF16 completo ("JSON Step 2279") afinado a partir de Qwen3.8-27B por el equipo OpenETA. La configuración del modelo referencia la clase `Qwen3_5ForCond...`, lo que indica una arquitectura transformer multimodal con acondicionamiento sobre entradas de visión (vistas de cámara) y estado del robot. El checkpoint original incluye 18 shards de Safetensors numerados más un archivo adicional `model-mtp.safetensors` con pesos entrenados de predicción multi-token (MTP); los pesos MTP se omiten en esta cuantización GGUF porque están inicializados a cero en esta revisión. Los pesos de borrador de DFlash2 y los pesos NVFP4 son artefactos separados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de Xylolabs se realizó con OBS/GPTQ y una matriz de importancia (imatrix), generando el rango de cuantizaciones Q8_0 hasta IQ1_S. El modelo se ejecuta con `llama.cpp` (build b12973 o posterior) y requiere pasar `--mmproj` con el proyector de visión para la entrada de imagen. La evaluación del modelo base empleó inferencia TP2 con DFlash2 (K=7) sobre simulación en CPU.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa múltiples vistas de cámara junto con estado del robot y razona sobre el siguiente paso.
- Emisión de llamadas a herramientas estructuradas: el modelo produce tool calls que el entorno OpenETA ejecuta, devolviendo observaciones para el ajuste iterativo de la acción.
- Razonamiento multi-paso y bucle de agente: el ciclo observar-razonar-actuar-comprobar está integrado en el diseño del modelo.
- Entrada de imagen: soporte de visión mediante proyectores `mmproj-ETA0-27B-BF16.gguf` o `mmproj-ETA0-27B-Q8_0.gguf`.
- Conversación: el repositorio incluye la etiqueta `conversational` y la model card indica el uso de plantilla de chat (`--jinja`).
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo lee vistas de cámara y estado del robot, emite llamadas a herramientas y ajusta su acción tras recibir observaciones. Los resultados publicados en LIBERO (89,75% de éxito) y LIBERO-Pro (82,38%) lo respaldan para este escenario.
- Evaluación de políticas de agente encarnado: sirve como política de referencia en benchmarks como RoboCasa Cosmos (52,30% de éxito), donde el bucle de tool calling y comprobación de resultados es el mecanismo central.
- Prototipado de agentes robóticos en hardware con memoria limitada: las cuantizaciones IQ4_XS (14,07 GB) o Q4_K_M (16,30 GB) permiten ejecutar el modelo en GPUs de consumo con pérdida de precisión medida y acotada (KL medio de 0,069 y 0,045 respectivamente).
- Investigación en razonamiento multimodal con imágenes: la combinación de entradas de imagen y salidas estructuradas permite experimentar con tareas de percepción y planificación sin necesidad de un entorno robótico físico.
- Integración en pipelines de agentes con `llama.cpp`: el servidor `llama-server` con `--jinja` y `--mmproj` expone el modelo como endpoint compatible con APIs de chat, útil para conectar con orquestadores de agentes.
- Análisis de compromiso precisión-memoria: la tabla de divergencia KL y top-1 por cuantización permite seleccionar la cuantización óptima para un presupuesto de VRAM concreto en despliegues de investigación.
- Generación de código y texto conversacional: al ser un derivado de Qwen3.8-27B, conserva capacidades generales de generación de texto y conversación, aunque no se han publicado benchmarks específicos para estas tareas.

## Benchmarks y rendimiento

Resultados de simulación del modelo base ETA0-27B (checkpoint BF16, inferencia TP2 con DFlash2 K=7, simulación en CPU):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts cuentan como fallos; se excluyeron dos fallos de compresión de contexto clasificados como errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos).

Precisión de las cuantizaciones GGUF frente a BF16 (medida en NVIDIA H200 con `llama.cpp` b12973, `-ngl 99`):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Q8_0 | 28,60 GB | 0,000767 | 99,00% | 0,029965 | 98,02% | 0,000885 | 98,80% | 0,010539 | 38/40 |
| Q6_K | 21,77 GB | 0,001712 | 98,28% | 0,050997 | 97,18% | 0,002995 | 98,21% | 0,018568 | 36/40 |
| Q5_K_M | 19,70 GB | 0,003076 | 97,72% | 0,058843 | 96,95% | 0,005651 | 97,46% | 0,022523 | 39/40 |
| Q4_K_M | 16,30 GB | 0,009758 | 95,37% | 0,107512 | 94,67% | 0,018343 | 95,08% | 0,045204 | 39/40 |
| Q4_K_S | 15,25 GB | 0,012316 | 95,18% | 0,127915 | 94,06% | 0,024201 | 95,16% | 0,054811 | 39/40 |
| IQ4_XS | 14,07 GB | 0,017091 | 94,36% | 0,158258 | 93,40% | 0,031674 | 94,16% | 0,069008 | 40/40 |
| Q3_K_M | 12,94 GB | 0,035436 | 91,50% | 0,203889 | 91,44% | 0,063045 | 91,72% | 0,100790 | 38/40 |
| IQ3_S | 12,00 GB | 0,047791 | 90,30% | 0,325821 | 89,18% | 0,083048 | 90,03% | 0,152220 | 36/40 |
| IQ3_XXS | 11,47 GB | 0,068247 | 88,56% | 0,426601 | 86,51% | 0,113606 | 88,55% | 0,202818 | 37/40 |
| Q2_K | 9,68 GB | 0,110507 | 85,18% | 0,444262 | 85,04% | 0,180393 | 84,82% | 0,245054 | 38/40 |
| IQ2_XS | 9,52 GB | 0,172757 | 82,22% | 0,818224 | 78,37% | 0,261935 | 81,54% | 0,417639 | 38/40 |
| IQ2_XXS | 7,34 GB | 0,284173 | 76,45% | 0,776469 | 76,37% | 0,410765 | 75,25% | 0,490469 | 38/40 |
| IQ1_S | 6,23 GB | 0,658222 | 65,27% | 1,296433 | 65,83% | 0,756456 | 66,25% | 0,903704 | 30/40 |

Las cuantizaciones por debajo de 4,5 bpw están marcadas por el autor como destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 6,23 GB (IQ1_S) hasta 28,60 GB (Q8_0), segun la tabla de tamanos del repositorio; a esto se suma la memoria del proyector de vision (`mmproj` BF16 o Q8_0) y la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: el autor midio la precision en NVIDIA H200; el modelo base se evaluo con inferencia TP2. Para cuantizaciones Q4_K_M (16,30 GB) o Q5_K_M (19,70 GB) se recomienda una GPU con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si. Las cuantizaciones IQ4_XS (14,07 GB), Q4_K_S (15,25 GB) y Q4_K_M (16,30 GB) caben en GPUs de 24 GB (RTX 3090, RTX 4090); IQ3_S (12,00 GB) y Q3_K_M (12,94 GB) caben en GPUs de 16 GB; IQ2_XS (9,52 GB) y Q2_K (9,68 GB) caben en GPUs de 12 GB; IQ1_S (6,23 GB) cabe en GPUs de 8 GB.
- Opciones de despliegue: `llama.cpp` (build b12973 o posterior) con `llama-server -m ETA0-27B-Q4_K_M.gguf -ngl 99 --jinja` y `--mmproj mmproj-ETA0-27B-BF16.gguf` (o Q8_0) para entrada de imagen. No se mencionan otras opciones de despliegue en la informacion disponible.
- Latencia y throughput: no disponible. El tiempo medio por episodio exitoso en simulacion (6 min 13 s en LIBERO, 19 min 20 s en RoboCasa Cosmos) incluye simulacion e inferencia, pero no desglosa latencia por token.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. El unico punto de referencia documentado es el modelo base sin cuantizar (OpenMOSS-Team/ETA0-27B, BF16), frente al cual se miden las divergencias KL de la tabla de precision.

## Limitaciones y advertencias

- Los resultados de simulacion (79,79% global) describen este checkpoint bajo la configuracion de evaluacion del equipo y no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S) degradan la calidad de forma significativa: IQ1_S cae a 65,27% de top-1 en WikiText-2 y 30/40 en la comprobacion de respuestas.
- Los pesos MTP del checkpoint original se omiten en esta cuantizacion porque estan inicializados a cero en esta revision; no se debe asumir soporte de prediccion multi-token.
- Los pesos de borrador DFlash2 y los pesos NVFP4 son artefactos separados y no estan incluidos.
- Requiere `llama.cpp` build b12973 o posterior; versiones anteriores pueden no cargar los archivos correctamente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben verificarse en la model card del modelo base antes de un despliegue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.8-27B y de OpenMOSS-Team/ETA0-27B; conviene revisar las condiciones de los modelos base.
- El repositorio ocupa 186,5 GB en total; descargar solo los archivos de la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Proyecto y demos de OpenETA: https://openmoss.ai/OpenETA/
- Codigo de OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Tabla completa de benchmarks del repositorio: BENCHMARKS.md (en el repositorio de Hugging Face)
