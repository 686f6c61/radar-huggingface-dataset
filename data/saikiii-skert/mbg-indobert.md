# Saikiii-skert/mbg-indobert

## Resumen

MBG Insight es un modelo de clasificación de sentimiento en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1` sobre comentarios de YouTube relativos al programa indonesio Makan Bergizi Gratis (MBG). Lo desarrolla el usuario Saikiii-skert en el marco de un proyecto académico de Cyber Academy (CPS Laboratory) y clasifica cada comentario en tres clases: Negativo, Netral o Positivo.

El modelo parte de una arquitectura ALBERT compacta (IndoBERT-lite base P1), con 11.685.891 parámetros totales, lo que lo sitúa en la gama ultraligera: puede ejecutarse en CPU y en GPUs de consumo muy modestas. Su ventana de entrada efectiva durante el entrenamiento fue de 128 tokens, adecuada para comentarios cortos de redes sociales.

Su relevancia es acotada pero clara: es un ejemplo reproducible de pipeline de análisis de sentimiento en un idioma de recursos medios (indonesio), con licencia MIT, y sirve como base para monitorización de opinión pública sobre programas gubernamentales. Conviene tener presente que el dataset de origen parece etiquetado automáticamente y procede de un único vídeo, por lo que su generalización fuera de ese dominio es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (IndoBERT-lite base P1), transformer encoder para clasificación de secuencias |
| Parametros totales | 11.685.891 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en entrenamiento); longitud máxima nativa de la arquitectura: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, sin configuraciones publicadas) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification (3 clases: Negativo, Netral, Positivo) |
| Modelo base | indobenchmark/indobert-lite-base-p1 |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación de secuencias sobre IndoBERT-lite base P1, una variante compacta de ALBERT adaptada al indonesio. La cabeza de clasificación produce tres logits correspondientes a las clases Negativo, Netral y Positivo. No se emplea arquitectura MoE, ni mecanismos de decodificación especulativa ni atención lineal; es un encoder estándar con embedding de factores y compartición de parámetros entre capas, propia de ALBERT.

El entrenamiento se realizó sobre el dataset "Indonesian YouTube Comments: MBG Program" de Kaggle (autor dzikriraihan, archivo `comment_sentiment.csv`), con 4.996 comentarios tras deduplicación y un split estratificado 70/15/15 con semilla 42. La configuración seleccionada por Macro F1 en validación fue: estrategia de desbalanceo `balanced`, sin oversampling, learning rate 5e-05, 5 épocas (mejor época), max_len 128, batch size 32 y weight decay 0.01. Los detalles completos están en `training_config.json` y `eval_results.json` del repositorio.

Un punto crítico del entrenamiento: el dataset original incluye una columna Confidence Score, lo que sugiere que las etiquetas fueron generadas automáticamente por otro modelo. Por tanto, las métricas reportadas miden la concordancia con esas etiquetas automáticas, no con anotación humana. Además, todos los comentarios provienen de un único vídeo de YouTube, lo que introduce un sesgo de dominio importante.

## Capacidades

- Clasificación de sentimiento en indonesio en tres clases: Negativo, Netral, Positivo.
- Procesamiento de texto corto (comentarios de redes sociales) hasta 128 tokens.
- Inferencia rápida y ligera: 11,7 M de parámetros permiten ejecución en CPU.
- Compatible con la librería `transformers` mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe: únicamente indonesio.
- Requiere aplicar la misma normalización de texto usada en entrenamiento (`mbg_core.normalize_text`, disponible en el repositorio GitHub del proyecto).

## Casos de uso

- Monitorización de opinión pública sobre el programa MBG: el modelo permite clasificar automáticamente grandes volúmenes de comentarios de YouTube en Negativo, Netral y Positivo, facilitando informes agregados sobre percepción ciudadana.
- Análisis de redes sociales en indonesio: al ser un modelo de 11,7 M de parámetros, puede procesar miles de comentarios por segundo en CPU, lo que lo hace adecuado para pipelines de scraping y análisis a gran escala.
- Investigación académica en PLN para idiomas de recursos medios: sirve como línea base reproducible con licencia MIT para experimentos de clasificación de sentimiento en indonesio.
- Filtrado previo en sistemas de moderación: puede usarse para priorizar comentarios negativos que requieran revisión humana, reduciendo el volumen a inspeccionar.
- Análisis de campañas de comunicación institucional: integrado en dashboards que agreguen la distribución de sentimiento por franja temporal o por vídeo.
- Clasificación de encuestas abiertas o feedback ciudadano: cualquier texto corto en indonesio con estructura similar a comentarios puede clasificarse, siempre que se aplique la normalización de texto del proyecto.
- Prototipado rápido en entornos sin GPU: su tamaño reducido permite desplegarlo en contenedores pequeños o funciones serverless para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (n=750):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (E4) | 0.8227 | 0.7336 |
| TF-IDF + Logistic Regression (balanced) | 0.7653 | 0.6461 |

F1 por clase del modelo IndoBERT:

| Clase | F1 |
|---|---|
| Negatif | 0.8796 |
| Netral | 0.5758 |
| Positif | 0.7456 |

Advertencia: estas métricas se calculan frente a etiquetas presumiblemente generadas automáticamente, no frente a anotación humana, y sobre comentarios de un único vídeo. No se han publicado resultados en benchmarks estándar (MMLU, GLUE, IndoNLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 47 MB para los pesos (11,7 M × 4 bytes), más overhead de tokenizer y activaciones; en la práctica, menos de 1 GB en cualquier configuración.
- En FP16/BF16: aproximadamente 24 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; para procesamiento por lotes a gran escala, cualquier GPU moderna (T4, L4, A10, RTX 4090) ofrece throughput muy alto.
- Opciones de despliegue: `transformers` (PyTorch), `optimum` para exportación a ONNX, `text-embeddings-inference` no aplica (es clasificación), `vLLM` no aplica (no es modelo generativo), `llama.cpp` no aplica (no hay GGUF publicado), `Ollama` no aplica.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en CPU y throughput de miles de muestras por segundo en GPU con batch grande.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saikiii-skert/mbg-indobert | 11,7 M | 128 tokens (entrenamiento) | Sentimiento 3 clases en indonesio | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | ~11,7 M | 512 tokens (arquitectura base) | Modelo base de lenguaje en indonesio | MIT (según repositorio base, no confirmado en la información proporcionada) | Hugging Face |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens | Modelo base de lenguaje en indonesio | no disponible en la información proporcionada | Hugging Face |
| TF-IDF + Logistic Regression (baseline del propio autor) | no aplica | no aplica | Sentimiento 3 clases en indonesio | no disponible | Repositorio del proyecto |

El modelo se distingue de los modelos base de IndoBenchmark por estar especializado en una tarea concreta (sentimiento sobre comentarios MBG), mientras que aquellos son modelos de propósito general. Frente al baseline TF-IDF + LR, mejora el Macro F1 en 0,0875 puntos (0,7336 frente a 0,6461) y la accuracy en 0,0574 puntos.

## Limitaciones y advertencias

- Las etiquetas del dataset parecen generadas automáticamente (existe columna Confidence Score), por lo que las métricas reflejan concordancia con un modelo anotador, no con juicio humano.
- Todos los comentarios provienen de un único vídeo de YouTube: el modelo puede sobreajustarse a ese dominio y degradarse en otros contextos.
- Dificultad reconocida por el autor para detectar sarcasmo, jerga reciente y comentarios con sentimiento mixto.
- La clase Netral obtiene el F1 más bajo (0,5758), lo que indica confusión frecuente con las otras dos clases.
- Las predicciones no representan la opinión pública general; solo la de la muestra analizada.
- El modelo solo procesa indonesio; no se ha evaluado en otros idiomas.
- Ventana de entrada limitada a 128 tokens en entrenamiento: comentarios más largos se truncarán, con posible pérdida de información.
- Requiere aplicar la normalización de texto específica del proyecto (`mbg_core.normalize_text`); usarlo sin ella puede degradar el rendimiento.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia del modelo base y del dataset de origen antes de producción.
- No es un modelo generativo: no puede producir explicaciones ni texto, solo etiquetas de clase.

## Enlaces

- Hugging Face: https://huggingface.co/Saikiii-skert/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen (Kaggle, autor dzikriraihan): no disponible como URL directa en la información proporcionada; buscar "Indonesian YouTube Comments: MBG Program" en Kaggle.
- Repositorio GitHub del proyecto (referenciado en la model card como origen de `mbg_core.normalize_text`): URL no disponible en la información proporcionada.
