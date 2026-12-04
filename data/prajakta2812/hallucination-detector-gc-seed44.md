# Prajakta2812/hallucination-detector-gc-seed44

## Resumen

El detector de alucinaciones G+C seed 44 es un prototipo de investigación desarrollado por Prajakta2812 en el marco de una tesis de máster. Se trata de un cross-encoder basado en ModernBERT-base que evalúa la fidelidad de respuestas generadas por sistemas de recuperación aumentada (RAG): recibe una pregunta, el contexto recuperado y una respuesta, y devuelve una puntuación que indica si la respuesta contiene contenido no respaldado por el contexto (etiqueta 1 = alucinación). El modelo está especializado en el dominio clínico, aunque también se entrenó con datos generales.

El checkpoint corresponde a una única ejecución de entrenamiento (experimento G+C, semilla 44), de las tres semillas reportadas en la disertación (42, 43 y 44). El autor lo publica como material reproducible de investigación, no como un producto listo para producción. Es el modelo servido en el Space "Clinical RAG Hallucination Checker".

Su relevancia radica en abordar un problema crítico de los sistemas RAG en entornos sanitarios: verificar automáticamente si una respuesta se apoya en la evidencia recuperada. No obstante, el propio autor advierte que no es un dispositivo médico ni debe usarse en contexto clínico real. El repositorio ocupa 0,6 GB y los pesos se distribuyen como state dict de PyTorch, no como checkpoint estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT-base con cabeza de clasificación binaria |
| Parametros totales | no disponible (hereda el tamaño de ModernBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncamiento `fit_first`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other / mixed-see-card (componentes con licencias distintas) |
| Formato de pesos | state dict de PyTorch (`best.pt`), no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que procesa conjuntamente la pregunta, el contexto recuperado y la respuesta dentro de una ventana de 1.024 tokens. La concatenación sigue una estrategia de truncamiento `fit_first`: si la entrada cabe, no se recorta nada; en caso contrario, se elimina primero el final del contexto, garantizando que la respuesta conserve al menos 384 tokens. Sobre el backbone ModernBERT-base se añade una cabeza de clasificación binaria que produce la puntuación de alucinación.

El entrenamiento se realizó durante 2 épocas con datos generales (RAGTruth en sus tareas de QA y resumen, y HaluEval) y datos clínicos (subconjuntos PubMedQA y CovidQA de RAGBench, y MedHallu). Se emplearon particiones basadas en grupos: las filas de validación y test que compartían pregunta o un pasaje de 8 o más palabras con los datos clínicos de entrenamiento se eliminaron del test limpio. La selección del checkpoint y del umbral (0,10) se hizo sobre filas de validación agrupadas de PubMedQA y CovidQA, nunca sobre MedHallu ni sobre datos de test. Esta semilla obtuvo el mejor PR-AUC de selección de las tres semillas G+C (0,5159).

## Capacidades

- Detección de fidelidad en RAG: clasifica si una respuesta contiene afirmaciones no respaldadas por el contexto recuperado.
- Clasificación binaria supervisada con etiqueta 1 = alucinación.
- Procesamiento de tripletas pregunta-contexto-respuesta en una sola pasada (cross-encoder).
- Especialización en dominio clínico, con entrenamiento adicional en datos generales.
- Soporte de entradas largas hasta 1.024 tokens con truncamiento controlado.
- Salida de una puntuación continua que se compara con un umbral fijo (0,10 para este checkpoint).

## Casos de uso

- Verificación de respuestas en sistemas RAG clínicos: dado un pipeline que recupera literatura médica y genera respuestas, el detector actúa como filtro posterior para marcar respuestas no sustentadas por las fuentes recuperadas antes de mostrarlas.
- Control de calidad en asistentes de documentación médica: revisar resúmenes generados a partir de historiales o guías clínicas para detectar contenido inventado respecto al texto fuente.
- Investigación en evaluación de RAG: servir como baseline reproducible para comparar estrategias de detección de alucinaciones en dominios sanitarios.
- Filtrado previo en pipelines de generación aumentada: descartar o marcar respuestas con baja fidelidad antes de que lleguen a un revisor humano.
- Auditoría de datasets de RAG: aplicar el detector sobre pares contexto-respuesta para identificar ejemplos sospechosos de alucinación en corpus de entrenamiento o evaluación.
- Docencia y reproducción experimental: al incluir configuración, semilla y métricas, permite reproducir los resultados de la disertación y estudiar el efecto de la selección de umbral y del truncamiento.

## Benchmarks y rendimiento

Resultados de este checkpoint (semilla 44) con umbral 0,10, según `results/rq2/run_seed44_20261126_011515.json`:

| Conjunto de test | PR-AUC | Prevalencia | AUROC | F1 | Filas (alucinadas) |
|---|---|---|---|---|---|
| RAGBench PubMedQA (limpio) | 0,539 | 0,28 | 0,746 | 0,540 | 522 (148) |
| RAGBench CovidQA (limpio) | 0,317 | 0,19 | 0,551 | 0,235 | 105 (20) |
| MedHallu (limpio) | 0,992 | 0,50 | 0,990 | 0,957 | 1.998 (999) |
| RAGTruth (general) | 0,507 | 0,20 | 0,787 | 0,459 | 1.800 (364) |

El autor advierte que las puntuaciones casi perfectas en MedHallu reflejan que las alucinaciones de entrenamiento y test provienen del mismo pipeline de generación, por lo que el modelo puede aprender el estilo del generador más que una habilidad clínica real. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de ModernBERT-base, es un modelo de tamaño moderado que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; cualquier GPU con suficiente memoria para ModernBERT-base debería bastar.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del backbone, aunque no se confirma en la información.
- Opciones de despliegue: el modelo no es un checkpoint de `transformers`; requiere el código del repositorio de GitHub (`src.inference`) para cargar el state dict con `load_detector` y puntuar con `score`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. El autor reporta medias y desviaciones típicas sobre las semillas 42, 43 y 44 en la disertación, pero esta ficha solo cubre la semilla 44. No se dispone de datos de otros detectores de alucinaciones para establecer una comparativa fiable.

## Limitaciones y advertencias

- Prototipo de investigación de una tesis de máster: no es un dispositivo médico ni debe usarse en contexto clínico real.
- Las etiquetas de RAGBench provienen de un anotador LLM, por lo que algunas referencias pueden ser incorrectas.
- El test limpio de CovidQA es muy pequeño (20 filas alucinadas), lo que hace inciertas sus métricas.
- En MedHallu, las alucinaciones de entrenamiento y test comparten pipeline de generación; las puntuaciones casi perfectas reflejan ese sesgo más que habilidad clínica.
- Solo evalúa fidelidad al contexto dado: una respuesta fiel a una evidencia recuperada errónea no se marca.
- La puntuación no es una probabilidad calibrada.
- Las entradas de más de 1.024 tokens se recortan y el texto posterior al corte no se verifica.
- Licencia mixta: los pesos derivan de componentes con licencias distintas (Apache 2.0, MIT, CC BY 4.0); hay que revisar los términos de cada fuente antes de reutilizarlos.
- Idioma limitado al inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Prajakta2812/hallucination-detector-gc-seed44
- Space de demostración: https://huggingface.co/spaces/Prajakta2812/clinical-rag-hallucination-checker
- Repositorio de código y resultados: https://github.com/praju2812/hallucination-detector (tag `submission`)
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- RAGTruth: https://github.com/ParticleMedia/RAGTruth
- HaluEval: https://github.com/RUCAIBox/HaluEval
- RAGBench: https://huggingface.co/datasets/rungalileo/ragbench
- MedHallu: https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu
