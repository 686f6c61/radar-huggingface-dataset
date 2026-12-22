# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-1B de OpenBMB, publicada por Xylolabs para su uso con llama.cpp y runtimes derivados (Ollama, LM Studio, entre otros). El modelo base es un Transformer denso de 1B de parametros, disenado para despliegue local y en dispositivo, y el repositorio ofrece un abanico de cuantizaciones que van desde Q8_0 (1,15 GB) hasta IQ2_XXS (389 MB), generadas con matriz de importancia (imatrix) y, en varios casos, con OBS/GPTQ.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la clase 1B con razonamiento hibrido (modo "thinking" activable mediante plantilla de chat) en GPUs de solo 4 GB de VRAM o en Apple Silicon, manteniendo una ventana de contexto de hasta 32K tokens. El autor publica metricas de divergencia KL frente a BF16 para cada cuantizacion, lo que facilita elegir el compromiso entre tamano y fidelidad numerica.

El modelo se distribuye bajo licencia Apache 2.0, lo que habilita uso comercial sin restricciones adicionales, y cuenta con 20.863 descargas en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun la model card del modelo base) |
| Parametros totales | 1.080.632.832 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32K tokens (segun la model card, con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, Q5_K_M, MIX-Q4_K_M, Q4_K_S, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, MIX-Q3_K_S, MIX-IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un Transformer denso de 1B de parametros perteneciente a la serie MiniCPM5 de OpenBMB. La model card del modelo base indica que el checkpoint final se obtuvo tras un post-entrenamiento con RL y OPD (on-policy distillation), y que existen checkpoints intermedios SFT-only y Base (solo pre-entrenamiento). No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion destacable en esta distribucion es el proceso de cuantizacion: Xylolabs emplea matriz de importancia (imatrix) para las variantes "MIX" y, segun el changelog del 2026-12-07, reconstruyo MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q6_K y Q8_0 con OBS/GPTQ. El autor publica la divergencia KL media frente a BF16 sobre tres particiones de texto de igual peso, lo que permite evaluar la perdida de fidelidad de cada cuantizacion de forma objetiva. El modelo base incorpora razonamiento hibrido mediante etiquetas think en la plantilla de chat, activable con el parametro `enable_thinking`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento hibrido: modo rapido (asistente) y modo deliberativo con etiquetas think, conmutable mediante `enable_thinking`.
- Uso de herramientas y function calling (la model card del modelo base destaca ventaja en "agentic tool use").
- Generacion de codigo.
- Razonamiento matematico y tareas de razonamiento dificil.
- Capacidades agenticas y razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card del modelo base enlaza documentacion en chino e ingles, pero no se detalla la cobertura de idiomas).
- Ejecucion local en dispositivo y escenarios con recursos limitados.

## Casos de uso

- Asistente local en portatil o Mac con Apple Silicon: usando Q8_0 (1,15 GB) o MIX-Q4_K_M (688 MB) se puede ejecutar un asistente conversacional con hasta 32K de contexto en equipos sin GPU dedicada, aprovechando la compatibilidad con llama.cpp y Metal.
- Agente de automatizacion con tool calling en entornos con poca VRAM: el modelo soporta function calling y razonamiento multi-paso, por lo que puede integrarse en flujos donde el presupuesto de memoria es inferior a 2 GB, usando MIX-IQ4_XS (639 MB) o MIX-Q3_K_M (583 MB).
- Generacion de codigo asistida en el IDE: con Q5_K_M (787 MB) o MIX-Q4_K_M se obtiene un modelo de autocompletado y explicacion de codigo que cabe en cualquier GPU consumer y responde con baja latencia.
- Clasificacion y extraccion de informacion en pipelines de datos: el modelo puede procesar lotes de texto con contexto largo (hasta 32K) para tareas de etiquetado, resumen o extraccion estructurada en servidores sin GPU.
- Chatbot de atencion al cliente en dispositivo: la ventana de 32K permite mantener conversaciones largas con historial extenso, y el modo thinking permite activar razonamiento deliberado solo en consultas complejas.
- Prototipado rapido de aplicaciones de IA en entornos educativos o de investigacion: la licencia Apache 2.0 y el reducido tamano de los archivos (desde 389 MB) facilitan la distribucion y el despliegue en aulas o laboratorios con hardware modesto.
- Razonamiento matematico en entornos offline: el modo thinking del modelo base permite resolver problemas paso a paso en equipos aislados sin conexion, usando Q6_K o Q8_0 para preservar la fidelidad.

## Benchmarks y rendimiento

La model card de esta distribucion publica metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16 y aciertos de "key answers" sobre 6 preguntas), no benchmarks de capacidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano (bytes) | KL media | Key answers |
|---|---|---|---|
| Q8_0 | 1.153.137.728 | 0,0013 | 2/6 |
| MIX-Q6_K | 891.833.408 | 0,0042 | 3/6 |
| Q5_K_M | 786.813.760 | 0,0225 | no disponible |
| MIX-Q4_K_M | 688.061.504 | 0,0314 | 3/6 |
| Q4_K_S | 667.804.256 | 0,0910 | no disponible |
| MIX-IQ4_NL | 666.133.568 | 0,0425 | 4/6 |
| MIX-IQ4_XS | 638.927.936 | 0,0469 | 4/6 |
| MIX-Q3_K_M | 582.894.400 | 0,1620 | 3/6 |
| IQ3_M | 562.176.832 | 0,3024 | no disponible |
| IQ3_S | 549.329.728 | 0,3429 | no disponible |
| MIX-Q3_K_S | 548.073.280 | 0,2695 | 4/6 |
| MIX-IQ3_XS | 533.401.408 | 0,2858 | 4/6 |
| IQ3_XXS | 489.517.888 | 0,6240 | no disponible |
| IQ2_M | 459.989.824 | 1,0908 | no disponible |
| IQ2_S | 442.073.920 | 1,7406 | no disponible |
| IQ2_XS | 408.933.184 | 3,0157 | no disponible |
| IQ2_XXS | 388.657.984 | 4,0619 | no disponible |

Las variantes por debajo de 4,5 bits por peso estan marcadas en la model card como "for memory-limited use". No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,5 GB (IQ2_XXS, 389 MB de pesos mas overhead) hasta 1,3 GB (Q8_0, 1,15 GB de pesos mas overhead).
- La model card indica que cabe en GPUs de 4 GB o mas y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (1,15 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para despliegues en servidor, aunque el modelo es de clase 1B y no requiere GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (b12847 o superior, segun la model card), Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados.
- Comando de ejemplo de la model card: `llama-cli -m MiniCPM5-1B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08B | hasta 32K | Apache 2.0 | GGUF (17 cuantizaciones) | Razonamiento hibrido, tool calling, metricas KL por cuantizacion |
| MiniCPM5-1B (base) | 1,08B | hasta 32K | Apache 2.0 | safetensors (BF16) | Checkpoint de referencia; tambien existen SFT y Base |
| Alternativas de clase 1B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion disponible |

La model card del modelo base menciona que MiniCPM5-1B alcanza SOTA en su clase de tamano en el conjunto de comparacion empleado por OpenBMB, con ventaja en uso de herramientas, generacion de codigo y razonamiento dificil, pero no se detallan los modelos concretos frente a los que se compara en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado con datos web, es esperable que herede sesgos de esos datos, pero no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos de 1B el riesgo de alucinacion es mayor que en modelos de mayor tamano, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la ventana de contexto es de hasta 32K tokens, pero no se documenta la cobertura de idiomas ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; deben revisarse los archivos LICENSE y NOTICE del repositorio.
- Cuantizaciones por debajo de 4,5 bits por peso (MIX-Q3_K_M, IQ3_M, IQ3_S, MIX-Q3_K_S, MIX-IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS) muestran divergencias KL elevadas (hasta 4,06 en IQ2_XXS) y la model card las recomienda solo para entornos con memoria muy limitada.
- El archivo BF16 completo (2,17 GB) fue eliminado del repositorio el 2026-12-17; para obtener maxima fidelidad debe usarse Q8_0 o el modelo base en safetensors.
- Requiere llama.cpp b12847 o superior; versiones anteriores pueden no soportar los archivos MIX.
- El parametro `--min-p 0` aparece en el comando de ejemplo de la model card; debe respetarse para reproducir el comportamiento esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Checkpoint SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Checkpoint Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- ModelScope: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Documentacion OpenBMB: https://openbmb.cn/docs/
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- BENCHMARKS.md (metricas por cuantizacion): https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
