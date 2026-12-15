# WICKED0/syed-bert-mrpc-paraphrase

## Resumen

syed-bert-mrpc-paraphrase es un modelo de clasificación de texto basado en bert-base-uncased, ajustado (fine-tuning) sobre el conjunto de datos GLUE MRPC para detectar si dos frases son paráfrasis (equivalentes semánticamente). Lo desarrolla Syed Sultan Mohiuddin Quadri (usuario WICKED0 en Hugging Face) y se publica bajo licencia Apache 2.0.

El modelo resuelve una tarea concreta de clasificación de pares de secuencias: dada una pareja de frases en inglés, devuelve una etiqueta binaria (LABEL_0: no equivalentes; LABEL_1: equivalentes o paráfrasis). Con 109.483.778 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto de tipo encoder, adecuado para tareas de similitud semántica, deduplicación de textos y filtrado de pares en pipelines de datos.

Es relevante como ejemplo de ajuste fino ligero sobre un backbone BERT estándar, con resultados publicados en el conjunto de validación de MRPC (accuracy 0,868 y F1 0,908). Su contexto y capacidades están limitados a la arquitectura BERT base y al dominio de entrenamiento (pares de frases de estilo periodístico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bert-base-uncased), clasificación de pares de secuencias |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura bert-base-uncased, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased, un transformer encoder de 12 capas con 109.483.778 parámetros. Sobre esa base se realiza un ajuste fino para clasificación de pares de secuencias (sequence-pair classification), de modo que el modelo recibe dos frases y produce una etiqueta binaria de equivalencia semántica.

El entrenamiento se realizó con el dataset GLUE MRPC, con aproximadamente 3.700 pares de frases de entrenamiento, usando Hugging Face Trainer durante 3 épocas, precisión mixta (fp16) y padding dinámico. No se mencionan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; se trata de un ajuste fino estándar de clasificación.

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones en inglés son paráfrasis (LABEL_1) o no (LABEL_0).
- Detección de similitud semántica a nivel de frase.
- Procesamiento de pares de secuencias mediante la API de transformers (pipeline de text-classification con text y text_pair).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Deduplicación de titulares o frases en bases de datos periodísticas: el modelo compara pares de frases y marca como equivalentes aquellas que expresan la misma información con distinta redacción, reduciendo duplicados antes de indexar.
- Filtrado de pares de preguntas y respuestas en sistemas de FAQ: permite agrupar preguntas formuladas de manera distinta que buscan la misma respuesta, aprovechando su entrenamiento en MRPC con pares de frases.
- Construcción de datasets de paráfrasis: se usa para etiquetar automáticamente pares candidatos y ampliar corpus de entrenamiento para modelos de similitud semántica.
- Verificación de consistencia en resúmenes automáticos: compara una frase del resumen con frases del texto original para comprobar si mantiene el mismo significado.
- Moderación de contenido duplicado en foros o comentarios: detecta mensajes repetidos con ligeras variaciones de redacción antes de publicarlos.
- Pipeline de evaluación de traducciones o reescrituras: compara la frase generada con una referencia para medir equivalencia semántica en tareas de parafraseo controlado.

## Benchmarks y rendimiento

| Metrica | Valor (conjunto de validacion) |
|---|---|
| Accuracy | 0,868 |
| F1 | 0,908 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (109 M de parámetros) y aproximadamente 0,25 GB en fp16; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU para cargas bajas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints compatibles; no se indica soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syed-bert-mrpc-paraphrase | 109.483.778 | no disponible (arquitectura BERT base) | Accuracy 0,868; F1 0,908 en MRPC | Apache 2.0 | Hugging Face |
| bert-base-uncased | 109.483.778 | típicamente 512 tokens | no disponible (modelo base sin ajuste MRPC) | Apache 2.0 | Hugging Face |
| Otros modelos ajustados en MRPC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos ajustados en MRPC en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con pares de frases de estilo periodístico (MRPC); puede no generalizar a otros dominios como lenguaje técnico, conversacional o jurídico.
- Riesgo de alucinación no aplica como tal al ser un clasificador, pero sí puede producir falsos positivos o negativos en la etiqueta de paráfrasis.
- Limitado al inglés; no se ha validado su comportamiento en otros idiomas.
- La longitud de contexto está restringida por la arquitectura bert-base-uncased (típicamente 512 tokens); frases más largas pueden truncarse.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del dataset GLUE/MRPC para usos derivados.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación externa ni de mantenimiento continuado.
- No se han publicado detalles sobre cuantización ni sobre latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WICKED0/syed-bert-mrpc-paraphrase
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
