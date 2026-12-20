# vivtrea/xlmr-base-uk-persuasion-detection-parlamint-llm

## Resumen

`xlmr-base-uk-persuasion-detection-parlamint-llm` es un clasificador binario de frases en ucraniano que determina si una oración de un debate parlamentario contiene al menos una técnica de persuasión. Lo desarrolla el autor de Hugging Face `vivtrea` (Andrii Hovorov, Iryna Svyrydenko y Roman Pempus) en el marco del proyecto de curso "Detecting and Classifying Persuasion Techniques in Ukrainian Parliamentary Texts" (UCU NLP 2026), como adaptación al ucraniano de la Subtarea 1 del SlavicNLP 2025 Shared Task.

El modelo parte de `FacebookAI/xlm-roberta-base` y se ha ajustado fino sobre 2.236 oraciones reales de la Verkhovna Rada (ParlaMint-UA 4.0, 2012-2023) etiquetadas exclusivamente por un LLM (Lapa), sin anotación humana en el entrenamiento. Es relevante porque demuestra un flujo de trabajo de destilación de etiquetas LLM a un encoder compacto (278 millones de parámetros) para una tarea de análisis político en un idioma de recursos medios como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificación de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en fp16/safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | Ucraniano (entrenado y evaluado en ucraniano; el backbone XLM-R es multilingüe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa base con cabeza de clasificación binaria (`0 = neutral`, `1 = persuasive`). Se entrenó con longitud máxima de 256 tokens, learning rate 2e-5, batch size 16, 4 épocas, precisión fp16 sobre una GPU Kaggle T4, seleccionando la mejor época por F1 de validación. No se aplicó RLHF ni DPO: es un ajuste fino supervisado clásico.

Los datos de entrenamiento son 3.000 oraciones muestreadas de ParlaMint-UA 4.0 (intervenciones regulares en ucraniano, de 2 a 60 palabras, con distribución de longitudes emparejada al corpus polaco). Las etiquetas las generó el LLM `lapa-llm/lapa-v0.1.3-instruct` (prompt `lapa-v2`, directrices de SlavicNLP y 20 ejemplos negativos, vLLM en bf16); se descartaron 5 respuestas no parseables y quedaron 2.995 filas. La etiqueta es 1 si el LLM asignó alguna de las 25 técnicas de persuasión. Se tomó una submuestra estratificada de 2.236 filas (semilla 42), dividida 90/10 en 2.012 de entrenamiento y 224 de validación.

## Capacidades

- Clasificación binaria de oraciones: detecta presencia o ausencia de técnicas de persuasión.
- Entrada en ucraniano, con backbone multilingüe XLM-RoBERTa.
- Salida con etiqueta (`neutral` / `persuasive`) y puntuación de probabilidad; el umbral reportado es 0,5 sobre P(persuasive).
- Integración directa con `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- Procesamiento a nivel de oración, sin contexto discursivo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Análisis de debates parlamentarios: clasificar automáticamente intervenciones de la Verkhovna Rada para cuantificar la prevalencia de retórica persuasiva por sesión, partido o periodo, aprovechando que el modelo se entrenó sobre ese dominio exacto.
- Monitorización de discurso político en medios: filtrar titulares o párrafos en ucraniano que contengan técnicas de persuasión para alertar a redacciones o fact-checkers.
- Investigación en ciencias sociales: generar variables dependientes a escala sobre grandes corpus de texto político ucraniano, con la ventaja de ser un modelo de 278 millones de parámetros ejecutable en CPU o GPU consumer.
- Moderación de contenido: marcar mensajes potencialmente manipuladores en foros o redes sociales en ucraniano como primera capa de revisión humana.
- Sistemas de alerta temprana de propaganda: procesar flujos de noticias en ucraniano y priorizar oraciones con alta probabilidad de persuasión para análisis posterior.
- Etiquetado asistido para anotadores humanos: pre-anotar corpus parlamentarios o periodísticos antes de la revisión manual, reduciendo el coste de anotación.
- Evaluación comparativa de modelos: servir como línea base compacta frente a LLMs generativos en tareas de detección de persuasión en ucraniano.

## Benchmarks y rendimiento

Evaluación del mismo modelo sobre tres conjuntos de test del proyecto, todos con etiquetas humanas:

| Conjunto de test | Accuracy | Precision | Recall | F1 | Macro F1 |
|---|---|---|---|---|---|
| Test polaco traducido a ucraniano (460) | 0,741 | 0,737 | 0,721 | 0,729 | 0,741 |
| ParlaMint-UA gold, adjudicado por 2 anotadores (150) | 0,687 | 0,485 | 0,733 | 0,584 | 0,666 |
| Corpus de persuasión UA, documentos reservados (345) | 0,675 | 0,491 | 0,491 | 0,491 | 0,626 |

En el conjunto gold de ParlaMint-UA (mismo dominio que los datos de entrenamiento) el modelo es el mejor de los detectores del proyecto, por delante del modelo entrenado sobre polaco traducido (0,567 F1).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 (278 millones de parámetros) más el overhead de activaciones; alrededor de 1,1 GB en el repo completo.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el modelo se entrenó en una Kaggle T4 y funciona sin problemas en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también en CPU con latencias de milisegundos por oración.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference, endpoints de Hugging Face; también es convertible a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-base-uk-persuasion-detection-parlamint-llm | 278 M | 256 tokens | Clasificación binaria de persuasión en ucraniano | No disponible | Hugging Face |
| Modelo entrenado sobre polaco traducido (mismo proyecto) | 278 M (XLM-R base) | 256 tokens | Clasificación binaria de persuasión en ucraniano | No disponible | No disponible como repo independiente |
| lapa-llm/lapa-v0.1.3-instruct | No disponible | No disponible | LLM generativo usado como etiquetador | No disponible | Hugging Face |

No se dispone de comparativas con otros modelos públicos de detección de persuasión en ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de un LLM, no de personas; las etiquetas de técnica del LLM son ruidosas (micro F1 de aproximadamente 0,15 frente a etiquetas expertas en un conjunto de desarrollo polaco).
- El modelo está mejor calibrado que los entrenados sobre polaco traducido (predice "persuasive" en el 47 % de las oraciones del test polaco, frente al 48 % de las etiquetas gold), pero el recall es bajo en el corpus UA.
- Clasificación a nivel de oración y sin contexto; el acuerdo humano en estas oraciones es moderado (kappa de Cohen de 0,43 entre los dos anotadores).
- La licencia no está especificada: no se puede asumir uso comercial sin consultar al autor.
- La evaluación en el dominio de entrenamiento (ParlaMint-UA gold) muestra precisión baja (0,485) pese al recall alto (0,733), lo que implica falsos positivos frecuentes.
- El modelo solo cubre ucraniano; no se ha validado en otros idiomas.
- La longitud máxima de 256 tokens limita el análisis a oraciones o fragmentos cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-base-uk-persuasion-detection-parlamint-llm
- Código del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts
- Demo (Space): https://huggingface.co/spaces/vivtrea/persuasion-detection-uk
- Dataset de persuasión ParlaMint-UA: https://huggingface.co/datasets/vivtrea/parlamint-ua-persuasion
- ParlaMint-UA 4.0: http://hdl.handle.net/11356/1859
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- LLM etiquetador: https://huggingface.co/lapa-llm/lapa-v0.1.3-instruct
- Referencia: Piskorski et al. (2026), *A Corpus of Persuasion Techniques in Slavic Languages*, LREC 2026.
