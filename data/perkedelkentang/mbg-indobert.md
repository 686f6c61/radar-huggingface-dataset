# perkedelkentang/mbg-indobert

## Resumen

MBG-Insight es un modelo de clasificación de sentimientos en indonesio, obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1` sobre comentarios de YouTube relativos al programa gubernamental Makan Bergizi Gratis (MBG). Lo desarrolla el usuario perkedelkentang en el marco de un proyecto final de la Cyber Academy (CPS Laboratory) y clasifica cada comentario en tres clases: Negativo, Neutro o Positivo. Con 11,7 millones de parámetros y una ventana de 128 tokens, es un modelo pequeño y ligero, pensado para inferencia rápida en CPU o GPU de gama baja.

Su relevancia es acotada y muy específica: demuestra un flujo completo de fine-tuning sobre un corpus de dominio concreto (comentarios de una única pieza de vídeo) y publica una comparación explícita contra una línea base TF-IDF + regresión logística. No es un modelo de propósito general ni un clasificador de sentimiento robusto en indonesio: está entrenado sobre 4.996 comentarios de un solo vídeo y sus etiquetas parecen generadas automáticamente, lo que limita seriamente su validez fuera de ese dominio.

La ficha debe leerse como lo que es: un artefacto académico reproducible con licencia MIT, útil como referencia metodológica y como componente de un pipeline muy concreto, no como una solución desplegable en producción para análisis de opinión pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (IndoBERT-lite, transformer encoder con factorización de embeddings y compartición de parámetros entre capas) |
| Parametros totales | 11.685.891 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo de 11,7 M de parámetros, la cuantización es viable pero no se documenta |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto (3 clases: Negativo / Neutro / Positivo) |
| Modelo base | indobenchmark/indobert-lite-base-p1 |
| Tamaño del repositorio | 0,2 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de IndoBERT-lite base p1, una variante ALBERT del proyecto IndoBenchmark. ALBERT reduce el coste paramétrico mediante factorización de embeddings y compartición de parámetros entre capas, lo que explica que un encoder con prestaciones de tipo base quede en 11,7 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de secuencias con tres salidas y se hace fine-tuning supervisado.

Los datos proceden del dataset de Kaggle "Indonesian YouTube Comments: MBG Program" (autor dzikriraihan), fichero `comment_sentiment.csv`, accedido el 2026-12-06. Tras deduplicación quedan 4.996 comentarios, divididos de forma estratificada 70/15/15 con semilla 42, lo que da un conjunto de test de 750 ejemplos. La configuración seleccionada, elegida por Macro F1 en validación, es: balanceo de clases `balanced`, sin oversampling, learning rate 5e-05, 5 épocas como mejor resultado, max_len 128, batch 32 y weight decay 0,01. No se documenta uso de RLHF, DPO ni ninguna innovación de decodificación; es un fine-tuning supervisado convencional.

Un detalle crítico que el propio autor señala: el dataset incluye una columna Confidence Score, lo que indica que las etiquetas probablemente fueron generadas por un modelo automático. Por tanto, las métricas publicadas miden la concordancia con esas etiquetas, no con anotación humana. Además, todos los comentarios provienen de un único vídeo de YouTube.

## Capacidades

- Clasificación de sentimiento en tres clases (Negativo, Neutro, Positivo) para texto en indonesio.
- Procesamiento de textos cortos, típicos de comentarios de redes sociales, con truncado a 128 tokens.
- Inferencia rápida y de bajo coste por su tamaño reducido (11,7 M de parámetros).
- Integración directa con la librería transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: únicamente indonesio; no se ha entrenado ni evaluado en otros idiomas.
- Requiere aplicar la misma normalización de texto usada en entrenamiento (`mbg_core.normalize_text`, disponible en el repositorio GitHub del proyecto) para obtener resultados consistentes.

## Casos de uso

- Monitorización de comentarios en un vídeo concreto sobre el programa MBG: el modelo está entrenado exactamente sobre ese dominio y ese registro lingüístico, por lo que es el escenario donde su comportamiento es más predecible.
- Filtrado previo de comentarios negativos en un panel de moderación: con un F1 de 0,8863 en la clase Negativo, puede usarse como primera pasada para priorizar la revisión humana de mensajes hostiles.
- Línea base en experimentos de clasificación de sentimiento en indonesio: sirve como referencia rápida (entrenamiento en minutos, 0,2 GB de repo) antes de invertir en modelos mayores.
- Docencia y reproducción metodológica: el proyecto publica `training_config.json`, `eval_results.json` y el código de normalización, lo que lo hace útil como ejemplo completo de fine-tuning con balanceo de clases.
- Clasificación por lotes en entornos sin GPU: sus 11,7 M de parámetros permiten procesar miles de comentarios en CPU con latencia baja.
- Prototipado de un pipeline de análisis de opinión sobre políticas públicas: válido para validar la infraestructura de ingesta, normalización y etiquetado, siempre que después se sustituya por un modelo entrenado con datos más diversos y anotación humana.
- Etiquetado asistido para ampliar un corpus: las predicciones pueden servir como preetiquetas que un anotador humano revise, dado el bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (n=750), comparando con una línea base TF-IDF + regresión logística balanceada:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (E4) | 0,8307 | 0,7379 |
| TF-IDF + LR (balanced) | 0,7653 | 0,6461 |

F1 por clase del modelo IndoBERT:

| Clase | F1 |
|---|---|
| Negativo | 0,8863 |
| Neutro | 0,5714 |
| Positivo | 0,7560 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las cifras anteriores corresponden únicamente al conjunto de test interno descrito y deben interpretarse con la cautela que impone el origen automático de las etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria sirve; no requiere A100 ni H100. Una GTX 1650, T4 o incluso una iGPU reciente son suficientes.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: transformers en Python, ONNX Runtime para exportación, o cualquier servidor de inferencia compatible con modelos de clasificación de texto. vLLM y TGI están orientados a modelos generativos y no son la vía natural para este artefacto; llama.cpp y Ollama no ofrecen soporte directo para cabezas de clasificación de este tipo sin conversión adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por muestra en CPU moderna y throughput de miles de muestras por segundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perkedelkentang/mbg-indobert | 11,7 M | 128 tokens | Clasificación de sentimiento (3 clases), indonesio, dominio MBG | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | ~11,7 M | 512 tokens típicos | Modelo base enmascarado, indonesio | no disponible en la información proporcionada | Hugging Face |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens típicos | Modelo base enmascarado, indonesio | no disponible en la información proporcionada | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación de sentimiento, indonesio | no aplica | Implementación propia |

No se dispone de datos de benchmarks comparativos con otros clasificadores de sentimiento en indonesio publicados en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Las etiquetas del dataset parecen generadas automáticamente (columna Confidence Score), de modo que las métricas miden concordancia con un modelo previo, no calidad real de clasificación.
- Todos los comentarios provienen de un único vídeo de YouTube: el dominio, el registro y el vocabulario están fuertemente sesgados y el modelo probablemente generalize mal a otros vídeos, temas o registros.
- El propio autor advierte dificultades con sarcasmo, jerga reciente y comentarios de sentimiento mixto.
- La clase Neutro es claramente la más débil (F1 0,5714), lo que hace arriesgado usar sus predicciones de neutralidad en decisiones automatizadas.
- El autor indica explícitamente que las predicciones no representan la opinión pública en su conjunto.
- Contexto limitado a 128 tokens: los comentarios más largos se truncan y pueden perder información relevante.
- Solo indonesio; no hay evidencia de comportamiento en otros idiomas ni en variantes dialectales.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia del modelo base y del dataset de origen, que no se detallan en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos sistemáticos en las clases minoritarias.
- Para producción real se recomienda reentrenar con anotación humana y datos de múltiples fuentes antes de tomar decisiones automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perkedelkentang/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen (Kaggle, dzikriraihan): "Indonesian YouTube Comments: MBG Program", fichero `comment_sentiment.csv` (no se dispone de URL directa en la información proporcionada)
- Repositorio GitHub del proyecto con `mbg_core.normalize_text`, `training_config.json` y `eval_results.json`: no disponible en la información proporcionada
- Paper de IndoBERT / IndoBenchmark: no disponible en la información proporcionada
