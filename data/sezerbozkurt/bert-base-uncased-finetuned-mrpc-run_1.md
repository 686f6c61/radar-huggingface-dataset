# sezerbozkurt/bert-base-uncased-finetuned-mrpc-run_1

## Resumen

Este modelo es una versión ajustada (fine-tuned) de `bert-base-uncased`, el codificador de referencia de Google, realizada por el usuario de Hugging Face `sezerbozkurt`. Se trata de un clasificador de texto especializado en tareas de pares de frases: según el propio nombre del repositorio, el ajuste se ha realizado sobre el corpus MRPC (Microsoft Research Paraphrase Corpus), cuyo objetivo es determinar si dos frases son parafrásticas entre sí. La model card, generada automáticamente por el `Trainer` de Hugging Face, no confirma explícitamente el dataset y lo describe como "unknown dataset", aunque el nombre del modelo y las métricas obtenidas (accuracy de 0,7353) son coherentes con MRPC.

El modelo conserva la arquitectura y el tamaño de BERT-base (12 capas de transformer, 110 millones de parámetros aproximados, 109.483.778 según el fichero safetensors) y añade una cabeza de clasificación binaria. No incorpora ninguna innovación técnica nueva: su valor es puramente experimental o educativo, como evidencia un proceso de entrenamiento de solo 2 épocas con lote de 128 y tasa de aprendizaje 2e-05.

Su relevancia es limitada: se trata de un modelo de bajo alcance comunitario (25 descargas, 0 likes, sin documentación adicional) que sirve principalmente como ejemplo de fine-tuning con la librería `transformers` y como punto de partida para experimentos de clasificación de paráfrasis en inglés. No está orientado a entornos de producción y no hay indicios de evaluación rigurosa más allá de la pérdida y la precisión registradas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificación binaria |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de BERT-base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (por su base `bert-base-uncased`, tokenizador sin acentos y minúsculas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un encoder transformer de 12 capas, 12 cabezas de atención y 768 dimensiones ocultas, al que se acopla una cabeza de clasificación. La tarea de ajuste es la clasificación de pares de frases (el nombre del repositorio apunta a MRPC, aunque la model card no lo especifica), donde la salida es un veredicto binario sobre si dos frases expresan el mismo contenido.

El entrenamiento utilizó los siguientes hiperparámetros declarados: tasa de aprendizaje 2e-05, lote de entrenamiento y evaluación de 128, semilla 42, optimizador AdamW (variante `ADAMW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08), planificador de tasa lineal y 2 épocas. El proceso fue breve: 58 pasos en total, con pérdida de validación final de 0,5361 y precisión de 0,7353, frente a 0,7132 tras la primera época. No se declara el número de tokens ni la composición del dataset, y no hubo etapas de RLHF ni DPO (no proceden en un clasificador de este tipo). Los frameworks empleados fueron Transformers 5.26.0, PyTorch 2.15.0+cpu, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación binaria de pares de frases en inglés: determina si dos enunciados son parafrásticos o equivalentes semánticamente (tarea típica de MRPC).
- Detección de similitud semántica a nivel de frase, útil como componente en pipelines de deduplicación textual.
- Compatibilidad con el pipeline `text-classification` de la librería `transformers` y con `text-embeddings-inference` (según las etiquetas del repositorio).
- Compatibilidad con endpoints de inferencia gestionados de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades generativas, de razonamiento, de generación de código, de visión ni de tool calling: es un modelo encoder puro para clasificación.

## Casos de uso

- Filtrado de pares de frases duplicadas: dado el nombre del modelo, puede usarse para detectar si dos titulares, reseñas o consultas dicen lo mismo, con una precisión declarada del 73,53 por ciento en el conjunto de evaluación.
- Experimentación académica con BERT: sirve como ejemplo reproducible de fine-tuning con hiperparámetros documentados (lr 2e-05, 2 épocas, lote 128) para aprender el flujo de trabajo del `Trainer`.
- Baseline para comparar métodos de parafraseo: al ser un ajuste sencillo y estándar, es un punto de referencia razonable frente a modelos más grandes o técnicas como LoRA.
- Deduplicación de datasets de entrenamiento: puede integrarse en un pipeline previo al preentrenamiento para descartar pares de frases redundantes en corpora en inglés.
- Prototipado de APIs de similitud semántica: su tamaño contenido (109 millones de parámetros, 2,2 GB el repositorio) permite desplegarlo en CPU o GPU modestas para pruebas de concepto de servicios que comparan frases.
- Docencia y material formativo: al ser un modelo generado automáticamente desde un entrenamiento corto con PyTorch en CPU, es adecuado para talleres donde se demuestre el ciclo completo de entrenamiento, guardado en safetensors y publicación en el Hub.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados estructurados (`results: []`), por lo que no hay benchmarks oficiales comparables (MMLU, GLUE agregado, etc.) publicados. Los únicos datos disponibles son los del propio entrenamiento, declarados por el autor:

| Metrica | Valor |
|---|---|
| Loss de entrenamiento (época 1) | No registrado ("No log") |
| Loss de validacion (época 1) | 0,5628 |
| Accuracy (época 1) | 0,7132 |
| Loss de validacion (época 2) | 0,5361 |
| Accuracy (época 2) | 0,7353 |

Como referencia contextual no verificada por el autor, el estado del arte en MRPC supera ampliamente el 85 por ciento de precisión, de modo que el 73,53 por ciento obtenido indica un ajuste básico, posiblemente limitado por las 2 épocas de entrenamiento.

## Requisitos de hardware

- VRAM para inferencia: con pesos en fp32, el modelo ocupa aproximadamente 440 MB; cabe con holgura en GPUs de 4 GB o incluso puede ejecutarse en CPU (el entrenamiento original se realizó con PyTorch 2.15.0+cpu).
- GPU recomendadas: no se necesitan GPUs de gama alta; cualquier GPU de consumo (GTX 1660, RTX 3060, RTX 4090 o superior) ejecuta el modelo sin dificultad.
- Consumer GPUs: sí, es totalmente viable en prácticamente cualquier GPU moderna; también es funcional en CPU para cargas ligeras, dada la naturaleza del encoder BERT-base.
- Opciones de despliegue: `transformers` con el pipeline `text-classification`, `text-embeddings-inference` (según etiquetas del repo) y endpoints de inferencia de Hugging Face. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser BERT-base en clasificación binaria, las latencias típicas son de milisegundos por par de frases en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sezerbozkurt/bert-base-uncased-finetuned-mrpc-run_1 | 109,5 M | 512 tokens (est.) | Clasificacion de parafasis (ingles) | Apache 2.0 | Publico, 25 descargas |
| google-bert/bert-base-uncased (base) | 110 M | 512 tokens | Modelo base preentrenado | Apache 2.0 | Muy amplia |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 512 tokens | Similitud semantica via embeddings | Apache 2.0 | Muy amplia |

Frente al modelo base, esta versión añade la cabeza de clasificación ajustada a la tarea de pares de frases, a costa de un rendimiento en similitud no verificado más allá del 73,53 por ciento declarado. Frente a alternativas basadas en embeddings como `all-MiniLM-L6-v2`, el enfoque de clasificador supervisado es más rígido pero puede ser más directo si la tarea es exactamente decidir si dos frases son parafrásticas.

## Limitaciones y advertencias

- La model card está generada automáticamente y está incompleta: no documenta el dataset real de entrenamiento (descrito como "unknown dataset"), los usos previstos ni las limitaciones específicas.
- La precisión declarada (0,7353) es modesta y proviene de un único conjunto de evaluación sin validación externa; no hay benchmarks de terceros que confirmen el rendimiento.
- El modelo solo es fiable en inglés; `bert-base-uncased` no está optimizado para otros idiomas y su tokenizador sin acentos degrada el rendimiento en textos multilingües.
- Al ser un clasificador de pares de frases, no sirve para generación de texto, chat ni razonamiento.
- Riesgo de alucinación: no aplicable en el sentido generativo, pero puede producir falsos positivos y falsos negativos en la clasificación de paráfrasis, especialmente con frases fuera del dominio del corpus de ajuste.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de BERT (BookCorpus y Wikipedia) y del dataset de ajuste; no se ha realizado ninguna auditoría documentada.
- La licencia Apache 2.0 no impone restricciones al uso comercial, pero la calidad del modelo y la falta de documentación lo hacen desaconsejable para producción sin evaluación previa.
- El entrenamiento fue muy breve (2 épocas, 58 pasos), lo que sugiere que el modelo está infraentrenado y que la métrica final podría mejorar con más épocas o ajuste de hiperparámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sezerbozkurt/bert-base-uncased-finetuned-mrpc-run_1
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- La búsqueda web no arrojó enlaces relevantes adicionales (papers, blogs, demos o repositorios) relacionados con este modelo.
