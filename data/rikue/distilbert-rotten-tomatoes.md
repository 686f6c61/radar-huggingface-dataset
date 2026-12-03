# Rikue/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario Rikue en Hugging Face. El nombre sugiere que está orientado a la clasificación de reseñas de la crítica de cine (Rotten Tomatoes), presumiblemente en una tarea de análisis de sentimiento o clasificación binaria de reseñas positivas y negativas. El modelo se ha entrenado con la librería Transformers mediante el Trainer, con 2 épocas, learning rate de 2e-05 y batch size de 8, sobre un dataset que el autor no especifica.

Se trata de un modelo encoder-only de tipo DistilBERT, con 66.955.010 parámetros totales y un tamaño de repositorio de 0,8 GB. Al derivar de distilbert-base-uncased, hereda un tokenizador WordPiece en minúsculas, sin distinción de mayúsculas, y una arquitectura transformer de 6 capas con una ventana de contexto típica de 512 tokens.

La relevancia de esta ficha es limitada: se trata de un modelo pequeño, con solo 58 descargas y sin métricas publicadas, útil como ejemplo de fine-tuning ligero para clasificación de sentimiento en dominios de reseñas, pero no como modelo de propósito general. La model card está generada automáticamente y no documenta el dataset, las métricas ni las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles, sin confirmar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder-only destilado de BERT-base. DistilBERT reduce el número de capas de 12 a 6 y conserva 66 millones de parámetros, aproximadamente el 40 % de BERT-base, manteniendo alrededor del 97 % del rendimiento del modelo original en tareas de comprensión del lenguaje según los resultados originales de Sanh et al. (2019). El tokenizador es WordPiece en minúsculas, con vocabulario de 30.522 tokens.

El entrenamiento se realizó con el Trainer de Transformers durante 2 épocas, con learning rate 2e-05, batch size de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. No se documenta el dataset utilizado, el número de tokens de entrenamiento, si hubo validación o si se aplicaron técnicas de aumento de datos. Las versiones de framework indicadas son Transformers 5.24.1, PyTorch 2.9.1+rocm7.2.1, Datasets 5.2.0 y Tokenizers 0.23.3. No se declara ninguna innovación técnica adicional más allá del fine-tuning estándar.

## Capacidades

- Clasificación de texto: cabecera de clasificación sobre la representación del token [CLS], orientada presumiblemente a reseñas de cine.
- Análisis de sentimiento: por el nombre del modelo, se espera clasificación binaria o multiclase de polaridad en reseñas.
- Procesamiento de secuencias de hasta 512 tokens, suficiente para reseñas cortas y medias.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Capacidades multilingües: no confirmadas; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Clasificación de reseñas de cine en pipelines de moderación o análisis: el modelo puede etiquetar reseñas como positivas o negativas en un servicio de agregación de críticas, aprovechando su tamaño reducido para procesar lotes grandes con bajo coste computacional.
- Análisis de sentimiento en foros y redes sociales sobre estrenos: al ser un encoder pequeño, se puede desplegar en CPU para clasificar miles de comentarios por minuto en tareas de monitorización de reputación.
- Etiquetado automático de datasets de opinión: útil como preanotador en flujos de anotación humana, donde el modelo propone una etiqueta y el anotador la revisa, reduciendo el coste de etiquetado.
- Filtrado de reseñas tóxicas o fuera de temática: combinado con reglas simples, el modelo puede descartar reseñas no relacionadas con cine antes de un análisis más profundo.
- Prototipado rápido de clasificadores de dominio específico: sirve como línea base para comparar con modelos más grandes en tareas de clasificación de reseñas, dado su bajo coste de inferencia.
- Integración en APIs de Hugging Face Inference Endpoints: el tag endpoints_compatible y text-embeddings-inference indica que puede desplegarse como servicio gestionado sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una lista de resultados vacía, por lo que no existen métricas de accuracy, F1 ni comparaciones oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (67 M de parámetros) y menos de 0,2 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sobradamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100.
- Cabe en cualquier GPU de consumo e incluso en CPU: la inferencia en CPU es viable para lotes pequeños o moderados.
- Opciones de despliegue: Transformers con PyTorch, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints, ONNX Runtime y conversión a GGUF para llama.cpp aunque no es el flujo habitual para clasificación.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera un throughput alto en GPU (miles de secuencias por segundo en lote) y decenas a cientos de secuencias por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rikue/distilbert-rotten-tomatoes | 66,9 M | 512 | Clasificación de reseñas | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Análisis de sentimiento (SST-2) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Propósito general (encoder) | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Propósito general (encoder) | mit | Hugging Face |

La comparación con distilbert-base-uncased-finetuned-sst-2-english es la más directa: ambos son DistilBERT afinados para sentimiento, pero el modelo de SST-2 cuenta con métricas publicadas y mayor adopción. bert-base-uncased y roberta-base ofrecen mayor capacidad a costa de más parámetros y latencia. No se dispone de datos de rendimiento del modelo de Rikue para comparar numéricamente.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, las métricas ni el proceso de evaluación, lo que impide validar su calidad.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas por falta de datos de validación publicados.
- El modelo base está entrenado principalmente en inglés; el soporte de otros idiomas no está confirmado.
- Ventana de contexto limitada a 512 tokens, insuficiente para reseñas largas o documentos extensos.
- Solo 58 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Aunque la licencia apache-2.0 permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento impide descartar problemas de procedencia de datos.
- No debe usarse como modelo generativo ni para tareas distintas de la clasificación para la que fue afinado.
- El nombre sugiere un dominio concreto (Rotten Tomatoes); su generalización a otros dominios de reseñas no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rikue/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
