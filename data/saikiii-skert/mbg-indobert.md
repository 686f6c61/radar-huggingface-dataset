# Saikiii-skert/mbg-indobert

## Resumen

MBG Insight es un modelo de clasificación de sentimiento en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-lite-base-p1`, un transformer tipo ALBERT de arquitectura ligera. Lo desarrolla el autor Saikiii-skert en el marco de un proyecto academico de Cyber Academy (division de IA, CPS Laboratory) y su tarea concreta es clasificar comentarios de YouTube en indonesio sobre el programa gubernamental Makan Bergizi Gratis (MBG) en tres clases: Negativo, Neutro y Positivo.

El modelo resuelve un problema muy acotado: el analisis de sentimiento de opinion publica en un dominio especifico (comentarios sobre un programa de alimentacion escolar) y en un unico idioma. Con 11,68 millones de parametros y un repositorio de 0,1 GB, esta pensado para inferencia ligera en CPU o GPU de gama baja, no para uso generalista.

Su relevancia es limitada y de nicho: sirve como ejemplo de pipeline de fine-tuning sobre IndoBERT-lite con preprocesado propio, y como herramienta de analisis de comentarios en indonesio dentro de ese dominio. La propia model card advierte que las etiquetas del dataset parecen generadas automaticamente, por lo que las metricas miden la concordancia con esas etiquetas y no con anotacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (IndoBERT-lite base p1), transformer encoder para clasificacion de secuencias |
| Parametros totales | 11.685.891 |
| Parametros activos | no es MoE |
| Longitud de contexto | max_len de entrenamiento de 128 tokens (no se documenta contexto maximo del modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via PyTorch, no documentada por el autor) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-lite-base-p1`, una variante ligera de IndoBERT basada en la arquitectura ALBERT, con embedding factorization y weight sharing entre capas, lo que explica su bajo numero de parametros (11,68 M) frente a un BERT base convencional. Sobre esa base se anade una cabeza de clasificacion de secuencias con tres etiquetas de salida (Negativo, Neutro, Positivo).

El entrenamiento se realizo sobre el dataset "Indonesian YouTube Comments: MBG Program" de dzikriraihan (Kaggle), fichero `comment_sentiment.csv`, con acceso el 2026-12-13. Tras deduplicacion quedaron 4.996 comentarios, divididos de forma estratificada 70/15/15 con semilla 42 (750 ejemplos de test). La configuracion seleccionada por Macro F1 en validacion fue: estrategia de desbalance `balanced`, sin oversampling, learning rate 2e-05, mejor epoca 4, max_len 128, batch 32 y weight decay 0,01. No se documenta uso de RLHF ni DPO, al tratarse de un fine-tuning supervisado de clasificacion. Un punto critico es que la model card indica que las etiquetas del dataset parecen generadas por un modelo automatico (existe columna Confidence Score) y que todos los comentarios provienen de un unico video de YouTube.

## Capacidades

- Clasificacion de sentimiento en tres clases (Negativo, Neutro, Positivo) de texto en indonesio.
- Especializacion en comentarios de YouTube sobre el programa MBG, con preprocesado de texto propio (`mbg_core.normalize_text`).
- Inferencia ligera: 11,68 M de parametros permiten ejecucion en CPU con latencia baja.
- Integracion con el ecosistema transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo indonesio.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de comentarios en YouTube sobre el programa MBG: clasificar en lote los comentarios de videos relacionados para obtener una distribucion aproximada de sentimiento por video o por periodo.
- Analisis de opinion publica acotado: usar el modelo como primer filtro para detectar comentarios negativos que requieran revision manual, asumiendo que no representa la opinion publica general.
- Investigacion academica sobre sentimiento en indonesio: servir como baseline reproducible para comparar con otros clasificadores (por ejemplo, TF-IDF + regresion logistica, que el autor reporta como alternativa).
- Etiquetado asistido de datasets: preanotar comentarios en indonesio para su posterior revision humana, con la cautela de que el propio dataset de origen ya usa etiquetas automaticas.
- Prototipado rapido en CPU: al tener 11,68 M de parametros, permite desplegar un endpoint de clasificacion en hardware modesto para demos o validacion de concepto.
- Analisis de campanas de comunicacion institucional: medir la reaccion en comentarios a anuncios sobre alimentacion escolar, siempre dentro del dominio y registro de los datos de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (n=750):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| IndoBERT-lite (E5) | 0,7867 | 0,6901 |
| TF-IDF + LR (balanced) | 0,7653 | 0,6461 |

F1 por clase del modelo IndoBERT: Negativo 0,8554; Neutro 0,4815; Positivo 0,7335.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden la concordancia con etiquetas presuntamente generadas de forma automatica, no con anotacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,68 M de parametros, unos 47 MB de pesos) mas el overhead del tokenizador y del runtime.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son suficientes.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers con PyTorch, pipeline de `text-classification`, exportacion a ONNX, o servicio ligero con FastAPI. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a modelos generativos, no a clasificadores de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbg-indobert | 11,68 M | 128 tokens (entrenamiento) | Clasificacion de sentimiento (3 clases), indonesio | MIT | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | no disponible en la informacion | no disponible | Modelo base IndoBERT-lite (encoder) | no disponible en la informacion | Hugging Face |
| TF-IDF + regresion logistica (baseline del autor) | no aplica | no aplica | Clasificacion de sentimiento, indonesio | no disponible | No publicado como modelo |

No se dispone de datos de otros clasificadores de sentimiento en indonesio comparables en la informacion proporcionada. La unica comparacion disponible es la del propio autor frente al baseline TF-IDF + LR, con una ventaja de 0,0214 en accuracy y 0,0440 en Macro F1 a favor de mbg-indobert.

## Limitaciones y advertencias

- Las etiquetas del dataset de entrenamiento parecen generadas automaticamente (columna Confidence Score), por lo que las metricas reflejan concordancia con esas etiquetas, no calidad frente a anotacion humana.
- Todos los comentarios provienen de un unico video de YouTube, lo que limita severamente la generalizacion a otros contextos, temas o registros.
- Dificultad reconocida para detectar sarcasmo, jerga reciente y comentarios con sentimiento mixto.
- El rendimiento en la clase Neutro es bajo (F1 0,4815), con confusiones probables con las otras dos clases.
- El autor advierte explicitamente que las predicciones no representan la opinion publica en su conjunto.
- Contexto de entrenamiento de solo 128 tokens: comentarios mas largos se truncan, con perdida de informacion.
- Solo indonesio: no admite texto en otros idiomas.
- Licencia MIT, que permite uso comercial, pero la calidad y el dominio acotado hacen desaconsejable su uso en produccion sin validacion adicional.
- Requiere el mismo preprocesado de texto que en entrenamiento (`mbg_core.normalize_text`), disponible en el repositorio GitHub del proyecto; no aplicarlo degrada las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saikiii-skert/mbg-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-lite-base-p1
- Dataset de origen: "Indonesian YouTube Comments: MBG Program" de dzikriraihan en Kaggle (no se proporciona URL directa en la informacion disponible)
- Repositorio GitHub del proyecto (referenciado como origen de `mbg_core.normalize_text`): no se proporciona URL directa en la informacion disponible
- Paper o blog del modelo: no disponible
