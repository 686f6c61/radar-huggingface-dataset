# OTAR3088/CeLLaTe-ner-3class-PubMedBERT-no-vague-baseline

## Resumen

CeLLaTe-ner-3class-PubMedBERT-no-vague-baseline es un modelo de clasificación de tokens (reconocimiento de entidades nombradas, NER) especializado en textos biomédicos en inglés. Lo desarrolla el usuario OTAR3088 como un fine-tuning de microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext, el conocido como PubMedBERT, sobre el conjunto de datos OTAR3088/CeLLaTe_no_vague1.0_IOB. El modelo forma parte del ecosistema CeLLaTe, orientado a la anotación de entidades en literatura científica y ensayos clínicos.

Se trata de un transformer encoder de tipo BERT con 108.897.031 parámetros (aproximadamente 109 millones), pensado exclusivamente para la tarea de token classification con tres clases de entidad y esquema de anotación IOB. No es un modelo generativo: no produce texto libre, sino etiquetas por token, lo que lo hace adecuado para pipelines de extracción de información estructurada en dominios biomédicos.

Su relevancia radica en que ofrece una línea base reproducible y ligera (repo de 0,9 GB en safetensors, licencia Apache 2.0) para tareas de NER biomédico, con métricas de evaluación publicadas por el autor (micro F1 de 0,6920 y accuracy de 0,9798 en el conjunto de evaluación). Es un modelo pequeño, desplegable en CPU y GPU de consumo, útil como punto de partida o componente en sistemas de extracción de entidades a mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, uncased), fine-tuning de PubMedBERT |
| Parametros totales | 108.897.031 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (PubMedBERT base admite típicamente 512 tokens, no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Dataset de entrenamiento | OTAR3088/CeLLaTe_no_vague1.0_IOB |
| Tamaño del repo | 0,9 GB |
| Descargas | 74 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no adaptadores) de PubMedBERT base, un transformer encoder de 12 capas y dimensión oculta 768 con vocabulario específico del dominio biomédico. La cabeza de clasificación es de token classification con tres clases de entidad más la etiqueta exterior, siguiendo el esquema IOB del dataset CeLLaTe_no_vague1.0_IOB. El entrenamiento se realizó con la librería Transformers 4.48.2 y PyTorch 2.4.1+cu121 sobre el dataset citado, con precisión mixta nativa (AMP).

Los hiperparámetros documentados son: learning rate de 2e-05, batch size de entrenamiento de 16 con acumulación de gradientes de 2 pasos (batch efectivo de 32), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 1 %, 20 épocas, semilla 3407 y evaluación con batch size de 16. No se documenta en la model card el número de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo técnicas de RLHF o DPO (no aplicables a un modelo discriminativo de este tipo). Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal; se trata de un fine-tuning estándar de BERT para NER.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos biomédicos en inglés, con tres clases de entidad según el esquema del dataset CeLLaTe.
- Clasificación a nivel de token con etiquetas IOB (B-, I-, O), adecuada para extracción de menciones y delimitación de entidades.
- Procesamiento de abstracts y textos científicos del dominio biomédico, gracias al vocabulario y preentrenamiento de PubMedBERT.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No dispone de modo thinking ni capacidades multimodales (audio, imagen).

## Casos de uso

- Extracción de entidades en abstracts de PubMed: el modelo etiqueta tokens de interés en textos científicos, permitiendo poblar bases de datos estructuradas con menciones detectadas automáticamente en grandes volúmenes de literatura.
- Anotación asistida de corpus biomédicos: como línea base para preanotar datasets de NER y reducir el esfuerzo manual de revisión, dado su bajo coste computacional y su licencia permisiva.
- Pipeline de minería de literatura en ensayos clínicos: integrado como etapa de etiquetado previa a sistemas de normalización de entidades (por ejemplo, enlazado a ontologías como MeSH o UMLS).
- Clasificación de menciones en informes clínicos estructurados: el modelo puede procesar fragmentos de texto y devolver etiquetas IOB por token, útil para tareas de de-identificación o extracción de campos.
- Componente en sistemas de búsqueda semántica biomédica: las entidades extraídas pueden indexarse para mejorar la recuperación de documentos relevantes en repositorios científicos.
- Evaluación comparativa de modelos NER biomédicos: sirve como baseline reproducible con métricas publicadas (micro F1 0,6920) para contrastar nuevos fine-tunings sobre el mismo dataset.
- Prototipado rápido en entornos con recursos limitados: al tener ~109 M de parámetros, puede ejecutarse en CPU o en GPU de consumo para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas de resultados; datos tomados de la tabla de entrenamiento de la model card, época 18, la de mejores métricas reportadas en la cabecera):

| Metrica | Valor |
|---|---|
| Loss | 0,1240 |
| Precision | 0,6648 |
| Recall | 0,7214 |
| Micro F1 | 0,6920 |
| Weighted F1 | 0,6930 |
| Macro F1 | 0,6863 |
| Accuracy | 0,9798 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un clasificador de tokens y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo de pesos (109 M × 4 bytes); en fp16, unos 0,22 GB. Con overhead de activaciones y tokenizador, el consumo real es inferior a 1-2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline de token-classification), TGI (Text Generation Inference no aplica a clasificación; usar endpoints compatibles con transformers), ONNX Runtime, y exportación a otros runtimes. No se documenta soporte nativo en llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia corta en GPU y de decenas a cientos de milisegundos en CPU, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeLLaTe-ner-3class-PubMedBERT-no-vague-baseline | 108,9 M | no disponible | NER biomédico (3 clases) | apache-2.0 | Hugging Face |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | ~110 M | 512 tokens (típico) | Modelo base (preentrenamiento) | MIT (según model card original) | Hugging Face |
| Modelos NER biomédicos comparables | no disponible | no disponible | NER biomédico | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada para establecer una comparación cuantitativa fiable. La comparación más directa es con el modelo base PubMedBERT, del que este fine-tuning hereda arquitectura y vocabulario, pero no se han publicado métricas comparativas en la documentación disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un dataset concreto (CeLLaTe_no_vague1.0_IOB), puede heredar los sesgos de anotación y de dominio de dicho corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades; la precisión de 0,6648 y el recall de 0,7214 indican un margen de error considerable en la tarea.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada explícitamente, aunque el modelo base PubMedBERT admite habitualmente 512 tokens. Textos más largos requerirán truncamiento o segmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento antes de un despliegue en producción.
- Caveats para producción: la model card indica explícitamente "More information needed" en descripción, usos previstos y datos de entrenamiento, por lo que la documentación es incompleta; se recomienda validar el modelo en el dominio objetivo antes de usarlo en sistemas críticos.
- El modelo tiene 0 likes y 74 descargas en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- No es adecuado para tareas generativas, de razonamiento o multimodales; su uso debe limitarse a clasificación de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/OTAR3088/CeLLaTe-ner-3class-PubMedBERT-no-vague-baseline
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset de entrenamiento: https://huggingface.co/datasets/OTAR3088/CeLLaTe_no_vague1.0_IOB
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
