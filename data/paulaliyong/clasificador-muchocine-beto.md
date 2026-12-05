# paulaliyong/clasificador-muchocine-beto

## Resumen

El modelo `clasificador-muchocine-beto` es un ajuste fino (fine-tuning) del modelo BERT base en castellano `dccuchile/bert-base-spanish-wwm-cased`, desarrollado por el usuario paulaliyong. Se trata de un clasificador de texto orientado, por el nombre, a la clasificación de contenido relacionado con la web Muchocine (reseñas de cine en castellano). El modelo se ha entrenado con la librería Transformers y se distribuye en formato safetensors con un total de 109.854.725 parámetros, lo que corresponde a la arquitectura BERT base estándar.

El problema que resuelve es la clasificación automática de textos en castellano en categorías predefinidas, aunque la model card no especifica cuáles son las etiquetas ni la naturaleza exacta del dataset de entrenamiento. Su relevancia es limitada: se trata de un modelo de nicho, sin descargas ni interacciones en el momento de la consulta, y con documentación incompleta. No obstante, puede resultar útil como referencia para tareas de clasificación de reseñas o sentimiento en castellano.

La arquitectura es un transformer encoder de tipo BERT, con un tamaño de contexto típico de 512 tokens (heredado del modelo base), aunque este dato no se explicita en la información disponible. El modelo declara una precisión de 0,9993 en el conjunto de evaluación, si bien no se detalla la composición de dicho conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, variante WWM cased) |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased`, un BERT base entrenado con whole word masking y texto en castellano. Sobre esta base se ha realizado un ajuste fino supervisado para clasificación de texto, con los siguientes hiperparámetros declarados en la model card: learning rate de 5e-05, tamaño de lote de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas de entrenamiento. El entrenamiento se realizó con Transformers 5.26.0, PyTorch 2.11.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador BERT). Tampoco se detalla ninguna innovación técnica más allá del ajuste fino estándar. La pérdida de validación final fue de 0,0038 y la precisión de 0,9993 tras 4.905 pasos de entrenamiento.

## Capacidades

- Clasificación de texto en castellano (etiquetas no especificadas).
- Generación de embeddings de texto mediante la torre encoder de BERT, reutilizables para similitud o clustering.
- Ajuste fino adicional sobre el modelo para nuevas categorías (transfer learning).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al castellano (según el modelo base).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas de cine: el modelo puede etiquetar reseñas de la web Muchocine en categorías (por ejemplo, positivas/negativas o géneros), aprovechando su ajuste específico sobre este dominio.
- Análisis de sentimiento en castellano: dado su entrenamiento sobre textos de reseñas, puede emplearse para inferir polaridad en opiniones de productos o servicios, aunque requeriría validación previa.
- Filtrado de contenido en foros o comentarios: clasificación automática de mensajes para moderación, con la cautela de que las etiquetas no están documentadas.
- Extracción de embeddings para búsqueda semántica: la representación del token [CLS] o el pooling medio pueden usarse para indexar documentos y recuperar similares.
- Punto de partida para fine-tuning en dominios afines: al ser un BERT base en castellano, puede reentrenarse con pocos datos para nuevas taxonomías de clasificación.
- Clasificación por lotes en pipelines de datos: integrable en flujos de procesamiento de texto con la librería Transformers para etiquetar grandes volúmenes de reseñas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card. No se han publicado resultados en el model-index (lista vacía).

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0038 |
| Accuracy (evaluacion) | 0,9993 |
| Loss (validacion, epoca 3) | 0,0038 |
| Accuracy (validacion, epoca 3) | 0,9993 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 440 MB (109,8 M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 220 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en GTX 1650, RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU de consumo (incluso en iGPU con suficiente memoria compartida).
- Opciones de despliegue: Transformers (pipeline de text-classification), Text Embeddings Inference (TEI), ONNX Runtime, TorchScript.
- Latencia y throughput: no disponibles; para un BERT base en una RTX 4090 se esperan varios cientos de inferencias por segundo con lotes pequeños, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| clasificador-muchocine-beto | 109,8 M | no disponible (512 típico) | no disponible | Hugging Face (0 descargas) |
| dccuchile/bert-base-spanish-wwm-cased | 109,8 M | 512 | Apache 2.0 (modelo base) | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | 125 M | 512 | Apache 2.0 | Hugging Face |
| finiteautomata/beto-sentiment-analysis | 109,8 M | 512 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones "More information needed"; no se documentan las etiquetas, el dataset ni el uso previsto.
- La precisión de 0,9993 puede reflejar un conjunto de evaluación pequeño o poco representativo; no hay información sobre la distribución de clases.
- Riesgo de sobreajuste al dominio Muchocine: el rendimiento puede degradarse en otros dominios o registros.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de género, ideología o estilo.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base es Apache 2.0, pero el ajuste fino no declara licencia.
- Contexto limitado a 512 tokens (heredado del modelo base), insuficiente para documentos largos.
- Sin soporte multilingüe más allá del castellano.
- No apto para generación de texto, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulaliyong/clasificador-muchocine-beto
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
