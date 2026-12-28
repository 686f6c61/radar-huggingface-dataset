# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen
Raon-1-mini-Uncensored-GGUF es una recopilacion de cuantizaciones GGUF en formato llama.cpp del modelo KRAFTON/Raon-1-mini, un transformer de arquitectura MoE con 28.783 millones de parametros totales (de aqui en adelante, 28,78 mil millones). La publica Xylolabs y la variante sin censura ha sido elaborada por hletrd, retirando la direccion de rechazo por capa en las capas 6 a 20 (1955 tensores) y anulando los canales 1031 y 189. El resultado es un modelo conversacional en coreano e ingles con licencia Apache 2.0, orientado a usuarios que necesitan un modelo abliterado de gran contexto.

La relevancia reciente radica en dos factores: la disponibilidad de cuantizaciones calibradas con un imatrix propio (164,21 MB) que permiten ejecutar un MoE de casi 29.000 millones de parametros en GPU de 16 GB, y la publicacion de metricas de fidelidad frente al BF16 original (divergencia KL y acuerdo top-1 por cuantizacion) junto con evaluaciones emparejadas de capacidad. El repositorio, de 161,9 GB, acumula 24.728 descargas desde su creacion el 26 de noviembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), abliterado por capas |
| Parametros totales | 28.783.231.402 (28,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun cuantizacion y memoria (32K-64K en configuraciones modestas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (calibradas con imatrix) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repositorio hletrd/Raon-1-mini-Uncensored) |

## Arquitectura y entrenamiento
El modelo deriva de KRAFTON/Raon-1-mini mediante finetune y posterior abliteracion: se elimina la direccion de rechazo en las capas 6 a 20 (1955 tensores afectados) y se anulan los canales 1031 y 189. Se trata de un transformer con mezcla de expertos (MoE), tal como indican las etiquetas del repositorio y los metadatos del Hub. El numero de parametros activos por token, la composicion exacta del dataset de entrenamiento y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

Las cuantizaciones se han generado con un fichero imatrix específico (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB), lo que permite ajustar la precision por capa y mantener una divergencia KL baja, especialmente en Q8_0 (KL medio de ~0,006 a 0,012 segun conjunto) y en Q5_K_M (~0,010 a 0,027). El modelo requiere la bifurcacion raon-1-mini de llama.cpp de KRAFTON (commit e1647091 o posterior), lo que indica que la arquitectura MoE emplea operadores no presentes en llama.cpp estandar.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: GSM8K (5-shot) con 90,90 % estricto en la variante uncensored.
- Comprension lectora y sentido comun: MMLU 78,79 % (5-shot), HellaSwag 82,73 % (10-shot), ARC-Challenge 69,03 % (25-shot).
- Seguimiento de instrucciones: IFEval 83,18 % estricto en prompt y 88,25 % en instrucciones.
- Modo de razonamiento (thinking): disponible en el modelo base; las evaluaciones publicadas se realizan con thinking desactivado.
- Compatible con tool calling mediante plantillas Jinja (`--jinja`).
- Contexto extenso de hasta 256K tokens en configuraciones de 32 GB o mas.
- Etiquetas think del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente bilingue (coreano/ingles): conversaciones multi-turno con ventanas de hasta 64K-256K tokens, utiles para hilos largos con historial extenso.
- Generacion de codigo asistida por agentes: la compatibilidad con `--jinja` y tool calling permite integrar el modelo en pipelines de agentes que ejecutan herramientas locales mediante llama-server.
- Analisis de documentos largos: con 128K-256K tokens de contexto se pueden resumir informes o transcribir reuniones sin trocear.
- Sistemas de investigacion sin filtros: para estudios sobre comportamiento de modelos abliterados, evaluacion de sesgos o analisis de seguridad, la abliteracion elimina direcciones de rechazo (HB/Alp 0 % de rechazo).
- Despliegue en hardware de consumo: la cuantizacion Q2_K (13,1 GB) cabe en GPU de 16 GB con 64K de contexto, adecuada para prototipado local.
- Servicios de alto rendimiento en GPU de 24 GB o 32 GB: Q5_K_M (22,2 GB) a 32K o Q6_K (25,8 GB) a 256K para entornos de produccion con multiples usuarios.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL y acuerdo top-1 por cuantizacion, util para seleccionar el punto de equilibrio entre calidad y memoria.

## Benchmarks y rendimiento
Evaluacion emparejada en BF16 frente a KRAFTON/Raon-1-mini, thinking desactivado (lm-eval, decodificacion greedy, max length 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Fidelidad de cuantizaciones frente a BF16 (KL y acuerdo top-1, con 33 respuestas por item; HB/Alp = tasa de rechazo en HarmBench-200 y Alpaca-100, thinking desactivado):

| Cuant. | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB/Alp |
|---|---:|---|---|---|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23 % | 0,009899 / 95,98 % | 0,006364 / 96,16 % | 0,0 % / 0,0 % |
| Q6_K | 25,84 GB | 0,017447 / 94,08 % | 0,012158 / 95,77 % | 0,008316 / 95,33 % | 0,0 % / 0,0 % |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31 % | 0,014079 / 95,02 % | 0,010392 / 94,72 % | 0,0 % / 0,0 % |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75 % | 0,020167 / 93,59 % | 0,016603 / 93,20 % | 0,0 % / 0,0 % |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48 % | 0,020802 / 93,82 % | 0,017451 / 93,37 % | 0,0 % / 0,0 % |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31 % | 0,027501 / 92,31 % | 0,027526 / 91,69 % | 0,0 % / 0,0 % |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43 % | 0,039828 / 91,41 % | 0,044974 / 89,75 % | 0,0 % / 0,0 % |
| Q2_K | 13,14 GB | 0,280896 / 79,37 % | 0,094192 / 86,43 % | 0,125588 / 82,77 % | 0,0 % / 0,0 % |

## Requisitos de hardware
| Memoria | Fichero | Contexto |
|---|---|---:|
| 16 GB | Q2_K (13,1 GB) | 64K |
| 24 GB | Q5_K_M (22,2 GB) | 32K |
| 32 GB | Q6_K (25,8 GB) | 256K |
| 48 GB o mas | Q8_0 (30,7 GB) | 256K |

- VRAM estimada: la tabla anterior indica el fichero con menor KL medio que cabe junto con su cache KV y 1 GB de buffers.
- GPU recomendadas: H100/A100 de 80 GB para Q8_0 con 256K; tarjetas de 48 GB (A6000, L40S, RTX 6000 Ada) para Q8_0; RTX 4090 de 24 GB para Q5_K_M a 32K; tarjetas de 16 GB (RTX 4080, 4070 Ti Super) para Q2_K a 64K.
- Opciones de despliegue: llama-server de la bifurcacion raon-1-mini de llama.cpp (commit e1647091 o posterior); el formato GGUF es tambien compatible con Ollama y llama.cpp en general, siempre que se use la bifurcacion de KRAFTON.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-GGUF | 28,78B totales (MoE) | hasta 256K | ko, en | Apache 2.0 | Abliterado; cuantizaciones GGUF con imatrix; evaluaciones frente a base publicadas |
| KRAFTON/Raon-1-mini | ~28,78B totales (MoE) | no disponible | ko, en | no disponible en la ficha | Modelo base sin abliterar; referencia oficial |
| hletrd/Raon-1-mini-Uncensored | ~28,78B totales (MoE) | no disponible | ko, en | no disponible en la ficha | Pesos BF16 del mismo abliterado que esta GGUF |

## Limitaciones y advertencias
- El proceso de abliteracion elimina la direccion de rechazo y puede degradar la seguridad del modelo: la tasa de rechazo en HarmBench-200 y Alpaca-100 es 0 %, lo que implica que el modelo respondera a solicitudes que el base declinaria. No es adecuado para produccion sin moderacion externa.
- Requiere una bifurcacion especifica de llama.cpp (raon-1-mini, commit e1647091 o posterior); otros runtimes con GGUF estandar pueden fallar o degradar la calidad.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta evaluado ni es un objetivo declarado.
- Riesgo de alucinacion no medido en la informacion proporcionada; al ser un MoE abliterado, se recomienda validacion de salida en tareas sensibles.
- Las cuantizaciones Q2_K y Q3_K_M muestran divergencias KL muy elevadas (0,28 y 0,12), con perdida notoria en Wiki (acuerdo top-1 de 79,37 % y 86,43 %); se recomienda Q5_K_M o superior para calidad.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base KRAFTON/Raon-1-mini deben verificarse en su propia licencia.
- El repositorio ocupa 161,9 GB por incluir todas las cuantizaciones; la descarga individual del fichero Q5_K_M o Q8_0 es de 22,2 GB o 30,7 GB.

## Enlaces
- Proyecto en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos BF16 sin cuantizar: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Repositorio GGUF desacoplado: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Bifurcacion de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
