# Saikiii-skert/mbg-indobert

## Resumen

MBG Insight es un modelo de clasificación de sentimiento en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1`, un transformer de tipo ALBERT con 11.685.891 parámetros. Lo desarrolla el usuario Saikiii-skert en el marco de un proyecto final de la Cyber Academy (división de IA) del CPS Laboratory, y su tarea concreta es clasificar comentarios de YouTube sobre el programa gubernamental indonesio Makan Bergizi Gratis (MBG) en tres clases: negativo, neutro y positivo.

El modelo es deliberadamente pequeño y especializado: no es un modelo generativo ni un asistente conversacional, sino un clasificador de secuencias de tres etiquetas entrenado sobre 4.996 comentarios tras deduplicación, con un máximo de 128 tokens de entrada. Su relevancia es acotada y de nicho: sirve como ejemplo de pipeline de análisis de opinión sobre un dominio muy concreto y como baseline ligero frente a aproximaciones clásicas como TF-IDF con regresión logística.

Conviene subrayar desde el principio que las etiquetas del dataset de origen parecen haber sido generadas automáticamente (el dataset incluye una columna Confidence Score) y que todos los comentarios provienen de un único vídeo de YouTube. Por tanto, las métricas publicadas miden la concordancia con esas etiquetas sintéticas, no con anotación humana, y la generalización a otros vídeos, plataformas o registros lingüísticos no está demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ALBERT (IndoBERT-lite), encoder bidireccional para clasificación de secuencias |
| Parametros totales | 11.685.891 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada durante el entrenamiento (max_len=128) |
| Tipos de cuantizacion | No disponible (no se documentan versiones cuantizadas) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,1 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-lite-base-p1`, un encoder ALBERT ligero preentrenado en indonesio, al que se le añade una cabeza de clasificación de secuencias con tres salidas (negativo, neutro, positivo). El ajuste fino se realizó sobre el dataset público "Indonesian YouTube Comments: MBG Program" de Kaggle (autor dzikriraihan, fichero `comment_sentiment.csv`), que tras deduplicación quedó en 4.996 comentarios, divididos de forma estratificada 70/15/15 con semilla 42.

La configuración seleccionada, escogida por Macro F1 en validación, incluye balanceo de clases (`imbalance=balanced`), sin oversampling, learning rate de 5e-05, 5 épocas, longitud máxima de 128 tokens, batch de 32 y weight decay de 0,01. Los detalles completos están en `training_config.json` y `eval_results.json` del repositorio. No se documenta uso de RLHF, DPO ni ninguna innovación arquitectónica adicional; es un fine-tuning estándar de clasificación. El autor advierte que el pipeline requiere la misma normalización de texto empleada en el entrenamiento (`mbg_core.normalize_text`, disponible en el repositorio GitHub del proyecto).

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en indonesio.
- Procesamiento de comentarios cortos de redes sociales, con truncado a 128 tokens.
- Análisis de opinión específico sobre el programa MBG y vocabulario asociado.
- Manejo de desbalance de clases mediante pesos balanceados durante el entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al indonesio; no se ha evaluado en otros idiomas.
- No incorpora modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Monitorización de opinión sobre el programa MBG: el modelo permite etiquetar automáticamente grandes volúmenes de comentarios de YouTube en indonesio y agregar la distribución de sentimiento por vídeo o por periodo, con la cautela de que solo se ha validado sobre un vídeo concreto.
- Baseline en proyectos de análisis de sentimiento en indonesio: sirve como punto de partida ligero (11,7 M de parámetros) para comparar contra TF-IDF + regresión logística u otros encoders, tal como hizo el autor en su evaluación.
- Filtrado y triaje de comentarios: en un pipeline de moderación o de atención al público, el modelo puede priorizar comentarios negativos para revisión humana, reduciendo el volumen que llega a los moderadores.
- Investigación académica sobre opinión pública y políticas alimentarias: útil para estudios exploratorios que necesiten una primera capa de etiquetado automático antes de la validación manual.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y ser un encoder pequeño, puede ejecutarse en CPU o en GPUs de gama baja para procesar lotes de comentarios sin infraestructura dedicada.
- Componente de un sistema de analítica de redes sociales: integrado en un pipeline de ingesta (por ejemplo, recogida de comentarios vía API de YouTube) para generar métricas de sentimiento en tiempo casi real.
- Docencia y prototipado: por su tamaño y licencia MIT, es adecuado como ejemplo reproducible de fine-tuning de IndoBERT en cursos y talleres.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de prueba (n=750):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (MBG Insight, E4) | 0,8267 | 0,7346 |
| TF-IDF + regresión logística (balanced) | 0,7653 | 0,6461 |

F1 por clase del modelo IndoBERT:

| Clase | F1 |
|---|---|
| Negativo | 0,8852 |
| Neutro | 0,5781 |
| Positivo | 0,7403 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores proceden de un split del propio dataset y comparan contra etiquetas que, según el autor, parecen generadas automáticamente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (11,7 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes moderados. Cualquier GPU con al menos 2 GB (GTX 1650, RTX 3050, RTX 4090, A100, H100) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), pipeline de Hugging Face, ONNX Runtime, TorchScript; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan opciones específicas para vLLM, llama.cpp o Ollama, que están orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MBG Insight (este modelo) | 11,7 M | 128 tokens | Clasificación de sentimiento en indonesio (3 clases) | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | ~11,7 M | 512 tokens (típico de IndoBERT-lite) | Encoder base indonesio, sin cabeza de clasificación | No disponible en la información | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificación de sentimiento en indonesio | No aplica | Implementación propia |

La comparación con otros clasificadores de sentimiento en indonesio de la misma categoría no está disponible en la información proporcionada. El propio autor solo compara contra el baseline TF-IDF + LR, que obtiene 0,7653 de accuracy y 0,6461 de Macro F1 frente a 0,8267 y 0,7346 del modelo IndoBERT.

## Limitaciones y advertencias

- Las etiquetas del dataset parecen generadas automáticamente (columna Confidence Score), por lo que las métricas miden concordancia con etiquetas sintéticas y no con anotación humana.
- Todos los comentarios provienen de un único vídeo de YouTube, lo que limita gravemente la generalización a otros vídeos, canales, plataformas o registros.
- Dificultad reconocida por el autor para detectar sarcasmo, jerga reciente y comentarios con sentimiento mixto.
- La clase neutra es la más débil (F1 de 0,5781), con riesgo de confusión con las clases negativa y positiva.
- El contexto de entrada está limitado a 128 tokens; comentarios más largos se truncan.
- Solo soporta indonesio; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza aparente.
- Sesgos potenciales derivados de un único vídeo y de un tema político-social concreto (programa gubernamental), que pueden reflejar la opinión de una audiencia específica.
- La licencia MIT permite uso comercial, pero la calidad y validez del modelo fuera de su dominio de entrenamiento no están garantizadas; se recomienda validación humana antes de cualquier uso en producción.
- El pipeline requiere la normalización de texto exacta del entrenamiento (`mbg_core.normalize_text`); omitirla puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saikiii-skert/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen: "Indonesian YouTube Comments: MBG Program" de dzikriraihan en Kaggle (no se proporciona URL directa en la información disponible)
- Repositorio GitHub del proyecto (mencionado en la model card, con `mbg_core.normalize_text`): no se proporciona URL en la información disponible
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
