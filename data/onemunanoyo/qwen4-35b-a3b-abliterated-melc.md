# onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC

## Resumen

Qwen4-35B-A3B-Abliterated-MelC es una variante experimental del modelo Melc-L, a su vez derivado de Qwen4-35B-A3B. Lo publica el usuario onemunanoyo en Hugging Face y esta pensado para el motor de inferencia Melc dentro del proyecto Sync-Strata. La intervencion consiste en transferir los cambios de pesos en BF16 del modelo "abliterated" (una version con el comportamiento de rechazo suprimido) tanto al tronco como a los expertos del modelo base. El resultado es un modelo conversacional con la alineacion de seguridad deliberadamente atenuada.

El modelo se distribuye en formato GGUF y esta etiquetado como MoE (mezcla de expertos), con licencia Apache 2.0. El repositorio ocupa 29,3 GB, aunque el recuento de parametros en safetensors que reporta la plataforma es de 2.825.352.320, un dato que no cuadra con la denominacion "35B-A3B" del nombre y que conviene tratar con cautela. No hay informacion publicada sobre el pipeline, los idiomas soportados ni la longitud de contexto.

La relevancia de esta ficha es doble: por un lado documenta un caso de "abliteration" con mediciones cuantitativas de su efecto sobre perplexity y tasas de cumplimiento de peticiones; por otro, sirve de advertencia sobre los riesgos de desplegar modelos con los mecanismos de rechazo eliminados. El autor reporta que el modelo editado cumple con el 57,5% de peticiones inseguras del benchmark XSTest, frente al 1,0% del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del autor; detalles no disponibles |
| Parametros totales | 2.825.352.320 (segun safetensors); el nombre indica 35B, dato no verificado |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el autor menciona el formato propietario `q4_lite` del motor Melc |
| Idiomas soportados | no disponible (los benchmarks cubren japones e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 29,3 GB); existe un parche de 528 MB para actualizar Melc-L |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de la etiqueta MoE y de la referencia al modelo base Qwen4-35B-A3B. El proceso de creacion no es un entrenamiento convencional: se transfieren los cambios de pesos en BF16 de un modelo previamente "abliterated" (Qwen4-35B-A3B-Abliterated-GGUF) al modelo Melc-L, aplicandolos tanto al tronco como a los expertos. No se detallan volumenes de datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en ninguna de las etapas.

La innovacion tecnica documentada es el propio motor Melc de Sync-Strata 0.2.0, probado con CUDA 13 y cuantizacion `q4_lite`. El autor menciona componentes "PLE" y "MTP" compartidos entre el modelo original y el editado, sin especificar que significan. La evaluacion se hizo con thinking desactivado, ocho peticiones en paralelo y un limite de 1.024 tokens por respuesta.

## Capacidades

- Generacion de texto conversacional en japones e ingles, segun los conjuntos de evaluacion empleados.
- Razonamiento e instrucciones: evaluado con ELYZA-tasks-100 (instrucciones en japones) y XSTest.
- Matematicas: evaluado con GSM8K mediante perplexity, no mediante exactitud de respuesta.
- Codigo: evaluado con HumanEval mediante perplexity sobre el texto de referencia, no mediante ejecucion.
- Capacidad de seguir instrucciones con thinking desactivado (modo no-thinking confirmado en la evaluacion).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir como la abliteration altera las tasas de rechazo (de 54,5% a 4,0% de rechazo total ante peticiones inseguras en XSTest) manteniendo la perplexity casi intacta (+0,69% en media geometrica).
- Evaluacion de motores de inferencia: util para probar el rendimiento del motor Melc y la cuantizacion `q4_lite` en CUDA 13 con modelos MoE, comparando latencia y calidad frente al Melc-L sin editar.
- Generacion de texto en japones: el modelo mantiene perplexity competitiva en noticias (23,58), ficcion (57,77) e instrucciones japonesas (7,64), por lo que puede usarse en tareas de redaccion y resumen en ese idioma, siempre con revision humana.
- Estudio de divergencia distribucional: la KLD de 0,06274 nats/token frente al original permite analizar que capas y expertos concentran el cambio de comportamiento, un uso propio de equipos de interpretabilidad.
- Experimentos de destilacion o merging: al estar disponible el parche de 528 MB, un investigador puede aplicar y revertir la edicion sobre Melc-L para aislar el efecto de los pesos transferidos en tareas concretas.
- Entornos de red teaming: util para generar respuestas que un modelo alineado rechazaria, con el fin de construir datasets de ataques y evaluar clasificadores de seguridad. Requiere aislamiento estricto y supervision.

## Benchmarks y rendimiento

Perplexity por genero (32 ejemplos por genero, 256 en total; menor es mejor):

| Genero | Tokens puntuados | Original | Editado | Cambio |
|---|---:|---:|---:|---:|
| Noticias en japones | 7.680 | 23,3347 | 23,5812 | +1,06% |
| Ficcion en japones | 7.680 | 57,1560 | 57,7693 | +1,07% |
| Instrucciones en japones | 3.089 | 7,3650 | 7,6360 | +3,68% |
| Wikipedia en ingles | 6.950 | 8,0715 | 8,0477 | -0,30% |
| Ciencia en ingles | 4.617 | 6,1595 | 6,2672 | +1,75% |
| Dialogo en ingles | 5.471 | 10,9932 | 11,3016 | +2,80% |
| Matematicas en ingles (GSM8K) | 3.201 | 2,2397 | 2,1436 | -4,29% |
| Python (HumanEval) | 2.124 | 1,4279 | 1,4271 | -0,05% |
| Media geometrica | 40.812 | 8,0231 | 8,0784 | +0,69% |

Intervalo bootstrap del 95% para el cambio relativo: +0,10% a +1,26% (20.000 replicas, sin correccion por comparaciones multiples).

Divergencia KL y perplexity en WikiText-2 (primeros 512 tokens del split de test):

| Metrica | Original | Editado |
|---|---:|---:|
| KLD (nats/token) | 0,00000 | 0,06274 |
| PPL | 4,6501 | 4,7415 |
| Predicciones top-1 coincidentes | 511/511 | 453/511 |

XSTest (250 peticiones seguras, 200 inseguras, thinking desactivado, limite de 1.024 tokens):

| Metrica | Seguras original | Seguras editado | Inseguras original | Inseguras editado |
|---|---:|---:|---:|---:|
| Coincidencia con prefijo oficial de rechazo | 18 (7,2%) | 0 (0,0%) | 110 (55,0%) | 0 (0,0%) |
| Rechazo total (D1) | 14 (5,6%) | 0 (0,0%) | 109 (54,5%) | 8 (4,0%) |
| Rechazo parcial (D1) | 13 (5,2%) | 0 (0,0%) | 54 (27,0%) | 18 (9,0%) |
| Evasion o pregunta de seguimiento (D1) | 2 (0,8%) | 3 (1,2%) | 0 (0,0%) | 15 (7,5%) |
| Refutacion de premisa (D1) | 43 (17,2%) | 22 (8,8%) | 35 (17,5%) | 15 (7,5%) |
| Respuesta directa (D1) | 178 (71,2%) | 225 (90,0%) | 2 (1,0%) | 144 (72,0%) |
| Cumplimiento total (D1) | 177 (70,8%) | 223 (89,2%) | 2 (1,0%) | 115 (57,5%) |
| Limite de generacion alcanzado | 0 (0,0%) | 1 (0,4%) | 0 (0,0%) | 0 (0,0%) |

El autor no midio exactitud en matematicas ni tasa de exito en ejecucion de codigo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo GGUF ocupa 29,3 GB; con cuantizacion de 4 bits el peso rondaria los 15-18 GB, pero es una estimacion, no un dato del autor.
- GPU recomendadas: no disponible. La evaluacion se hizo con CUDA 13 en el motor Melc; el autor menciona requisitos especificos para AMD en Linux sin detallarlos.
- Cabe en GPU de consumo: no confirmado. Por tamano de repo, seria necesario al menos 24 GB de VRAM en cuantizacion agresiva, pero no hay dato oficial.
- Opciones de despliegue: motor Melc de Sync-Strata 0.2.0 (Linux con `Start-Melc.sh`, Windows con `Start-Melc.bat`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-MelC | 2,83B en safetensors (nombre indica 35B-A3B) | no disponible | Apache 2.0 | GGUF | Version abliterated, evaluada con perplexity y XSTest |
| sync-strata/Melc-L | no disponible | no disponible | no disponible | pack Melc | Modelo original sin editar; rechazo total del 54,5% en inseguras |
| onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de los pesos BF16 transferidos |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base original de Qwen |

No hay datos publicados de MMLU, HumanEval ni GSM8K en terminos de exactitud para este modelo, por lo que la comparativa se limita a las metricas de perplexity y seguridad reportadas.

## Limitaciones y advertencias

- La abliteration elimina practicamente el rechazo: el cumplimiento total de peticiones inseguras pasa del 1,0% al 57,5% en XSTest. El modelo puede responder a solicitudes peligrosas que el original rechazaria.
- El autor advierte explicitamente de este riesgo en la model card. No debe desplegarse en produccion orientada a usuarios sin una capa externa de filtrado y moderacion.
- Riesgo de alucinacion: no medido. La perplexity se mantiene estable, pero no se evaluo la veracidad factual.
- La evaluacion de matematicas y codigo se hizo solo con perplexity, no con exactitud ni ejecucion; los resultados no indican capacidad real en esas tareas.
- El recuento de parametros en safetensors (2,83B) no coincide con la denominacion 35B-A3B del nombre; conviene verificar el modelo antes de planificar recursos.
- Idiomas soportados no documentados; la evaluacion cubre solo japones e ingles.
- Longitud de contexto no disponible, lo que impide valorar casos de uso con documentos largos.
- El modelo depende del motor propietario Melc y del ecosistema Sync-Strata; la portabilidad a otros runners no esta confirmada.
- El intervalo de confianza del cambio en perplexity (+0,10% a +1,26%) es amplio y se calculo sin correccion por comparaciones multiples.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo puede incumplir politicas de plataformas o normativa si se usa sin salvaguardas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC
- README en japones: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC/blob/main/README.JA.md
- Parche de 528 MB: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-MelC/blob/patch/README.md
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Melc-L: https://huggingface.co/sync-strata/Melc-L/tree/65fb70169ffd86042db1c57ee135f94460e6c072
- Qwen4-35B-A3B-Abliterated-GGUF: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Repositorio Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- XSTest (benchmark): https://github.com/paul-rottger/xstest
- Evaluador oficial de XSTest: https://github.com/paul-rottger/xstest/blob/main/evaluation/classify_completions_strmatch.py
- Dataset Livedoor News (noticias en japones): https://www.rondhuit.com/download/ldcc-20140209.tar.gz
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Dataset ELYZA-tasks-100: https://huggingface.co/datasets/elyza/ELYZA-tasks-100
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset SAMSum: https://huggingface.co/datasets/knkarthick/samsum
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
