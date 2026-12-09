# sbelujohn/bert-finetuned-ner

## Resumen

`bert-finetuned-ner` es un modelo de reconocimiento de entidades nombradas (NER) publicado por el usuario sbelujohn en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `google-bert/bert-base-cased`, un transformer encoder de 12 capas y 107.726.601 parámetros (aproximadamente 108 millones). El modelo está etiquetado con el pipeline `token-classification` y se distribuye bajo licencia Apache 2.0.

El modelo resuelve la tarea de etiquetado a nivel de token, es decir, la identificación y clasificación de entidades (personas, organizaciones, localizaciones, etc.) dentro de un texto. Según la model card, se entrenó durante 3 épocas con un learning rate de 2e-05 y un batch size de 8, alcanzando en el conjunto de evaluación una pérdida de 0,0623, precisión de 0,9344, recall de 0,9492, F1 de 0,9417 y accuracy de 0,9859.

Es relevante como ejemplo de modelo pequeño y ligero para tareas de extracción de información, desplegable en hardware modesto. Sin embargo, la información publicada es muy escasa: la model card indica explícitamente "More information needed" en las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento, y no se especifica el dataset utilizado ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base bert-base-cased admite hasta 512 tokens, aunque no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google-bert/bert-base-cased`, un transformer encoder bidireccional de tipo BERT con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención (arquitectura estándar de BERT base). Sobre esta base se añade una cabeza de clasificación de tokens para la tarea de NER. El modelo se generó con la librería `transformers` (versión 5.24.1 según la model card) y se entrenó con PyTorch 2.14.1+cu130.

Los hiperparámetros declarados son: learning rate 2e-05, train batch size 8, eval batch size 8, semilla 42, optimizador AdamW (variante fused, betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal y 3 épocas. El entrenamiento consta de 5268 pasos totales (1756 por época). No se especifica el dataset de entrenamiento (la model card indica "unknown dataset"), ni el número de tokens, ni si hubo RLHF/DPO (no aplicable en un modelo encoder de clasificación). No se documentan innovaciones técnicas adicionales.

## Capacidades

- Etiquetado de tokens para reconocimiento de entidades nombradas (NER): identificación de entidades en texto a nivel de token.
- Clasificación por token mediante cabeza de token-classification sobre BERT base.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se declaran capacidades especiales (thinking mode, visión, audio, etc.).

## Casos de uso

- Extracción de entidades en documentos: el modelo puede procesar texto y etiquetar tokens correspondientes a entidades (personas, organizaciones, lugares), útil para pipelines de extracción de información estructurada a partir de documentos no estructurados.
- Anonimización y enmascaramiento de datos personales: al identificar entidades en texto, puede emplearse como componente previo para localizar nombres y sustituirlos en flujos de cumplimiento de privacidad, siempre que se valide su comportamiento en el dominio concreto.
- Enriquecimiento de bases de datos y CRM: etiquetado de menciones de entidades en correos, tickets o notas para poblar campos estructurados.
- Preprocesado para búsqueda y recuperación: indexación de entidades detectadas para mejorar la recuperación de información en motores de búsqueda internos.
- Análisis de noticias y monitorización de medios: detección de organizaciones y personas mencionadas en artículos para agregación y seguimiento.
- Componente en pipelines de NLP clásicos: al ser un modelo de ~108 M de parámetros, puede desplegarse en CPU o GPU modesta como paso de un pipeline mayor de procesamiento de lenguaje.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación (no se especifica el dataset):

| Metrica | Valor |
|---|---|
| Loss | 0,0623 |
| Precision | 0,9344 |
| Recall | 0,9492 |
| F1 | 0,9417 |
| Accuracy | 0,9859 |

Evolución por época según la model card:

| Epoca | Training loss | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 0,0773 | 0,0625 | 0,9076 | 0,9369 | 0,9220 | 0,9823 |
| 2.0 | 0,0351 | 0,0652 | 0,9290 | 0,9453 | 0,9371 | 0,9852 |
| 3.0 | 0,0211 | 0,0623 | 0,9344 | 0,9492 | 0,9417 | 0,9859 |

No se han publicado resultados comparativos con otros modelos en la información disponible. El model-index de la model card contiene una lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~108 M de parámetros en fp32, los pesos ocupan aproximadamente 0,43 GB; con overhead de activaciones y tokenizer, cabe holgadamente en GPUs consumer de 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline de token-classification), servidores de inferencia compatibles con `transformers` (por ejemplo, TGI o vLLM para modelos encoder), y exportación a ONNX si se requiere optimización (no declarada en la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbelujohn/bert-finetuned-ner | 107.726.601 | no disponible | NER (token-classification) | apache-2.0 | Hugging Face |
| google-bert/bert-base-cased (base) | ~108 M | 512 tokens | Modelo base (no NER) | apache-2.0 | Hugging Face |
| dslim/bert-base-NER | ~108 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |

La comparativa se limita a alternativas de la misma familia y tamaño; no se dispone de datos de rendimiento comparativos en la información proporcionada para establecer diferencias cuantitativas con otros modelos NER.

## Limitaciones y advertencias

- Dataset de entrenamiento no especificado: la model card indica "unknown dataset", por lo que se desconoce el dominio y la distribución de los datos, lo que impide garantizar el rendimiento en dominios distintos.
- Idiomas no declarados: no se especifica qué idiomas soporta; el modelo base es `bert-base-cased`, orientado principalmente a inglés, pero no se confirma.
- Riesgo de alucinación y errores de etiquetado: como todo modelo de clasificación, puede producir etiquetas incorrectas en entidades ambiguas o fuera de dominio.
- Sesgos: no se documentan análisis de sesgo; el modelo base BERT puede heredar sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de ajuste (no especificado).
- Model card incompleta: las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento están marcadas como "More information needed", lo que limita la evaluación rigurosa para producción.
- Sin benchmarks comparativos publicados: no hay resultados frente a otros modelos NER en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbelujohn/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Documentación de transformers (token-classification): https://huggingface.co/docs/transformers/tasks/token_classification
