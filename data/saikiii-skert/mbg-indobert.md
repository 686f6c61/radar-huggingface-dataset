# Saikiii-skert/mbg-indobert

## Resumen

MBG Insight es un modelo de clasificación de sentimiento en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1`, un transformer tipo ALBERT de 11,68 millones de parámetros. Lo desarrolla el usuario Saikiii-skert en el contexto de un proyecto final de la Cyber Academy (división de IA, CPS Laboratory), y su tarea concreta es clasificar comentarios de YouTube en indonesio sobre el programa gubernamental Makan Bergizi Gratis (MBG) en tres clases: Negativo, Neutro y Positivo.

El modelo es relevante como ejemplo de adaptación de un encoder ligero a un dominio muy específico (opinión ciudadana sobre una política pública) con recursos limitados: parte de IndoBERT-lite, un checkpoint reducido pensado para inferencia económica, y se entrena sobre un conjunto de 4.996 comentarios procedentes de un único vídeo de YouTube. No es un modelo generativo ni un asistente conversacional: es un clasificador de secuencias de tres etiquetas.

Conviene subrayar desde el principio que las métricas publicadas miden la coincidencia con etiquetas presumiblemente generadas de forma automática (el dataset original incluye una columna de confianza), no con anotación humana, y que todos los datos provienen de una sola fuente. Esto acota mucho la validez externa del modelo y debe tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (IndoBERT-lite base p1), transformer encoder para clasificación de secuencias |
| Parametros totales | 11.685.891 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en entrenamiento; la arquitectura base admite más, pero el modelo se ajustó a 128) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | Negativo, Neutro, Positivo |
| Modelo base | indobenchmark/indobert-lite-base-p1 |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es un encoder ALBERT con factorización de embeddings y compartición de parámetros entre capas, en la variante lite de IndoBERT. Sobre la cabeza preentrenada se añade una capa de clasificación de tres salidas (`AutoModelForSequenceClassification`). El entrenamiento se realizó con el dataset "Indonesian YouTube Comments: MBG Program" de Kaggle (autor dzikriraihan, fichero `comment_sentiment.csv`, acceso 2026-12-06); tras deduplicar quedaron 4.996 comentarios, divididos de forma estratificada 70/15/15 con semilla 42.

La configuración seleccionada, escogida por Macro F1 en validación, fue: balanceo de clases `balanced`, sin oversampling, learning rate 2e-05, 4 épocas como mejor checkpoint, longitud máxima 128 tokens, batch de 32 y weight decay 0.01. No se documenta uso de RLHF, DPO ni destilación; es un fine-tuning supervisado convencional. Un detalle técnico importante es que el autor exige aplicar la misma normalización de texto que en entrenamiento (`mbg_core.normalize_text`, disponible en el repositorio GitHub del proyecto); omitirla degrada la calidad de las predicciones.

## Capacidades

- Clasificación de sentimiento en tres clases (Negativo, Neutro, Positivo) de comentarios en indonesio.
- Especialización en el dominio de comentarios de YouTube sobre el programa MBG; el vocabulario y los patrones aprendidos están sesgados hacia ese corpus.
- Procesamiento de textos de hasta 128 tokens, suficiente para comentarios cortos típicos de YouTube.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Multilingüismo limitado al indonesio; no se ha evaluado su comportamiento en otros idiomas.

## Casos de uso

- Monitorización de opinión sobre el programa MBG: el modelo puede clasificar en lote comentarios de vídeos de YouTube sobre la política y agregar proporciones de sentimiento por vídeo o por periodo, aprovechando que fue entrenado exactamente en ese dominio.
- Investigación social exploratoria: para estudios preliminares sobre percepción ciudadana de políticas alimentarias, sirve como etiquetador rápido de grandes volúmenes de comentarios antes de una revisión humana.
- Filtrado y priorización de moderación: clasificar comentarios negativos para que un equipo humano los revise primero, reduciendo el volumen de lectura manual en comunidades indonesias.
- Señal auxiliar en dashboards de comunicación pública: integrar las predicciones como una métrica más (junto a métricas de engagement) en paneles de seguimiento de campañas institucionales.
- Baseline para proyectos académicos: al ser un modelo pequeño (11,7 M de parámetros) y con licencia MIT, es un punto de partida reproducible para comparar con TF-IDF + regresión logística u otros encoders en tareas de sentimiento en indonesio.
- Prototipado rápido en CPU: su tamaño reducido permite ejecutar inferencia en entornos sin GPU, por ejemplo en un servicio ligero que clasifique comentarios en tiempo casi real con latencia de milisegundos por muestra.
- Etiquetado previo para ampliar datasets: usar las predicciones como preetiquetas que luego se corrigen manualmente, acelerando la construcción de corpus anotados por humanos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de prueba (n=750):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (MBG Insight, época 5) | 0.7800 | 0.6836 |
| TF-IDF + regresión logística (balanced) | 0.7653 | 0.6461 |

F1 por clase del modelo IndoBERT: Negativo 0.8502, Neutro 0.4785, Positivo 0.7221.

Advertencia: estas métricas miden la coincidencia con etiquetas del dataset que, según el propio autor, parecen generadas automáticamente (existe una columna Confidence Score), no con anotación humana. La clase Neutra es claramente la más débil (F1 0.4785). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros); no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (11,7 M de parámetros, aproximadamente 47 MB de pesos); en la práctica cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o una T4 están sobradamente dimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, o servidores de inferencia estándar (TGI, FastAPI con transformers). No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de pocos milisegundos por muestra en GPU y de decenas de milisegundos en CPU, con throughput alto en batching, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MBG Insight (este modelo) | 11,7 M | 128 tokens (entrenamiento) | Clasificación de sentimiento MBG en indonesio | MIT | Hugging Face, 0 descargas |
| indobenchmark/indobert-lite-base-p1 | ~11,7 M (base) | 512 tokens típicos | Encoder preentrenado en indonesio, sin cabeza de clasificación | no disponible | Hugging Face, ampliamente usado |
| IndoBERT base (indobenchmark) | ~124 M | 512 tokens | Encoder preentrenado en indonesio | no disponible | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica (bolsa de palabras) | no aplica | Clasificación de sentimiento MBG | no disponible | Reproducible con scikit-learn |

La comparación de rendimiento entre este modelo y el baseline TF-IDF está en la sección de benchmarks (Macro F1 0.6836 frente a 0.6461). No hay datos publicados que comparen este modelo con otros clasificadores de sentimiento en indonesio sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- Las etiquetas del dataset de entrenamiento parecen generadas automáticamente; las métricas reflejan acuerdo con esas etiquetas, no calidad frente a anotación humana.
- Todos los comentarios provienen de un único vídeo de YouTube, lo que limita gravemente la generalización a otros vídeos, temas o registros.
- El autor advierte que las predicciones no representan la opinión pública en su conjunto.
- Dificultad reconocida con sarcasmo, jerga reciente y comentarios de sentimiento mixto.
- La clase Neutra tiene un F1 bajo (0.4785), por lo que las predicciones de neutralidad son poco fiables.
- Ventana de 128 tokens: los comentarios largos se truncan y pueden perder información relevante.
- Requiere la normalización de texto exacta del entrenamiento (`mbg_core.normalize_text`); sin ella el rendimiento puede degradarse sin aviso.
- Solo indonesio; no se ha evaluado en otros idiomas ni en variantes dialectales.
- Licencia MIT: permite uso comercial, pero al derivar de IndoBERT-lite conviene revisar las condiciones del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saikiii-skert/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen (Kaggle, dzikriraihan): no disponible como enlace directo en la información proporcionada
- Repositorio GitHub del proyecto (mencionado por el autor, contiene `mbg_core.normalize_text`): no disponible como enlace directo en la información proporcionada
- Paper de IndoBERT (IndoBenchmark): no disponible en la información proporcionada
