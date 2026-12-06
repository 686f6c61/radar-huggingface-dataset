# skonan/PaperScorer-3B-Vision-OpenReview-ICLR

## Resumen

PaperScorer-3B-Vision-OpenReview-ICLR es un ajuste fino por supervisión (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por el usuario skonan (vinculado al proyecto zlab-princeton/PaperScorer). Su tarea es predecir el veredicto de aceptación o rechazo de artículos académicos con el formato de ICLR, a partir del texto del artículo y de capturas de pantalla por página. No es un modelo de propósito general, sino un clasificador especializado con capacidad de razonamiento multimodal entrenado sobre el corpus iclr-21k.

El modelo resuelve un problema concreto: estimar la probabilidad de aceptación de un envío antes de someterlo, o analizar patrones de decisión en el proceso de revisión por pares. La salida es una decisión binaria (Accept/Reject) expresada mediante un token de decisión cuyo log-odds permite derivar una probabilidad calibrada de aceptación. Con 3.754.622.976 parámetros y un contexto de entrenamiento de 24.480 tokens, está pensado para ejecutarse en una sola GPU y desplegarse con vLLM detrás de una API compatible con OpenAI.

Es relevante ahora porque demuestra que un modelo pequeño (3B) con visión puede abordar una tarea de juicio académico complejo con una precisión del 67,1% y AUC de 0,728 en distribución, y porque incluye un procedimiento de calibración documentado (temperature scaling con término de tasa base) que corrige el sesgo hacia aceptar del conjunto de entrenamiento balanceado 50/50. La ficha siguiente recoge las especificaciones, capacidades y limitaciones tal como aparecen en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: visión + lenguaje) |
| Parámetros totales | 3.754.622.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.480 tokens (cutoff_len de entrenamiento) |
| Tipos de cuantización | no disponible (repo en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | other (heredada del modelo base Qwen2.5-VL-3B-Instruct; consultar términos del autor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con codificador visual y decodificador de lenguaje, y se ajusta mediante SFT con LLaMA-Factory y FSDP2. Los hiperparámetros documentados son: learning rate 1e-6, scheduler cosine_then_constant (decay_ratio 0,75, min_lr_rate 0,001), batch size 16 y cutoff_len 24.480. El checkpoint corresponde al paso 5296, final de la época 4 de 4, sobre el dataset iclr-21k con partición balanceada 85/5/10.

Los datos de entrenamiento son pares de artículo (texto más capturas de pantalla por página) y veredicto ICLR. El formato de entrada es una conversación sharegpt de tres turnos (system, human, gpt), con un token `<image>` por captura de página al final del mensaje de usuario. La innovación destacable no está en la arquitectura sino en el procedimiento de calibración: se ajusta una temperatura τ = 1,257 por máxima verosimilitud sobre la partición de validación con tasa natural de aceptación (31,4%), incorporando el término de tasa base log(π/(1−π)) para transformar el log-odds balanceado en probabilidad calibrada. No se documenta RLHF ni DPO; el ajuste es únicamente supervisado.

## Capacidades

- Predicción de veredicto académico Accept/Reject sobre artículos en formato ICLR, a partir de texto y capturas por página.
- Razonamiento multimodal: integra información textual y visual (figuras, tablas, maquetación de las páginas).
- Salida de decisión mediante token de decisión con log-odds interpretables y probabilidad calibrada de aceptación.
- Procesamiento de contexto largo: hasta 24.480 tokens, suficiente para artículos completos con múltiples páginas.
- Soporte de entrada en PDF, directorio de fuentes LaTeX anonimizado o identificador arXiv a través del orquestador PaperScorer.
- Despliegue como servidor de scoring con API compatible con OpenAI (vLLM) y como CLI headless.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Triaje previo al envío: un autor somete su PDF anonimizado al servidor PaperScorer y obtiene la probabilidad calibrada de aceptación en ICLR (π = 0,314), lo que le permite decidir si envía o refina el artículo antes de la fecha límite.
- Análisis de fortalezas y debilidades por página: al procesar capturas de cada página, el modelo puede señalar qué secciones o figuras influyen en la decisión, útil para revisar la presentación visual del manuscrito.
- Investigación sobre revisión por pares: los investigadores pueden ejecutar el modelo sobre corpus históricos (iclr-21k) para estudiar sesgos y patrones de decisión a escala, gracias a su contexto de 24.480 tokens y a la salida probabilística calibrada.
- Evaluación comparativa de venues: ajustando π a la tasa de aceptación de otra conferencia (por ejemplo, 0,25), se obtiene la probabilidad de aceptación en ese venue sin reentrenar, lo que sirve para decidir a qué conferencia someter un trabajo.
- Despliegue en pipelines de CI documental: integrado mediante la API FastAPI del orquestador, se puede encadenar la puntuación de manuscritos en flujos automatizados de revisión interna de laboratorios o grupos de investigación.
- Herramienta educativa para revisores noveles: el modelo ofrece un veredicto de referencia y su probabilidad asociada, que puede usarse como señal complementaria en programas de formación de revisores, siempre con supervisión humana.
- Filtrado previo en repositorios de preprints: un servicio puede puntuar envíos de arXiv mediante `submit_arxiv` y priorizar la revisión humana de aquellos con probabilidad cercana al umbral.

## Benchmarks y rendimiento

Evaluación en distribución sobre `iclr-balanced-test` (artículos de 2025/26). La predicción es la decisión propia del modelo: Accept cuando el log-odds ℓ = logprob(Accept) − logprob(Reject) ≥ 0, sin umbral ajustado.

| Métrica | Valor |
|---|---|
| n_test | 1670 |
| Accuracy | 67,1% |
| AUC | 0,728 |
| Tasa de aceptación predicha (pA) | 57% |
| Recall de aceptación (A_rec) | 74,3% |
| Recall de rechazo (R_rec) | 60,0% |

Calibración (error de calibración esperado, 10 bins): 0,038 sin calibrar → 0,021 calibrado sobre `iclr-balanced-test` (π = 0,5); 0,177 sin término de tasa base → 0,037 con él sobre la partición de test ICLR con tasa natural. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en precisión nativa (3,75B parámetros en bf16 más overhead de visión y caché KV); el autor recomienda `--gpu-memory-utilization 0.85` en vLLM.
- GPU recomendadas: A100, H100 o L40S para servicio; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para una instancia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits; en bf16 requiere al menos 16 GB para contexto largo.
- Opciones de despliegue: vLLM (recomendado por el autor), servidor FastAPI del orquestador PaperScorer, CLI `paperscorer run`; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-3B-Vision-OpenReview-ICLR | 3,75B | 24.480 | Veredicto ICLR multimodal | other | Hugging Face (88 descargas) |
| Qwen2.5-VL-3B-Instruct (base) | ~3,75B | no disponible | Multimodal general | Qwen license | Hugging Face |
| PaperScorer 7B (variante del mismo proyecto) | ~7B | no disponible | Veredicto ICLR | other | Referenciado en el paper del proyecto |
| Arxiv-trained (variante del mismo proyecto) | 3B/7B | no disponible | Veredicto arXiv | other | Referenciado en el paper del proyecto |

La model card advierte de una asimetría de tamaño de datos: los modelos entrenados con ICLR vieron unas 21k muestras (4 épocas ≈ 2644/5296 pasos), frente a una brecha de aproximadamente 3× respecto a los entrenados con arXiv, por lo que las comparaciones directas deben tenerlo en cuenta. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo predice veredictos académicos; no es un modelo de propósito general y su uso fuera de esa tarea no está validado.
- Sesgo hacia la aceptación: entrenado con partición balanceada 50/50, predice una tasa de aceptación del 57% en test; sin calibración, la probabilidad bruta no refleja la tasa base real de ICLR (31,4%).
- Riesgo de alucinación: al generar texto de razonamiento puede producir justificaciones plausibles pero no fundamentadas; la decisión debe interpretarse junto con el log-odds, no con el texto generado.
- Limitación de idioma: solo inglés; artículos en otros idiomas no están cubiertos.
- Dependencia de la calidad visual: las capturas por página afectan a la predicción; PDF mal renderizados o con figuras ilegibles pueden degradar el resultado.
- Licencia "other": hereda restricciones del modelo base Qwen2.5-VL-3B-Instruct; es imprescindible revisar los términos para uso comercial antes de desplegarlo en producción.
- Advertencia ética: usar el modelo para decidir sobre carreras académicas sin supervisión humana es inapropiado; debe emplearse como señal auxiliar, no como sustituto de la revisión por pares.
- Anonimización: el flujo de PaperScorer asume entradas anonimizadas; enviar PDFs con metadatos identificativos puede filtrar información y sesgar el resultado.
- Escasa adopción: 88 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-3B-Vision-OpenReview-ICLR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio del orquestador PaperScorer: https://github.com/zlab-princeton/PaperScorer
- Paper del proyecto (referenciado en la model card, secciones 5 y apéndice I.3): no disponible como enlace directo en la información proporcionada
- Ejemplo de envío por arXiv citado en la model card (ID 2511.08364): https://arxiv.org/abs/2511.08364
