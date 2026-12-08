# skonan/PaperScorer-3B-Text-arXiv

## Resumen

PaperScorer-3B-Text-arXiv es un ajuste fino supervisado (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario skonan, entrenado para predecir veredictos de aceptación o rechazo al estilo ICLR sobre articulos academicos a partir del texto del propio paper. El modelo resuelve un problema concreto: estimar la probabilidad de aceptacion de un manuscrito en un venue de primer nivel de machine learning, ofreciendo tanto una decision binaria como una probabilidad calibrada.

El modelo se construye sobre la arquitectura transformer decoder-only de Qwen2.5, con 3.085.938.688 parametros totales y una ventana de contexto de entrenamiento de 24.480 tokens (cutoff_len), lo que le permite procesar articulos completos en una sola pasada. Se entreno con LLaMA-Factory y FSDP2 sobre el dataset arxiv-large (71.000 ejemplos balanceados por venue), durante 4 epocas y 8.884 pasos, con un learning rate de 1e-6 y batch size de 32.

Su relevancia practica radica en que va acompanado de un ecosistema de despliegue completo (el orquestador PaperScorer de zlab-princeton) que incluye preparacion de PDFs y fuentes LaTeX, un servidor de scoring con FastAPI y una interfaz web, ademas de un procedimiento de calibracion documentado con temperatura tau = 1.584 y tasa base pi = 0.225 para convertir las log-odds en probabilidades calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 24.480 tokens (cutoff_len de entrenamiento); contexto nativo de Qwen2.5-3B-Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | en |
| Licencia | other (heredada del modelo base Qwen2.5-3B-Instruct; revisar terminos de Qwen) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.085.938.688 parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LLaMA-Factory y FSDP2, sin que la model card mencione etapas de RLHF o DPO posteriores. Los hiperparametros documentados son: learning rate 1e-6, scheduler cosine_then_constant con decay_ratio 0.75 y min_lr_rate 0.001, batch size 32 y cutoff_len 24.480. El checkpoint publicado corresponde al paso 8.884, final de la epoca 4 de 4.

El entrenamiento se realizo sobre el dataset arxiv-large, con aproximadamente 71.000 ejemplos balanceados por venue, y las entradas son conversaciones de tres turnos en formato sharegpt (system, human, gpt). El system prompt es comun a los 8 modelos PaperScorer, mientras que el preambulo de usuario es especifico del dominio arXiv. Una innovacion destacable es el uso de la log-odds del token de decision (logprob de Accept menos logprob de Reject) como senal continua de evidencia, lo que permite calibrar probabilidades mediante temperature scaling con termino de tasa base, siguiendo la seccion 5 y el apendice I.3 del paper asociado.

## Capacidades

- Prediccion de veredicto binario Accept/Reject sobre articulos academicos a partir del texto completo del paper.
- Salida de probabilidad calibrada de aceptacion mediante la formula p_accept = sigma(l / tau + log(pi / (1 - pi))), con tau = 1.584 y pi configurable por venue.
- Procesamiento de papers completos gracias a la ventana de 24.480 tokens.
- Acepta entradas en PDF anonimizado, directorio de fuentes LaTeX o identificador de arXiv a traves del orquestador PaperScorer.
- Salida estructurada con respuesta en formato \boxed{Accept} o \boxed{Reject}.
- Servible mediante API compatible con OpenAI a traves de vLLM.
- Capacidades generales heredadas de Qwen2.5-3B-Instruct (generacion de texto, razonamiento, codigo) presentes pero no especializadas por el ajuste.
- Soporte de tool calling y agentes: no disponible de forma especifica en la informacion proporcionada.
- Capacidades multimodales, de audio o thinking mode: no disponibles en esta variante (existen variantes de vision separadas dentro de la familia PaperScorer).

## Casos de uso

- Triaje previo de envios a conferencias: un comite de programa puede pasar los PDFs anonimizados por el modelo para obtener una probabilidad de aceptacion y priorizar la revision humana en funcion de p_accept.
- Asistencia a autores antes del envio: el modelo permite estimar la probabilidad de aceptacion de un borrador y detectar debilidades estructurales antes de someterlo a un venue real.
- Investigacion sobre metaevaluacion: util para estudiar sesgos y correlaciones entre el texto de un paper y su resultado de aceptacion, con calibracion documentada (ECE de 0.051 a 0.028 en el test balanceado).
- Integracion en pipelines de revision automatizada: el servidor FastAPI y la CLI paperscorer permiten encadenar preparacion de PDF, scoring y almacenamiento de resultados en flujos de CI o batch.
- Analisis retrospectivo de literatura: procesar grandes volumenes de papers de arXiv para estudiar la evolucion de la calidad percibida por venue a lo largo del tiempo.
- Herramienta docente y de formacion de revisores: mostrar a estudiantes como se relacionan caracteristicas del texto con veredictos, usando la probabilidad calibrada como referencia cuantitativa.
- Filtrado en repositorios y plataformas de preprints: priorizar articulos para revision editorial o curacion de contenido segun su probabilidad estimada de aceptacion.

## Benchmarks y rendimiento

Evaluacion in-distribution sobre arxiv-balanced-test (papers de 2024 en adelante), con decision basada en log-odds l >= 0 y sin ajuste de umbral:

| Metrica | Valor |
|---|---|
| n_test | 1415 |
| Accuracy | 72,8 % |
| AUC | 0,812 |
| Tasa de aceptacion predicha (pA) | 47 % |
| Recall de aceptacion (A_rec) | 70,9 % |
| Recall de rechazo (R_rec) | 74,6 % |

Calibracion (error de calibracion esperado, 10 bins): 0,051 sin calibrar y 0,028 calibrado en el test balanceado (pi = 0,5); 0,160 sin termino de tasa base y 0,038 con el en el split de tasa natural de arXiv.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 6,2 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, entre 8 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4 GB; en 4 bits: alrededor de 2 a 2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM y contexto largo; RTX 4090 o RTX 3090 suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: vLLM (soporte documentado con --task generate y gpu-memory-utilization 0.85), servidor FastAPI del orquestador PaperScorer, CLI paperscorer run para ejecucion headless.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-3B-Text-arXiv | 3,08 B | 24.480 tokens (entrenamiento) | Scoring de papers arXiv | other | Hugging Face |
| PaperScorer-7B (familia) | ~7 B | no disponible | Scoring de papers (referencia del paper, Tabla I.1) | other | Hugging Face (familia PaperScorer) |
| Qwen2.5-3B-Instruct | 3,09 B | contexto nativo de Qwen2.5 (no confirmado en la informacion) | Modelo generalista de instrucciones | licencia Qwen2.5 | Hugging Face |

Nota: la comparativa con el 7B de la misma familia debe considerar la asimetria de datos de entrenamiento documentada por el autor (brecha de aproximadamente 3x entre modelos entrenados con arXiv e ICLR).

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza comportamiento en otros idiomas.
- Dominio restringido a articulos de machine learning de arXiv; el rendimiento fuera de ese dominio (otras disciplinas, otros formatos) no esta evaluado.
- Riesgo de alucinacion inherente a un modelo de 3B: puede generar justificaciones o veredictos inconsistentes con el contenido del paper.
- Sesgos potenciales derivados del dataset de entrenamiento (venues concretos, periodo temporal, distribucion de aceptacion), no cuantificados en la model card.
- La licencia "other" hereda las restricciones del modelo base Qwen2.5-3B-Instruct; es necesario revisar los terminos de Qwen antes de uso comercial.
- La calibracion depende de la tasa de aceptacion pi del venue; usar un valor incorrecto produce probabilidades mal calibradas, aunque no altera la decision binaria.
- El checkpoint corresponde al paso 8.884 (epoca 4 de 4); no se documentan variantes intermedias ni estudios de ablacion.
- No se han publicado datos sobre tool calling, agentes o capacidades multimodales en esta variante.
- El modelo no sustituye la revision por pares humana; su uso debe ser como senal auxiliar, no como criterio decisorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-3B-Text-arXiv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del orquestador PaperScorer: https://github.com/zlab-princeton/PaperScorer
- Paper asociado (referenciado en la model card, secciones 5 y apendice I.3): no disponible el enlace directo en la informacion proporcionada.
