# perkedelkentang/mbg-indobert

## Resumen

MBG-IndoBERT es un modelo de clasificación de sentimiento en indonesio, obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1` sobre comentarios de YouTube relativos al programa gubernamental Makan Bergizi Gratis (MBG). Lo desarrolla el usuario perkedelkentang en el marco de un proyecto final de la Cyber Academy (CPS Laboratory) y clasifica cada comentario en tres clases: Negativo, Neutro o Positivo. Su relevancia es acotada: se trata de un experimento académico reproducible más que de un modelo de propósito general.

Arquitectónicamente es un transformer tipo ALBERT (la familia IndoBERT-lite deriva de ALBERT con parámetros compartidos entre capas), con 11.685.891 parámetros totales y una longitud máxima de secuencia de 128 tokens durante el entrenamiento. El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato safetensors.

El modelo es relevante únicamente como referencia metodológica: documenta con transparencia que las etiquetas del dataset probablemente fueron generadas automáticamente (incluye una columna Confidence Score), de modo que las métricas publicadas miden la concordancia con esas etiquetas y no con anotación humana. Esa advertencia, poco habitual, lo convierte en un ejemplo útil de buenas prácticas de documentación de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ALBERT (IndoBERT-lite base p1) |
| Parametros totales | 11.685.891 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en entrenamiento; la arquitectura base admite hasta 512) |
| Tipos de cuantizacion | no disponible (no se han publicado versiones cuantizadas) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-lite-base-p1`, un encoder tipo ALBERT con compartición de parámetros entre capas, adaptado al indonesio por IndoBenchmark. Sobre él se añade una cabeza de clasificación de secuencias con tres etiquetas. El fine-tuning se realizó con max_len=128, batch=32, learning rate 2e-5, weight decay 0,01, oversampling de clases minoritarias y una única época como mejor configuración según Macro F1 en validación.

Los datos provienen del dataset de Kaggle "Indonesian YouTube Comments: MBG Program" (autor dzikriraihan), fichero `comment_sentiment.csv`, accedido el 2026-12-05. Tras deduplicar quedan 4.996 comentarios, divididos de forma estratificada 70/15/15 con semilla 42. Todos los comentarios proceden de un único vídeo de YouTube. El autor advierte que las etiquetas parecen generadas por un modelo automático (hay columna Confidence Score), por lo que no hubo anotación humana ni RLHF/DPO. No se documenta el número de tokens de entrenamiento ni la composición lingüística más allá del origen único de los datos.

## Capacidades

- Clasificación de sentimiento en tres clases (Negativo, Neutro, Positivo) sobre texto en indonesio.
- Especialización en registro informal: comentarios de YouTube con jerga y abreviaturas.
- Normalización de texto previa obligatoria mediante `mbg_core.normalize_text` del repositorio GitHub del proyecto.
- Inferencia estándar con `transformers` (`AutoTokenizer` + `AutoModelForSequenceClassification`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene modo thinking, visión ni audio.
- Multilingüismo: únicamente indonesio; no se ha evaluado en otros idiomas.

## Casos de uso

- Monitorización de opinión sobre el programa MBG: procesar lotes de comentarios de YouTube y agregar la distribución de sentimiento por vídeo o por período, usando el modelo como clasificador de una sola pasada.
- Investigación académica sobre sentimiento en indonesio informal: servir como baseline reproducible (con configuración y semilla documentadas) frente a enfoques clásicos como TF-IDF + regresión logística.
- Filtrado previo en pipelines de moderación: descartar o priorizar comentarios negativos para revisión humana, aprovechando la clase Negativo, que es la que obtiene mejor F1 (0,8557).
- Análisis de campañas de comunicación institucional: clasificar respuestas ciudadanas a anuncios oficiales para detectar focos de rechazo antes de que escalen.
- Docencia y prácticas de NLP: ejemplo completo de fine-tuning de un encoder pequeño con documentación honesta de limitaciones, útil en cursos de procesamiento de lenguaje.
- Prototipado rápido en CPU: con 11,7 millones de parámetros, el modelo se ejecuta en CPU sin GPU dedicada, lo que permite validar una idea de producto antes de invertir en modelos mayores.
- Etiquetado asistido: preetiquetar grandes volúmenes de comentarios para que anotadores humanos revisen solo los casos dudosos, especialmente la clase Neutro, que es la más débil (F1 0,4962).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (n=750):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (E3) | 0,7867 | 0,6845 |
| TF-IDF + LR (balanced) | 0,7653 | 0,6461 |

F1 por clase del modelo IndoBERT: Negativo 0,8557; Neutro 0,4962; Positivo 0,7017.

Advertencia: estas métricas miden la concordancia con etiquetas presumiblemente automáticas, no con anotación humana, y proceden de un único vídeo. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,7 M de parámetros, unos 47 MB de pesos); en fp16 alrededor de 24 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es viable incluso en iGPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090 y Apple Silicon.
- Funciona en CPU con latencias de milisegundos por lote pequeño; no se han publicado cifras de throughput.
- Opciones de despliegue: `transformers` con PyTorch, `pipeline` de Hugging Face, ONNX Runtime tras exportación, TorchScript. No hay versiones GGUF ni soporte documentado en vLLM, TGI o Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MBG-IndoBERT | 11,7 M | 128 tokens | Sentimiento 3 clases (indonesio) | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | ~11,7 M | 512 tokens | Encoder base (indonesio) | MIT | Hugging Face |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens | Encoder base (indonesio) | MIT | Hugging Face |
| TF-IDF + regresión logística | no aplica | no aplica | Sentimiento 3 clases | no aplica | Baseline del propio autor |

Frente al modelo base, MBG-IndoBERT añade la cabeza de clasificación y el ajuste al dominio, pero reduce la longitud efectiva a 128 tokens. Frente a IndoBERT-base, es diez veces más pequeño y más rápido, a costa de capacidad representacional. No se dispone de comparación con otros modelos de sentimiento en indonesio publicados en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas del dataset parecen generadas automáticamente; las métricas miden concordancia con esas etiquetas, no calidad frente a anotación humana.
- Todos los comentarios provienen de un único vídeo de YouTube, lo que limita gravemente la generalización a otros contextos, canales o registros.
- Dificultad reconocida para detectar sarcasmo, jerga reciente y sentimiento mixto.
- La clase Neutro es claramente la más débil (F1 0,4962), con riesgo alto de confusión con las otras dos.
- Ventana de 128 tokens: los comentarios largos se truncan, lo que puede eliminar la parte del texto que contiene el sentimiento.
- El autor advierte explícitamente que las predicciones no representan la opinión pública general.
- Requiere aplicar la misma normalización de texto que en entrenamiento; omitirla degrada las predicciones de forma no cuantificada.
- Licencia MIT: permite uso comercial y modificación, pero al derivar de IndoBERT-lite conviene verificar las condiciones del modelo base.
- Sin datos sobre sesgos demográficos, geográficos o políticos; dado el origen único de los datos, es probable que herede los sesgos de ese vídeo concreto.
- No apto para producción en dominios distintos al analizado sin reevaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perkedelkentang/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen (Kaggle, dzikriraihan): https://www.kaggle.com/datasets/dzikriraihan/indonesian-youtube-comments-mbg-program
- Repositorio GitHub del proyecto (referenciado en la model card como origen de `mbg_core.normalize_text`): no disponible como URL directa en la información proporcionada
- Paper de IndoBERT (IndoBenchmark): no disponible en la información proporcionada
