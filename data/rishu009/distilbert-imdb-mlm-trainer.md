# rIsHu009/distilbert-imdb-mlm-trainer

## Resumen

DistilBERT IMDb MLM Trainer es un checkpoint de tipo masked language model desarrollado por el usuario rIsHu009 como parte de un estudio práctico de ajuste fino de modelos de lenguaje con el ecosistema de Hugging Face. Se trata de una adaptación de dominio de `distilbert-base-uncased` sobre el corpus de reseñas de películas de IMDb, con el objetivo de reconstruir tokens enmascarados a partir de su contexto. No es un clasificador de sentimiento, pese a que el nombre histórico del repositorio pueda sugerir lo contrario: la arquitectura guardada es `DistilBertForMaskedLM` con una cabeza de predicción sobre un vocabulario de 30.522 tokens.

El modelo conserva la arquitectura destilada de DistilBERT: 6 capas de transformer, tamaño oculto de 768, 12 cabezas de atención y dimensión FFN de 3.072, con 66.985.530 parámetros totales. La longitud máxima de secuencia es de 512 tokens y los pesos se distribuyen en formato safetensors con precisión FP32. Su relevancia es fundamentalmente educativa y de experimentación: documenta un flujo de entrenamiento continuado de MLM usando el `Trainer` de Hugging Face, con un repositorio gemelo basado en Accelerate que preserva el mismo experimento con un nivel de abstracción distinto.

El checkpoint tiene un uso muy limitado en producción (3 descargas, 0 likes) y está pensado como material de estudio sobre adaptación de dominio y enmascaramiento de tokens, no como un componente listo para despliegues reales. Su licencia Apache 2.0 permite reutilización comercial, pero su calidad y su naturaleza experimental deben tenerse en cuenta antes de integrarlo en cualquier sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBertForMaskedLM (transformer encoder destilado) |
| Parametros totales | 66.985.530 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Capas de transformer | 6 |
| Tamano oculto | 768 |
| Cabezas de atencion | 12 |
| Dimension FFN | 3.072 |
| Vocabulario | 30.522 tokens (WordPiece uncased) |
| Precision de pesos | FP32 |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo DistilBERT, una versión destilada de BERT con 6 capas en lugar de 12, entrenado originalmente mediante destilación de conocimiento. Sobre esta base se ha realizado un entrenamiento continuado de masked language modeling (MLM) sobre el dataset `stanfordnlp/imdb`, compuesto por reseñas de películas en inglés. El objetivo es que el modelo aprenda a predecir tokens enmascarados a partir de su contexto, adaptando así las representaciones del modelo base al dominio de las reseñas cinematográficas.

La configuración de entrenamiento preservada en los metadatos históricos incluye learning rate de 2e-5, batch size de 128 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW, scheduler lineal, 3 épocas y precisión mixta nativa (AMP). El entorno software registrado corresponde a Transformers 4.51.3, PyTorch 2.6.0+cu124, Datasets 3.6.0 y Tokenizers 0.21.1. La pérdida de validación evolucionó de 3,2982 en la época 1 a 3,2832 en la época 2 y 3,2784 en la época 3, con una pérdida de evaluación registrada de aproximadamente 3,2700. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su procedencia.

La innovación técnica destacable es la verificación explícita de la cabeza MLM en el checkpoint: los tensores `vocab_transform`, `vocab_layer_norm` y `vocab_projector` confirman que se trata de un modelo de predicción de tokens enmascarados y no de un clasificador binario de sentimiento. El tokenizador es el estándar DistilBertTokenizer uncased, con lowercasing activado y los tokens especiales `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) en texto en inglés, especialmente en el dominio de reseñas de películas.
- Reconstrucción de contexto lingüístico a partir de tokens enmascarados, útil para estudiar representaciones léxicas y semánticas.
- Generación de distribuciones de probabilidad sobre un vocabulario de 30.522 tokens para cada posición enmascarada.
- Procesamiento de secuencias de hasta 512 tokens con el tokenizador WordPiece uncased estándar.
- No soporta tool calling ni function calling: no es un modelo instructivo ni conversacional.
- No soporta agentes ni razonamiento multi-paso: es un modelo base de MLM sin capacidades de planificación.
- Capacidades multilingües limitadas al inglés; no se ha entrenado ni evaluado en otros idiomas.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Estudio de adaptación de dominio: el checkpoint sirve para analizar cómo un modelo base como DistilBERT modifica sus representaciones al entrenarse de forma continuada sobre un corpus específico de reseñas, comparando las predicciones antes y después del ajuste.
- Docencia sobre masked language modeling: permite ilustrar en un aula o tutorial el flujo completo de tokenización, enmascaramiento aleatorio, entrenamiento con `Trainer` y evaluación de pérdida, usando un modelo pequeño que cabe en cualquier equipo.
- Experimentación con el ecosistema Hugging Face: el par de repositorios (Trainer y Accelerate) documenta dos niveles de abstracción para el mismo experimento, lo que facilita comparar ambas APIs en un entorno controlado.
- Prototipado de tareas de fill-mask en dominio cinematográfico: se puede usar para explorar qué términos predice el modelo en frases de reseñas con huecos, como análisis cualitativo de sesgos léxicos o de vocabulario aprendido.
- Generación de ejemplos para pruebas de pipelines de NLP: al ser un modelo pequeño y con licencia permisiva, puede integrarse en tests automatizados que verifiquen el correcto funcionamiento de pipelines de `fill-mask` sin coste de infraestructura.
- Investigación sobre detección de artefactos de entrenamiento: la pérdida de validación registrada (en torno a 3,27-3,30) y el reducido número de épocas permiten estudiar curvas de aprendizaje y sobreajuste en adaptaciones de dominio breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente preserva la pérdida de validación por época del entrenamiento original:

| Epoca | Paso | Perdida de validacion |
|---:|---:|---:|
| 1 | 79 | 3,2982 |
| 2 | 158 | 3,2832 |
| 3 | 237 | 3,2784 |

La pérdida de evaluación registrada en la card original es de aproximadamente 3,2700. No hay datos de MMLU, HumanEval, GSM8K ni de otras tareas estándar, y no se comparan resultados con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (67 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU con latencia aceptable para inferencia puntual.
- Opciones de despliegue: transformers con `pipeline("fill-mask")`, `AutoModelForMaskedLM`, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor); vLLM y TGI no están optimizados para modelos de este tamaño pero podrían servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-imdb-mlm-trainer | 66,99 M | 512 | MLM (fill-mask) | apache-2.0 | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 | MLM general | apache-2.0 | Hugging Face |
| bert-base-uncased | 109,5 M | 512 | MLM general | apache-2.0 | Hugging Face |
| distilbert-imdb-mlm-accelerate | no disponible | 512 | MLM (fill-mask) | no disponible | Hugging Face |

La comparación principal es con el modelo base `distilbert-base-uncased`, del que este checkpoint es una adaptación de dominio; las diferencias se limitan al ajuste sobre IMDb y no se han publicado métricas comparativas. El repositorio gemelo `distilbert-imdb-mlm-accelerate` documenta el mismo experimento con Accelerate en lugar de Trainer, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y educativo: solo 3 descargas y 0 likes, sin validación por parte de la comunidad ni benchmarks publicados; no debe usarse como componente crítico en producción.
- Riesgo de alucinación y predicciones poco fiables: al ser un MLM con pérdida de validación en torno a 3,27, sus predicciones de tokens enmascarados pueden ser imprecisas o reflejar sesgos del corpus IMDb.
- Sesgos conocidos: el corpus de reseñas de IMDb puede contener sesgos de género, culturales y de opinión cinematográfica que el modelo reproduce en sus predicciones; no se documenta ningún proceso de mitigación.
- Limitación de idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Limitación de contexto: máximo 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia del dataset IMDb y sus términos de uso.
- No es un clasificador de sentimiento: pese al nombre histórico del repositorio, no debe emplearse para tareas de análisis de opinión sin un ajuste supervisado adicional.
- Sin soporte para tool calling, agentes ni instrucciones: no es un modelo instructivo y no responde a prompts conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/rIsHu009/distilbert-imdb-mlm-trainer
- Repositorio gemelo con Accelerate: https://huggingface.co/rIsHu009/distilbert-imdb-mlm-accelerate
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
