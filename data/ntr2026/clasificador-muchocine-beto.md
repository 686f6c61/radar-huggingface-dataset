# ntr2026/clasificador-muchocine-beto

## Resumen

clasificador-muchocine-beto es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del checkpoint BERT base en castellano de la Universidad de Chile (dccuchile/bert-base-spanish-wwm-cased). Lo publica el usuario ntr2026 en Hugging Face y su propósito declarado, a partir del nombre, es clasificar textos relacionados con la web Muchocine, un conocido corpus de críticas de cine en castellano empleado habitualmente en tareas de análisis de sentimiento y clasificación de reseñas.

Técnicamente es un transformer encoder de tipo BERT con 109.854.725 parámetros (aproximadamente 110 millones), vocabulario en minúsculas y mayúsculas (cased) y entrenamiento con whole word masking sobre corpus en castellano. El ajuste fino se realizó durante 3 épocas con AdamW fused, learning rate 5e-5, batch de 64 y scheduler lineal, alcanzando una accuracy de validación de 0,9988 y una pérdida de 0,0125 según la model card.

Su relevancia es la de un modelo pequeño, ligero (repo de 0,4 GB en safetensors) y desplegable en CPU o GPU de consumo para clasificación de texto en castellano. No obstante, la información publicada es mínima: no se especifican el dataset exacto, las etiquetas, los idiomas soportados ni la licencia, y el model-index no incluye resultados de benchmarks. Cualquier uso en producción requiere validación propia y aclaración previa de la licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: dccuchile/bert-base-spanish-wwm-cased) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como bitsandbytes o GGUF, no documentada por el autor) |
| Idiomas soportados | no disponible (por el modelo base se espera castellano; no declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base en su variante para castellano: encoder bidireccional de 12 capas, atención multi-cabeza completa, embeddings con tokenización WordPiece case-sensitive y preentrenamiento con whole word masking (WWM) sobre corpus en castellano. El checkpoint base dccuchile/bert-base-spanish-wwm-cased procede de la Universidad de Chile y es uno de los BERT en castellano más utilizados como punto de partida para tareas de clasificación.

El ajuste fino se realizó con la librería transformers (versión 5.27.1), PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3, usando el Trainer. Hiperparámetros declarados: learning rate 5e-5, batch de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 3 épocas. El entrenamiento constó de 1962 pasos (654 por época). La model card indica que el dataset de entrenamiento es "None", es decir, no se documenta la composición ni el número de tokens; tampoco se menciona RLHF, DPO ni ninguna innovación técnica adicional más allá del fine-tuning supervisado estándar.

## Capacidades

- Clasificación de texto en castellano: el pipeline declarado es text-classification, orientado a asignar una etiqueta a un texto de entrada.
- Clasificación de reseñas o críticas de cine: por el nombre del modelo (muchocine) se infiere su uso previsto en el corpus Muchocine, aunque las etiquetas concretas no se documentan.
- Inferencia ligera: con unos 110 millones de parámetros, el modelo es adecuado para despliegue en CPU o GPU de consumo.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, código, matemáticas, visión, audio, tool calling ni modo thinking.

## Casos de uso

- Análisis de sentimiento en reseñas de cine: el modelo puede clasificar críticas de películas en castellano, su escenario natural dado el nombre y el corpus de referencia. Requiere confirmar previamente el conjunto de etiquetas.
- Moderación de comentarios en plataformas de contenido audiovisual: clasificación de opiniones de usuarios para detectar categorías predefinidas, con la ventaja de un modelo pequeño que puede ejecutarse en CPU.
- Enrutado de tickets de soporte en castellano: usar la salida del clasificador como señal para dirigir consultas a departamentos concretos, siempre que se reentrene o valide con datos propios.
- Etiquetado de grandes volúmenes de texto: al ser un modelo de 110 millones de parámetros, permite procesar lotes amplios con bajo coste computacional en comparación con LLM generativos.
- Filtrado y curación de datasets: clasificación automática de reseñas para construir corpus etiquetados de análisis de sentimiento en castellano.
- Prototipado rápido de pipelines de NLP: punto de partida para experimentos de clasificación en castellano mediante la API de transformers o text-embeddings-inference, con la cautela de la licencia no declarada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,0125 |
| Accuracy (evaluación) | 0,9988 |

Evolución durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,0353 | 0,0204 | 0,9971 |
| 2.0 | 1308 | 0,0141 | 0,0114 | 0,9988 |
| 3.0 | 1962 | 0,0064 | 0,0125 | 0,9988 |

El model-index del repositorio no incluye resultados adicionales (MMLU, HumanEval, GSM8K u otros). No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 para los pesos (0,4 GB de repo); en FP16 alrededor de 0,22 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo es sobredimensionado para estas GPUs, por lo que el cuello de botella será el preprocesado y el batching.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference (según tags), y herramientas de cuantización como bitsandbytes u ONNX Runtime para CPU. No se documenta soporte oficial de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| clasificador-muchocine-beto | 109,8 M | no disponible (base BERT: 512) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | ~110 M | 512 tokens | no disponible en la información | Hugging Face |
| BERT-base multilingüe (bert-base-multilingual-cased) | ~178 M | 512 tokens | Apache 2.0 (según el modelo original de Google) | Hugging Face |
| RoBERTa-base BNE (Plan TL / BSC) | ~125 M | 512 tokens | no disponible en la información | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: el autor no publica resultados frente a otros modelos y el conjunto de evaluación no se especifica, por lo que la accuracy de 0,9988 no es directamente comparable.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "None dataset", por lo que se desconoce la composición, el número de ejemplos y las etiquetas reales del clasificador.
- Accuracy de 0,9988 en validación sin contexto: un valor tan alto puede indicar un conjunto de evaluación pequeño, poco diverso o con posible fuga de datos; no debe interpretarse como rendimiento generalizable.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base dccuchile/bert-base-spanish-wwm-cased tampoco declara licencia en la información disponible.
- Idiomas no declarados: aunque el modelo base es en castellano, no se confirma el soporte de variantes dialectales ni de otros idiomas.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas con alta confianza a entradas fuera de distribución.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus Muchocine, si se usó, contiene opiniones subjetivas de una comunidad concreta.
- Contexto limitado: el modelo base BERT admite hasta 512 tokens; textos más largos requerirán truncado o segmentación, aunque este límite no se confirma en la model card.
- Sin benchmarks comparativos ni model-index poblado: no hay evidencia pública de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntr2026/clasificador-muchocine-beto
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
