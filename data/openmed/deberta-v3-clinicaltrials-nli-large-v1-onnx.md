# OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1-ONNX

## Resumen
OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1-ONNX es un modelo de inferencia de lenguaje natural (NLI) en formato ONNX, derivado de OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1 (435 millones de paramentros). Desarrollado por OpenMed, resuelve la tarea de determinar si un fragmento de una pagina de ensayo clinico (por ejemplo, criterios de inclusion o exclusion) implica, contradice o no confirma una afirmacion sobre dicho ensayo.

Su relevancia actual reside en que permite ejecutar un modelo NLI especializado en oncologia y cancer de mama sin necesidad de PyTorch, utilizando unicamente ONNX Runtime. Esto lo hace adecuado para despliegues en entornos clinicos o de investigacion con requisitos estrictos de privacidad, donde los datos deben procesarse de forma local y sin dependencias pesadas.

La ventana de contexto admite hasta 2.048 tokens entre la seccion del ensayo y la afirmacion, y el modelo esta orientado a texto en ingles con licencia Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, derivado de deberta-v2) |
| Parametros totales | 435 millones (modelo original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens en total (pagina del ensayo + afirmacion), sin truncar |
| Tipos de cuantizacion | FP16 (model_fp16.onnx) y FP32 (model.onnx) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento
El modelo base es un DeBERTa-v3 Large (435 millones de parametros) ajustado para la tarea de inferencia de lenguaje natural (NLI) sobre paginas de ensayos clinicos, con enfasis en oncologia y cancer de mama. La arquitectura DeBERTa-v3 emplea atencion desenredada y mejora el entrenamiento respecto a Sufi-2, aunque la model card no detalla la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La version ONNX se genera como conversion cuantizada del modelo original. Cada fichero ONNX fue verificado frente al modelo original leyendo las mismas 340 textos (170 pares de afirmaciones cientificas de SciFact): ambos ficheros produjeron la misma respuesta en 340 de 340 casos, sin intercambios entre soporte y contradiccion, con una diferencia maxima de puntuacion de 0,053 para FP16 y 0,013 para FP32. Esta verificacion comprueba unicamente la conversion, no la precision del modelo.

## Capacidades
- Clasificacion de inferencia de lenguaje natural (NLI) en tres etiquetas: entailment (la pagina apoya la afirmacion), neutral (la pagina no la resuelve) y contradiction (la pagina dice lo contrario).
- Procesamiento de secciones de paginas de ensayos clinicos junto con afirmaciones sobre dichos ensayos.
- Manejo de contextos de hasta 2.048 tokens sin truncar, lo que permite introducir criterios de inclusion y exclusion completos.
- Ejecucion en CPU mediante ONNX Runtime sin necesidad de PyTorch.
- Capacidad de ejecucion local para entornos con requisitos de privacidad.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (solo ingles).

## Casos de uso
- Verificacion automatica de criterios de elegibilidad en ensayos clinicos: dado un fragmento de criterios de inclusion/exclusion y una afirmacion sobre un paciente potencial, el modelo clasifica si el ensayo la apoya o la contradice, lo que permite precribir candidatos antes de la revision humana.
- Auditoria de afirmaciones en informes de ensayos: comparar resumenes generados o redactados con la seccion original del ensayo para detectar contradicciones o afirmaciones no respaldadas.
- Extraccion de conocimiento estructurado: procesar cientos de paginas de ensayos y construir una base de datos de relaciones verificadas entre criterios y afirmaciones, facilitando la busqueda semantica en repositorios de ensayos.
- Revision de literatura oncologica: validar si las afirmaciones de un articulo o resumen son consistentes con los datos publicados en las paginas de ensayos clinicos de cancer de mama.
- Sistemas de alerta temprana de inconsistencia: integrar el modelo en pipelines de control de calidad que comprueben si las afirmaciones de un documento sobre un ensayo se contradicen con el texto fuente.
- Clasificacion de pares en tareas de recuperacion y ranking: combinar el modelo con un recuperador para reordenar fragmentos de ensayos segun su grado de soporte a una afirmacion consultada.
- Despliegue en entornos con restricciones de privacidad: ejecutar el modelo en CPU dentro de hospitales o centros de investigacion sin conexion a servicios externos, gracias a la licencia Apache-2.0 y al formato ONNX.

## Benchmarks y rendimiento
El modelo original fue evaluado en 196 afirmaciones sobre 98 ensayos reales de cancer de mama, escritas y etiquetadas por expertos, obteniendo una precision de 83,67 y un macro F1 de 83,65. Aproximadamente una de cada cinco afirmaciones contradichas paso como apoyada. Estos resultados corresponden al modelo original y no se repitieron sobre los ficheros ONNX.

| Evaluacion | Precision | Macro F1 |
|---|---|---|
| 98 ensayos de cancer de mama (196 afirmaciones) | 83,67 | 83,65 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero FP16 ocupa 872 MB y el FP32 ocupa 1.742 MB; en CPU el consumo de RAM es similar al tamano del fichero cargado.
- GPU recomendadas: al ser un modelo encoder de 435 millones de parametros, cabe en GPUs consumer como RTX 4090, RTX 3090 o superiores; tambien puede ejecutarse en A100, H100 y T4 sin problema.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 2 GB de VRAM para FP16 y 2 GB para FP32 (sin contar el overhead del runtime).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider); al ser DeBERTa-v3, tambien puede ejecutarse con transformers + PyTorch si se dispone de los pesos originales, aunque esta version esta orientada a ONNX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1-ONNX | 435 M | 2.048 tokens | Conversion verificada; precision del original 83,67 en 98 ensayos de cancer de mama | Apache-2.0 | ONNX en Hugging Face |
| OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1 | 435 M | 2.048 tokens | Precision 83,67 / macro F1 83,65 (196 afirmaciones, 98 ensayos) | Apache-2.0 | Original en Hugging Face |
| DeBERTa-v3-Large NLI generico (p. ej. MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli) | ~435 M | 512 tokens (tipikamente) | No disponible para comparacion directa | MIT/Apache-2.0 segun variante | Disponible en Hugging Face |

La comparativa con modelos NLI genericos no dispone de datos de rendimiento especificos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias
- Los numeros son un punto debil conocido del modelo. En el ejemplo de la model card, el modelo afirma erroneamente que una mujer de 38 anos cumple el criterio de edad de 40 a 75 anos. Se recomienda verificar edades, dosis y fechas con codigo convencional, no con el modelo.
- Aproximadamente una de cada cinco afirmaciones contradichas paso como apoyadas en la evaluacion del modelo original.
- El modelo solo soporta ingles; no esta disenado para otros idiomas.
- La verificacion de conversion ONNX con SciFact comprueba unicamente la fidelidad de la conversion, no la precision del modelo (el modelo original vio algunas de esas afirmaciones en entrenamiento).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no debe utilizarse como unica fuente para decisiones clinicas: sus errores en cifras y negaciones requieren validacion humana.
- El contexto maximo es de 2.048 tokens en total; las secciones de ensayos mas largas deben dividirse de forma controlada.

## Enlaces
- Hugging Face (ONNX): https://huggingface.co/OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1-ONNX
- Modelo original: https://huggingface.co/OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Repositorio del SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete pip OpenMed: https://pypi.org/project/openmed/
- Evaluacion del modelo original: https://huggingface.co/OpenMed/DeBERTa-v3-ClinicalTrials-NLI-Large-v1#evaluation
- SciFact (AllenAI): https://github.com/allenai/scifact
- X (Twitter) de OpenMed: https://x.com/OpenMed_AI
