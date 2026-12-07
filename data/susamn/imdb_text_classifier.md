# susamn/imdb_text_classifier

## Resumen

`susamn/imdb_text_classifier` es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino (fine-tuning) del modelo base `distilbert/distilbert-base-uncased` de Hugging Face. Lo publica el usuario susamn en Hugging Face y su propósito, a juzgar por el nombre y por la métrica declarada, es la clasificación de reseñas de cine del conjunto de datos IMDB (típicamente binaria: positiva o negativa). Se trata, por tanto, de un modelo pequeño y especializado, no de un modelo generativo de propósito general.

El modelo tiene 66.955.010 parámetros totales (según los pesos en safetensors) y un tamaño de repositorio de 0,5 GB. La model card es la generada automáticamente por el `Trainer` de Transformers y no documenta ni el conjunto de datos ni los usos previstos, por lo que buena parte de la información técnica (idiomas, formato de pesos adicionales, detalles del dataset) no está disponible.

Su relevancia es limitada: es un artefacto de fine-tuning de bajo perfil, con 0 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y una accuracy declarada de 0,9316 en el conjunto de evaluación. Resulta útil como ejemplo de clasificador DistilBERT ligero, pero no como modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite hasta 512 tokens, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a INT8/FP16 posible por herramientas externas, no documentada) |
| Idiomas soportados | no disponible (el modelo base es `uncased` en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `DistilBertForSequenceClassification`: un transformer encoder de tipo DistilBERT, la versión destilada de BERT desarrollada por Hugging Face, con 6 capas y 66 millones de parámetros, sobre el que se añade una cabeza de clasificación. El modelo base es `distilbert-base-uncased`, entrenado originalmente con destilación de conocimiento a partir de BERT-base.

El ajuste fino se realizó con el `Trainer` de Transformers (versión 5.24.0), PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. Los hiperparámetros declarados son: learning rate 2e-05, batch de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW (variante `ADAMW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 2 épocas. El conjunto de datos de entrenamiento no se especifica ("unknown dataset" en la model card). No se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: produce una etiqueta de clase para un texto de entrada (pipeline `text-classification`).
- Especialización probable en análisis de sentimiento sobre reseñas de cine (por el nombre `imdb`), aunque la model card no lo confirma explícitamente.
- Entrada en inglés sin distinción de mayúsculas (tokenizador `uncased` del modelo base).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es monolingüe en inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas: el modelo clasifica un texto corto en una categoría (presumiblemente positiva/negativa) con una accuracy declarada de 0,9316, adecuado para filtrado automático de opiniones en un catálogo.
- Moderación de comentarios en foros o plataformas: permite etiquetar rápidamente comentarios de usuarios y derivar los negativos a revisión humana, con un coste de inferencia muy bajo por su tamaño de 66 M de parámetros.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por tono o polaridad para priorizar la atención al cliente.
- Etiquetado de datasets a escala: usar el modelo como anotador automático para pre-etiquetar grandes volúmenes de texto antes de una revisión manual, reduciendo el esfuerzo de anotación.
- Monitorización de reputación de marca: procesar menciones o reseñas recopiladas de la web y agregar la polaridad para generar informes periódicos.
- Pipeline de experimentación docente o de prototipado: servir como ejemplo mínimo de fine-tuning de DistilBERT con el `Trainer`, útil para validar infraestructura de despliegue de clasificadores antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (datos del autor; el `model-index` no contiene entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2359 |
| Accuracy (evaluacion) | 0,9316 |

Evolución durante el entrenamiento:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 1563 | 0,2237 | 0,2007 | 0,9234 |
| 2.0 | 3126 | 0,1430 | 0,2359 | 0,9316 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (66,9 M de parámetros ≈ 268 MB de pesos), aproximadamente 134 MB en FP16 y unos 67 MB en INT8.
- GPU recomendadas: cualquier GPU moderna sirve; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. También funciona en CPU con latencias aceptables para textos cortos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o superiores, e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face), ONNX Runtime y servidores ligeros propios. No se documenta soporte explícito de vLLM, llama.cpp u Ollama (no aplicables a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y decenas de milisegundos por petición en CPU, pero no hay cifras declaradas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la información proporcionada. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| susamn/imdb_text_classifier | 66,9 M | no disponible | Clasificacion de texto | apache-2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens (segun documentacion del base) | Modelo base, sin cabeza de clasificacion | apache-2.0 | Hugging Face |
| Alternativas de clasificacion de sentimiento | no disponible | no disponible | Clasificacion | no disponible | no disponible |

No se conocen en la información disponible otros modelos comparables con métricas verificables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card es la generada automáticamente y no documenta el conjunto de datos de entrenamiento, los usos previstos ni las limitaciones; el autor no ha completado esa información.
- Riesgo de sobreajuste: la validation loss aumenta de 0,2007 (época 1) a 0,2359 (época 2) mientras la accuracy sube ligeramente, lo que sugiere que la segunda época no mejora la generalización.
- El modelo base es `uncased` en inglés; no hay evidencia de soporte multilingüe y el rendimiento en otros idiomas será previsiblemente pobre.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web en inglés, es probable que herede sesgos de ese corpus.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni documentación de procedencia de los datos de entrenamiento, lo que puede plantear dudas de cumplimiento si el dataset subyacente tuviera restricciones.
- Con 0 descargas y 0 likes, no hay evidencia de uso en producción ni de validación por la comunidad; no se recomienda para sistemas críticos sin una evaluación propia.
- No se especifica la etiqueta de salida ni el mapeo de clases, por lo que es necesario inspeccionar la configuración del modelo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/susamn/imdb_text_classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
