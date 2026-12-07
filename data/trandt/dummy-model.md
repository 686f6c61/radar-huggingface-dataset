# trandt/dummy-model

## Resumen

`trandt/dummy-model` es un modelo publicado en Hugging Face por el usuario trandt bajo la librería transformers. A pesar del nombre, no se trata de un modelo generativo al uso: la etiqueta de pipeline es `fill-mask`, lo que lo sitúa en la familia de modelos de representación enmascarada (estilo BERT/RoBERTa), y la etiqueta `camembert` sugiere una arquitectura derivada de RoBERTa adaptada al francés. El repositorio ocupa 0,4 GB y contiene pesos en formato safetensors con 110.655.493 parámetros totales, un tamaño coherente con la variante base de CamemBERT.

La model card es la plantilla automática de Hugging Face, sin información cumplimentada: no declara autoría real, datos de entrenamiento, licencia, idiomas ni resultados de evaluación. Tampoco registra descargas ni likes, y las fechas de creación y actualización (diciembre de 2026) apuntan a un artefacto de pruebas o a un volcado automatizado más que a un modelo entrenado y publicado con intención de uso.

Por tanto, esta ficha documenta lo que puede verificarse objetivamente a partir de los metadatos del repositorio y advierte de que cualquier uso en producción requeriría validar primero el modelo contra una tarea concreta, dado que no existe evidencia publicada de su calidad, procedencia de datos ni condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo CamemBERT (RoBERTa adaptado a francés), según etiqueta `camembert`; detalles no disponibles |
| Parametros totales | 110.655.493 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CamemBERT base usa 512 tokens, pero no se confirma en el repo) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no hay GGUF ni ONNX publicados) |
| Idiomas soportados | no disponible (la etiqueta `camembert` sugiere francés, sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline declarado | fill-mask |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La etiqueta `camembert` y el pipeline `fill-mask` apuntan a un encoder transformer bidireccional con objetivo de modelado de lenguaje enmascarado (MLM). CamemBERT, del que este modelo tomaría su arquitectura, es un RoBERTa entrenado sobre el corpus OSCAR en francés; sin embargo, la model card de `trandt/dummy-model` no confirma ni el corpus, ni el número de tokens, ni si hubo fine-tuning posterior. El recuento de 110,6 millones de parámetros encaja con la configuración base de CamemBERT (12 capas, 768 de dimensión oculta, 12 cabezas de atención), pero no hay confirmación explícita en el repositorio.

No se dispone de información sobre datos de entrenamiento, hiperparámetros, régimen de precisión (fp16/bf16/fp32), procesos de RLHF o DPO (no aplicables a un modelo MLM), ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card incluye únicamente los marcadores `[More Information Needed]` en todas las secciones.

## Capacidades

- Relleno de máscaras (fill-mask): el pipeline declarado permite predecir tokens enmascarados en una secuencia, típicamente para completar frases o evaluar representaciones contextuales.
- Extracción de embeddings contextuales: como encoder, puede emplearse para obtener representaciones de tokens o de frases (con pooling adicional) destinadas a clasificación, NER o similitud semántica.
- Fine-tuning para tareas discriminativas: al ser un encoder MLM, es candidato natural para ajuste en clasificación de texto, etiquetado de secuencias y question answering extractivo, siempre que se valide su calidad.
- Capacidades multilingües: no confirmadas; la etiqueta `camembert` sugiere francés, pero no hay declaración de idiomas.
- Tool calling / function calling: no soportado (no es un modelo instructivo ni generativo).
- Razonamiento multi-paso y agentes: no soportado.
- Modo thinking, visión o audio: no disponible.
- Generación de texto libre: no es su objetivo; el pipeline es exclusivamente fill-mask.

## Casos de uso

- Prototipado de pipelines de NLP en francés: usar el modelo como base para completar máscaras y comprobar el flujo de tokenización antes de sustituirlo por un CamemBERT verificado, dado que su tamaño (110 M) permite iterar en CPU.
- Evaluación de infraestructura de inferencia: al ser un artefacto de 0,4 GB con safetensors, sirve para probar despliegues con transformers o endpoints compatibles sin consumir recursos significativos.
- Extracción de embeddings para búsqueda semántica: aplicar mean-pooling sobre las salidas del encoder para indexar documentos y comparar similitudes, previa validación de que las representaciones son útiles en el dominio objetivo.
- Clasificación de texto con fine-tuning: ajustar una cabeza de clasificación sobre el encoder para tareas como detección de spam o análisis de sentimiento, siempre que se disponga de datos etiquetados y se confirme la licencia.
- Etiquetado de secuencias (NER): fine-tuning sobre el encoder para reconocimiento de entidades en textos franceses, aprovechando la naturaleza bidireccional del modelo.
- Question answering extractivo: entrenar una cabeza de span prediction sobre el encoder para responder preguntas sobre pasajes, un uso estándar de los modelos MLM.
- Docencia y experimentación: como ejemplo mínimo de modelo fill-mask para demostrar el ciclo cargar-tokenizar-predecir en transformers sin coste de cómputo relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación cumplimentada y el repositorio no adjunta métricas de MMLU, GLUE, XNLI ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,22 GB para pesos, con margen amplio para batches grandes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). El modelo no requiere aceleradores de datacenter.
- CPU: inferencia viable en CPU para lotes pequeños; el tamaño lo permite.
- Opciones de despliegue: transformers (nativo), endpoints compatibles (tag `endpoints_compatible`), y en teoría ONNX o TorchScript si se exporta; no hay GGUF ni llama.cpp publicados al no ser un modelo generativo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trandt/dummy-model | 110,6 M | no disponible | fill-mask | no disponible | Hugging Face (0 descargas) |
| camembert-base (ALMANACH) | ~110 M | 512 tokens | fill-mask | MIT | Hugging Face, ampliamente usado |
| bert-base-multilingual-cased | ~178 M | 512 tokens | fill-mask | Apache 2.0 | Hugging Face |
| distilcamembert-base | ~68 M | 512 tokens | fill-mask | MIT | Hugging Face |

La comparación se basa en la arquitectura inferida por la etiqueta `camembert`; los datos de los modelos alternativos provienen de sus respectivas model cards públicas. `trandt/dummy-model` no ofrece métricas propias que permitan situarlo frente a ellos.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, sesgos, procedencia ni evaluación; cualquier afirmación sobre su comportamiento es especulativa.
- Licencia no declarada: no puede asumirse uso comercial; es imprescindible contactar con el autor o sustituir el modelo antes de integrarlo en producción.
- Idiomas no confirmados: la etiqueta `camembert` sugiere francés, pero no hay declaración oficial; usarlo en castellano u otros idiomas sin validación es arriesgado.
- Riesgo de alucinación en fill-mask: las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento (desconocido).
- Cero tracción: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay issues ni discusiones que aporten contexto.
- Fechas anómalas: creación y actualización en diciembre de 2026, lo que refuerza la hipótesis de artefacto de pruebas o error de metadatos.
- Sin garantías de reproducibilidad: al no documentarse el entrenamiento, no puede replicarse ni auditarse.
- No apto para generación de texto, agentes ni tool calling: el pipeline es exclusivamente fill-mask.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trandt/dummy-model
- Paper de CamemBERT (referencia arquitectónica inferida): https://arxiv.org/abs/1911.03894
- Paper de RoBERTa (base de CamemBERT): https://arxiv.org/abs/1907.11692
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
