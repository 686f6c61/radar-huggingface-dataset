# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la distribucion en formato GGUF de MiniCPM5-1B, un modelo de lenguaje causal denso de 1.080.632.832 parametros desarrollado por OpenBMB y cuantizado por Xylolabs para su uso con llama.cpp. Se trata del primer checkpoint de la serie MiniCPM5, disenado especificamente para despliegue local y en dispositivo, con una arquitectura Transformer estandar de tipo LlamaForCausalLM de 24 capas y una ventana de contexto de 131.072 tokens.

La relevancia de esta publicacion reside en que ofrece cuantizaciones optimizadas con matriz de importancia (imatrix) y GPTQ/OBS que reducen el peso de los ficheros hasta 533 MB manteniendo una divergencia KL baja respecto al BF16 original, lo que permite ejecutar el modelo en GPU de consumo y en equipos con memoria limitada. Ademas, el modelo incorpora un modo de razonamiento hibrido con etiquetas think que se activa mediante el parametro `enable_thinking`, de modo que el mismo checkpoint actua como asistente rapido o como razonador deliberado.

La model card de Xylolabs documenta el rendimiento de cada cuantizacion frente al BF16 y recomienda llama.cpp b12847 o superior. El modelo base esta publicado bajo licencia Apache 2.0 y el repositorio acumula 14.794 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `LlamaForCausalLM` (24 capas, GQA 16 cabeceras Q / 2 KV) |
| Parametros totales | 1.080.632.832 (679.552.512 sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q4_K_M, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_XS |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,5 GB; ficheros individuales de 533 MB a 1,15 GB) |

## Arquitectura y entrenamiento

MiniCPM5-1B es un modelo causal denso con arquitectura estandar `LlamaForCausalLM`: 24 capas, atencion con Grouped Query Attention (16 cabeceras de query y 2 de key/value) y 1.080.632.832 parametros totales, de los cuales 679.552.512 corresponden a pesos no de embedding. La ventana de contexto alcanza los 131.072 tokens. El checkpoint publicado como MiniCPM5-1B es la version final tras post-entrenamiento con RL y OPD (on-policy distillation), segun la model card upstream; existen tambien checkpoints intermedios SFT-only y Base.

La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset. En cuanto a la cuantizacion, Xylolabs genera los ficheros con matriz de importancia y, en la actualizacion del 7 de diciembre de 2026, aplico OBS/GPTQ a MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q6_K y Q8_0. El 17 de diciembre de 2026 se elimino el fichero BF16 sin alterar las cuantizaciones.

## Capacidades

- Generacion de texto y razonamiento en modo hibrido: plantilla de chat con etiquetas think activable o desactivable mediante `enable_thinking`.
- Razonamiento deliberado en tareas complejas, segun la model card upstream con mayor ventaja en razonamiento dificil.
- Generacion de codigo, con ventaja destacada frente a modelos open source de la misma clase de tamano.
- Uso de herramientas en modo agente (agentic tool use), senalado como uno de los puntos fuertes del modelo.
- Conversacion multi-turno con contexto de hasta 131.072 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de codigo en local: con 1.080 millones de parametros y cuantizacion Q8_0 de 1,15 GB, el modelo puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada, sirviendo para autocompletado y generacion de fragmentos de codigo en el editor.
- Agente de herramientas en flujos automatizados: la model card destaca el uso de herramientas agentico como fortaleza, lo que permite integrarlo en pipelines que invocan APIs mediante function calling con contexto de hasta 131.072 tokens.
- Razonamiento en dos niveles dentro de una misma aplicacion: el parametro `enable_thinking` permite usar el mismo checkpoint como asistente rapido para consultas simples y como razonador deliberado para problemas complejos, sin cambiar de modelo.
- Atencion al cliente en dispositivo: el contexto largo y el tamano reducido permiten mantener conversaciones multi-turno con historial extenso en entornos con memoria limitada, usando cuantizaciones IQ3 o IQ4 de entre 533 y 666 MB.
- Procesamiento de documentos largos: la ventana de 131.072 tokens posibilita resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Experimentacion academica y prototipado: la licencia Apache 2.0 y la disponibilidad de checkpoints Base, SFT y final facilitan estudios de post-entrenamiento (RL, OPD) y ajuste fino sobre un modelo de 1B.
- Aplicaciones de escritorio y juguete de escritorio: la model card upstream menciona MiniCPM Desk Pet, una mascota de escritorio impulsada por MiniCPM5-1B, como ejemplo de despliegue local interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card de Xylolabs si publica una evaluacion de fidelidad de las cuantizaciones frente al BF16, con KL media sobre tres particiones de texto equiponderadas y respuestas evaluadas por coincidencia de clave:

| Cuantizacion | Fichero | Bytes | KL media | Respuestas clave |
|---|---|---|---|---|
| Q8_0 | `MiniCPM5-1B-Q8_0.gguf` | 1.153.137.728 | 0,0013 | 2/6 |
| MIX-Q6_K | `MiniCPM5-1B-MIX-Q6_K.gguf` | 891.833.408 | 0,0042 | 3/6 |
| MIX-Q4_K_M | `MiniCPM5-1B-MIX-Q4_K_M.gguf` | 688.061.504 | 0,0314 | 3/6 |
| MIX-IQ4_NL | `MiniCPM5-1B-MIX-IQ4_NL.gguf` | 666.133.568 | 0,0425 | 4/6 |
| MIX-IQ4_XS | `MiniCPM5-1B-MIX-IQ4_XS.gguf` | 638.927.936 | 0,0469 | 4/6 |
| MIX-Q3_K_M | `MiniCPM5-1B-MIX-Q3_K_M.gguf` | 582.894.400 | 0,1620 | 3/6 |
| MIX-Q3_K_S | `MiniCPM5-1B-MIX-Q3_K_S.gguf` | 548.073.280 | 0,2695 | 4/6 |
| MIX-IQ3_XS | `MiniCPM5-1B-MIX-IQ3_XS.gguf` | 533.401.408 | 0,2858 | 4/6 |

Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, Q3_K_S e IQ3_XS) estan marcadas por el autor como destinadas a uso con memoria limitada.

## Requisitos de hardware

- VRAM estimada: el fichero mas grande (Q8_0, 1,15 GB) cabe en cualquier GPU de 24 GB con contexto de 32K, segun la model card. Las cuantizaciones IQ4 y Q3 ocupan entre 533 y 666 MB, por lo que caben en GPU de consumo de 4-8 GB junto con la cache KV.
- GPU recomendadas: la model card indica que todos los ficheros caben en una GPU de 24 GB con contexto de 32K; en GPU de 24 GB o mas recomienda usar Q8_0.
- GPU de consumo: el tamano de los ficheros permite inferencia en tarjetas consumer; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp (b12847 o superior), Ollama y LM Studio segun la lista de modelos de la model card upstream; existe tambien una version MLX de 4 bits para Apple Silicon.
- Comando de ejemplo: `llama-cli -m MiniCPM5-1B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de comparacion con modelos concretos de la misma clase de tamano. La model card upstream afirma que MiniCPM5-1B alcanza SOTA open source en la clase de 1B dentro de su conjunto de comparacion, con ventaja en uso de herramientas agentico, generacion de codigo y razonamiento dificil, pero no se detallan los modelos rivales ni sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-1B (este) | 1.080.632.832 | 131.072 | Apache 2.0 | GGUF, MLX, BF16, ModelScope |
| Alternativas de 1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica en la informacion proporcionada; como modelo de 1B, conviene validar sus salidas en tareas factuales.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no esta disponible; el contexto maximo es de 131.072 tokens, pero el ejemplo de ejecucion usa 32.768.
- Licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribucion y aviso correspondientes; deben revisarse los ficheros LICENSE y NOTICE del repositorio.
- Cuantizaciones de baja precision: las variantes por debajo de 4,5 bits por peso (Q3_K_M, Q3_K_S, IQ3_XS) presentan una KL media de 0,16 a 0,29 frente al BF16, muy superior a la de Q8_0 (0,0013) o Q4_K_M (0,0314), y el autor las recomienda solo para uso con memoria limitada.
- Version de runtime: los ficheros requieren llama.cpp b12847 o superior.
- El fichero BF16 fue retirado del repositorio el 17 de diciembre de 2026; quienes necesiten precision completa deben acudir al modelo base `openbmb/MiniCPM5-1B`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Checkpoint SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Checkpoint Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Version MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- ModelScope: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Documentacion MiniCPM: https://openbmb.cn/docs/
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-1B/blob/main/README-cn.md
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
