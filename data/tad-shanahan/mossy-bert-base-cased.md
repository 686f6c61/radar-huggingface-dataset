# tad-shanahan/mossy-bert-base-cased

## Resumen

`mossy-bert-base-cased` es un fork del modelo `google-bert/bert-base-cased` publicado en el Hub de Hugging Face por el usuario `tad-shanahan`. Se trata de un modelo encoder-only de la familia BERT en su variante base, con pesos derivados de la revisión `cd5ef92a9fb2f889e972770a36d4ed042daf221e` del modelo original de Google. La model card es mínima: solo declara la relación de fork, la revisión de origen y la licencia Apache 2.0.

El modelo conserva la arquitectura y los pesos del BERT base original, por lo que su utilidad práctica es la misma que la del checkpoint de referencia: representaciones contextuales para clasificación de secuencias, etiquetado de tokens (NER, POS), extracción de características, reranking y tareas de question answering extractivo. No incorpora ningún ajuste fino adicional documentado ni cambios de tokenizador o vocabulario respecto al modelo base.

Su relevancia actual es limitada: el repositorio no registra descargas ni likes en el momento de la consulta, no publica resultados de evaluación propios y no documenta cambios respecto al original. Debe tratarse como una réplica del BERT base en cased, útil únicamente si se necesita una copia con licencia Apache 2.0 y los pesos en formatos PyTorch, TensorFlow, JAX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT) |
| Parametros totales | 108.932.934 (según metadatos de pesos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el BERT base estándar admite 512 tokens de posición) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en precisión completa; no se listan variantes GGUF ni otras) |
| Idiomas soportados | no disponibles (el campo de idiomas del Hub está vacío; el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, TensorFlow, JAX y safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a BERT base: un transformer encoder-only de 12 capas, 12 cabezas de atención y dimensión oculta de 768, con tokenizador cased (vocabulario de mayúsculas y minúsculas). Los pesos declarados en los metadatos del Hub (108.932.934 parámetros) coinciden con los del `bert-base-cased` original, lo que respalda que no hay modificación estructural.

No se documenta ningún proceso de entrenamiento o ajuste adicional en este repositorio. Los datos de preentrenamiento son los del `google-bert/bert-base-cased` original: predicción de tokens enmascarados y predicción de siguiente oración sobre corpus en inglés. No hay información sobre RLHF, DPO, datos de ajuste supervisado ni innovaciones técnicas propias en la información proporcionada.

## Capacidades

- Extracción de embeddings contextuales de texto en inglés (representaciones tokenizadas y de oración mediante pooling del token CLS).
- Clasificación de secuencias: análisis de sentimiento, detección de spam, clasificación de intenciones, moderación de contenido, una vez añadida una cabeza de clasificación.
- Etiquetado de tokens: NER, POS tagging, chunking y extracción de entidades.
- Question answering extractivo sobre pasajes (predicción de span de inicio y fin) tras ajuste fino.
- Reranking de resultados de búsqueda y recuperación de información mediante similitud de embeddings.
- No soporta de forma nativa tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre; genera representaciones y logits.
- Sin capacidades de visión, audio ni multimodalidad.
- No dispone de ventana de contexto larga documentada; el BERT base estándar está limitado a 512 tokens posicionales.

## Casos de uso

- Clasificación de tickets de soporte: almacenar los embeddings del token CLS o añadir una cabeza lineal sobre el encoder para enrutar tickets a categorías; adecuado porque BERT base ofrece un compromiso razonable entre coste y precisión en clasificación de texto en inglés.
- Detección de entidades en documentos empresariales: ajuste fino sobre el modelo para NER y despliegue en pipelines de extracción de datos estructurados; la arquitectura encoder-only permite inferencia rápida con procesamiento por lotes.
- Reranking en sistemas RAG: usar las representaciones del modelo como cross-encoder ligero para reordenar los top-k candidatos devueltos por un retriever bi-encoder, mejorando la precisión de recuperación sin añadir un modelo grande.
- Moderación de contenido: clasificación binaria o multiclase de comentarios y publicaciones; puede ejecutarse en CPU con cuantización o en GPU comercial de gama baja.
- Question answering extractivo sobre base documental: ajuste sobre SQuAD o un dataset propio para devolver el span de respuesta dentro de un pasaje de hasta 512 tokens.
- Análisis de reseñas y sentimiento a escala: procesamiento por lotes en lotes grandes en una única GPU para clasificar miles de textos por segundo.
- Rellenado de máscaras y similitud semántica: uso de la cabeza de masked language modeling del checkpoint para completar texto o calcular similitud entre oraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias; los resultados públicos de referencia corresponden al modelo original `google-bert/bert-base-cased` (por ejemplo, MMLU y HumanEval no aplican al ser un modelo no generativo; en tareas GLUE el BERT base original alcanza cifras ampliamente documentadas, pero no se reproducen aquí por no estar en la información proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP16 para 109 M de parámetros; en FP32 unos 0,9-1,1 GB, considerando activaciones adicionales.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 lo ejecutan con holgura y sin cuellos de botella de memoria.
- Cabe en GPU de consumo: sí, en práctica totalidad de tarjetas actuales e incluso en CPU con un rendimiento viable por lotes.
- Opciones de despliegue: script de inferencia de `transformers` (PyTorch, TensorFlow o JAX); exportación a ONNX Runtime; conversión a GGUF para `llama.cpp` u Ollama (no se ofrecen conversiones en el repo, pero el modelo es compatible con el flujo habitual); tensor parallel innecesario por tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para contexto de referencia, BERT base en FP16 sobre GPU comercial suele procesar cientos de secuencias por segundo en lotes, pero no se publica ninguna medición en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tad-shanahan/mossy-bert-base-cased | 108,9 M | 512 tokens (BERT base estándar) | no disponibles (base entrenado en inglés) | Apache 2.0 | Hugging Face Hub |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | inglés | Apache 2.0 | Hugging Face Hub, muy descargado |
| google-bert/bert-base-uncased | 109,5 M | 512 tokens | inglés | Apache 2.0 | Hugging Face Hub |
| google-bert/bert-base-multilingual-cased | 177,9 M | 512 tokens | 104 idiomas | Apache 2.0 | Hugging Face Hub |
| roberta-base | 124,6 M | 512 tokens | inglés | MIT | Hugging Face Hub |

La comparativa con modelos alternativos de la misma categoría no incluye resultados de rendimiento porque este repositorio no publica benchmarks; en igualdad de condiciones, el fork hereda el rendimiento del checkpoint base del que deriva.

## Limitaciones y advertencias

- El repositorio no documenta ningún ajuste fino ni cambio respecto a `google-bert/bert-base-cased`; conviene preferir el checkpoint original, que sí mantiene historial de descargas, documentación y una model card detallada.
- El campo de idiomas está vacío; al heredar los pesos del BERT base original, el tratamiento de idiomas distintos del inglés es muy limitado.
- Es un modelo encoder-only, no generativo: no puede usarse para generación abierta, chat, tool calling ni razonamiento multi-paso con acciones.
- Ventana de contexto limitada a 512 tokens posicionales, no apta para documentos largos sin troceado previo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y sesgos en tareas de clasificación, heredados del preentrenamiento del BERT original (sesgos de género, raza y sesgo de encuadre en el token quemado de secuencia en tareas sin ajuste).
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se conserven avisos de copyright y se indique la licencia; no impone cláusulas de compartición igual.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de mantenimiento ni de garantías de reproducibilidad del fork; conviene fijar la revisión concreta del Hub al integrarlo en producción.
- No se publica nada sobre cuantización ni sobre distribuciones en safetensors más allá de las declaradas; la confianza en los metadatos de tamaño de repo (1,8 GB) es la única señal disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tad-shanahan/mossy-bert-base-cased
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Revisión de origen declarada: `cd5ef92a9fb2f889e972770a36d4ed042daf221e` en `google-bert/bert-base-cased`
- Paper de BERT: https://arxiv.org/abs/1810.04805
