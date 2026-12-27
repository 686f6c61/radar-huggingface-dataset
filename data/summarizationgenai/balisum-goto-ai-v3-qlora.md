# SummarizationGenAI/balisum-goto-ai-v3-qlora

## Resumen

balisum-goto-ai-v3-qlora es un adaptador LoRA entrenado con QLoRA sobre el modelo base GoToCompany/gemma3-27b-cpt-gotoai-v3-instruct (derivado de Gemma 3 de 27B en su variante instruct) para realizar resumen abstractivo de texto en balinés. Lo desarrolla SummarizationGenAI como parte de una línea de investigación sobre resumen automático en lengua balinesa, y su tarea declarada en el pipeline es summarization, con foco en los idiomas balinés (ban) e indonesio (id).

El repositorio contiene únicamente los pesos del adaptador (alrededor de 48 MB), correspondientes al checkpoint-40, y requiere cargar por separado el modelo base para su uso. Se entrenó con PEFT 0.22.0 sobre una base cuantizada a 4 bits NF4 con doble cuantización, aplicando LoRA únicamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las capas 40 a 61 del tower de lenguaje de Gemma 3.

Su relevancia es fundamentalmente investigadora: el balinés es un idioma de bajos recursos con pocos corpus de resumen disponibles, y este adaptador documenta un intento de aplicar un LLM de 27B a esa tarea. El entrenamiento se interrumpió antes de completar las 3 épocas previstas por límites de tiempo en Kaggle, y el adaptador no ha sido evaluado sobre el conjunto de prueba, por lo que debe considerarse un artefacto experimental y no un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM decoder-only basada en Gemma 3 27B (variante instruct del modelo GoToCompany); adaptador LoRA sobre base 4-bit NF4 |
| Parametros totales | 27B en el modelo base; adaptador de aproximadamente 11,9 millones de parámetros entrenables (en torno al 0,04% del total) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; hereda la del modelo base) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | balinés (ban), indonesio (id) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga aparte en el formato que corresponda |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (alpha 32, dropout 0,05, sin bias) añadido sobre el modelo base GoToCompany/gemma3-27b-cpt-gotoai-v3-instruct, que es una variante causal decoder-only de Gemma 3 de 27B parámetros continuada en pretraining y ajustada a instrucciones. El adaptador solo modifica las proyecciones de self-attention q_proj, k_proj, v_proj y o_proj de las capas 40 a 61 del tower de lenguaje; el tower de visión no se entrena.

El ajuste se realizó con QLoRA sobre el modelo base cuantizado a 4 bits NF4 con doble cuantización, con un batch efectivo de 16 (1 por dispositivo), learning rate pico de aproximadamente 2e-4 con scheduler coseno, evaluación y guardado cada 10 pasos y early stopping con paciencia 4, todo sobre 2 GPU Tesla T4 en Kaggle con semilla 42. Los datos provienen del BaliSummarization Dataset, con pares documento-resumen abstractivo en balinés y géneros de folklore (176 documentos), noticias (155) y discursos (8): 339 documentos de entrenamiento, 49 de validación (con 3 referencias cada uno, 147 pares) y 29 de prueba con 3 resúmenes humanos de referencia por documento. La pérdida de entrenamiento bajó de 3,9792 en el paso 10 a 1,9327 en el paso 40; la pérdida de validación descendió de 2,3002 a 2,1325 en ese mismo checkpoint. El entrenamiento se planificó para 3 épocas (66 pasos) y 21 pasos por época, pero se detuvo en el checkpoint 40 (época 1,85) por el límite de tiempo de la sesión de Kaggle.

## Capacidades

- Generación de texto causal orientada a resumen abstractivo de párrafos y documentos en balinés.
- Resumen con plantilla de chat de usuario específica: instrucción de resumir manteniendo el contenido y escribiendo en balinés.
- Capacidad de operar sobre texto en indonesio y balinés, según los idiomas declarados en el metadata.
- Hereda las capacidades del modelo base Gemma 3 27B instruct, aunque el adaptador no fue entrenado para tareas generales.
- No hay evidencia de soporte específico de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.
- No se documenta capacidad de visión efectiva en el adaptador (el tower de visión no se entrenó).

## Casos de uso

- Resumen de noticias en balinés: el adaptador puede recibir el texto de una noticia (el dataset cubre 155 documentos de noticias) y devolver un resumen abstractivo en balinés; es adecuado para experimentar con resumen en un género del que existen datos de entrenamiento.
- Resumen de relatos de folklore balinés: con 176 documentos de entrenamiento de este género, el adaptador está particularmente orientado a textos folclóricos y puede emplearse en pipelines de catalogación o digitalización de corpus.
- Investigación comparativa sobre resumen en lenguas de bajos recursos: sirve como configuración experimental para comparar familias de modelos y tamaños sobre el mismo BaliSummarization Dataset.
- Evaluación automática y humana de resumen abstractivo: puede usarse para generar candidatos de resumen que se comparan contra las 3 referencias humanas del conjunto de prueba (29 documentos) con métricas ROUGE u otras.
- Destilación y generación sintética de resúmenes para ampliar corpus balineses: puede producir resúmenes candidatos sobre nuevos textos para su posterior revisión humana.
- Reproducción académica de un ajuste QLoRA en hardware modesto: con 2 T4 y 16 GB de VRAM aproximados, sirve como referencia reproducible para quien quiera intentar un ajuste similar en contextos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el adaptador no ha sido evaluado sobre los 29 documentos del conjunto de prueba y que el ajuste de GoTo-AI v3 27B no se reporta en la recapitulación de la investigación por no haberse podido completar el entrenamiento. Solo se dispone de las curvas de pérdida durante el entrenamiento y validación.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB o más para cargar el modelo base de 27B en 4-bit NF4 con el adaptador; la model card menciona explícitamente ese umbral.
- GPU recomendadas: Tesla T4 (configuración usada durante el entrenamiento, con 2 GPU y límite de 13,5 GB por GPU en el ejemplo); en inferencia, GPU con 24 GB o más (A10G, L4, RTX 3090, RTX 4090) son cómodas para cargar el modelo en 4-bit.
- Cabe en GPU consumer: sí, en GPUs de alta gama con 24 GB en 4-bit; en RTX 4090 (24 GB) es posible con cuantización 4-bit y contextos moderados. En tarjetas de 16 GB hay que ajustar el tamaño de contexto y la carga.
- Opciones de despliegue: bitsandbytes + transformers + PEFT con `BitsAndBytesConfig` (4-bit NF4); la model card no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.
- Precaución indicada por el autor: no fusionar (merge) el adaptador sobre un modelo base cuantizado a 4-bit; hacerlo sobre un base en precisión completa si se requiere fusionar.

## Comparativa con modelos similares

No se dispone de información comparativa con modelos del mismo tipo (resumen abstractivo en balinés) en la información proporcionada. La comparación con modelos de la misma familia (Gemma 3 27B instruct sin adaptar, o con el modelo base GoToCompany/gemma3-27b-cpt-gotoai-v3-instruct sin el adaptador) es posible en cuanto a parámetros y licencia, pero no hay resultados de rendimiento del adaptador frente a ellos.

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-goto-ai-v3-qlora (adapter) | 27B base + ~11,9M adaptador | no disponible | sin evaluar en test (solo val loss 2,1325) | Gemma Terms of Use | en Hugging Face |
| GoToCompany/gemma3-27b-cpt-gotoai-v3-instruct (base) | 27B | no disponible | no disponible | Gemma Terms of Use | en Hugging Face |
| no disponible | — | — | — | — | — |

## Limitaciones y advertencias

- El entrenamiento no se completó: se detuvo en el checkpoint-40 (época 1,85 de las 3 planificadas) por el límite de tiempo de la sesión de Kaggle.
- El adaptador no ha sido evaluado sobre el conjunto de prueba de 29 documentos; no hay métricas de calidad de resumen en el conjunto de test.
- El adaptador requiere cargar el modelo base por separado; no es un checkpoint autónomo.
- La model card marca el uso como artefacto de investigación, no como modelo validado para producción.
- No se documenta el prompt exacto ni la longitud máxima de secuencia usada en el entrenamiento, lo que dificulta la reproducción exacta en inferencia.
- No se documenta la licencia del BaliSummarization Dataset (aparece un marcador pendiente de rellenar en la model card).
- La licencia del modelo es Gemma Terms of Use, con condiciones asociadas al uso de modelos Gemma; conviene revisar su compatibilidad con el uso previsto.
- El alcance lingüístico se limita a balinés e indonesio según el metadata; no se documenta su comportamiento en castellano ni en otras lenguas.
- Al ser un adaptador LoRA aplicado solo a capas 40-61 de atención, su capacidad de generalización fuera del género de los datos de entrenamiento (folklore, noticias, discursos) no está verificada.
- Riesgo de alucinación inherente a los modelos generativos de 27B: el resumen abstractivo puede alterar contenido de la fuente si no se valida; no hay salvaguardas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-goto-ai-v3-qlora
- Modelo base: https://huggingface.co/GoToCompany/gemma3-27b-cpt-gotoai-v3-instruct
- Paper de referencia (arXiv 2503.19786): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
