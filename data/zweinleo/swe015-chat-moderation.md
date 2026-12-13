# zweinleo/swe015-chat-moderation

## Resumen

swe015-chat-moderation es un clasificador de texto binario para moderación de chat en turco, desarrollado por Arda Kocadoru (usuario de Hugging Face `zweinleo`) como parte de un trabajo académico de la asignatura SWE015. El modelo distingue entre contenido limpio (`NOT`) y ofensivo (`OFF`) y se distribuye como un fine-tuning de `dbmdz/bert-base-turkish-cased`, empaquetado en tres formatos (PyTorch FP32, ONNX FP32 y ONNX INT8 dinámico) junto con alternativas ligeras basadas en léxico, tf-idf y word2vec.

El problema que resuelve es concreto: filtrar en tiempo real mensajes ofensivos en chats turcos con un coste computacional bajo. La variante servida en la aplicación de referencia es el modelo ONNX INT8, de 106 MB, con una latencia media de 27,9 ms por petición en un solo hilo de CPU (Ryzen 7 5700X, batch 1), lo que permite desplegarlo sin GPU.

Es relevante como ejemplo de pipeline completo de moderación (baseline léxico, tf-idf, embeddings propios y transformer) con evaluación sobre el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits) y umbrales de decisión ajustados en validación. No obstante, su alcance es limitado: solo turco, entrenado con tuits y no con chat de videojuegos, y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base_model: dbmdz/bert-base-turkish-cased) con cabeza de clasificación binaria |
| Parametros totales | no disponible (el modelo base BERTurk cased es de tamano base; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; el modelo base BERTurk cased admite 512 tokens) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX) e INT8 dinámico (ONNX); el repo incluye además variantes ligeras no transformer (léxico, tf-idf, word2vec + FFN, word2vec + CNN) |
| Idiomas soportados | turco (tr) |
| Licencia | cc-by-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp32.onnx, model_int8.onnx), joblib (variantes tf-idf y léxico) |

## Arquitectura y entrenamiento

El modelo principal es un fine-tuning de `dbmdz/bert-base-turkish-cased` (licencia MIT) para clasificación binaria de texto, con etiquetas `NOT` y `OFF`. Se sirve en tres artefactos: pesos PyTorch FP32 (422 MB), ONNX FP32 (422 MB) y ONNX con cuantización dinámica INT8 (106 MB), este último el que emplea la aplicación de referencia. Cada carpeta incluye un `meta.json` con el umbral de decisión ajustado sobre el split de validación.

Los datos de entrenamiento provienen del corpus de Çağrı Çöltekin, *A Corpus of Turkish Offensive Language on Social Media* (LREC 2020, CC-BY 2.0), es decir, tuits turcos anotados. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo ajuste fino adicional con RLHF o DPO. El repo incluye además cuatro baselines entrenados por el autor (léxico por distancia de edición, tf-idf con regresión logística, word2vec propio con red feedforward y word2vec propio con CNN 1D), lo que permite comparar el coste y el rendimiento del transformer frente a alternativas mucho más ligeras.

## Capacidades

- Clasificación binaria de texto: devuelve `NOT` (limpio) u `OFF` (ofensivo) para un mensaje de chat en turco.
- Moderación en tiempo real: la variante INT8 procesa una petición en 27,9 ms de media en un solo hilo de CPU.
- Despliegue sin GPU: los formatos ONNX permiten inferencia en CPU con ONNX Runtime; la aplicación descarga solo los ficheros que sirve (~135 MB).
- Umbral de decisión configurable por modelo mediante `meta.json`, ajustado en validación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente turco.
- No es un modelo generativo: no produce texto, solo una etiqueta de clasificación.

## Casos de uso

- Moderación de chat en vivo en comunidades turcas: el modelo clasifica cada mensaje entrante y permite ocultar o marcar automáticamente los etiquetados como `OFF`, con latencia inferior a 30 ms por mensaje en CPU.
- Prefiltro en pipelines de moderación con revisión humana: los mensajes marcados como ofensivos se envían a un moderador, reduciendo el volumen de revisión manual.
- Despliegue en servidores sin GPU: al ejecutarse con ONNX Runtime INT8 en un solo hilo, cabe en instancias pequeñas o en el propio backend de la aplicación de chat.
- Filtrado de comentarios en foros y secciones de noticias en turco: clasificación por lotes de comentarios antes de su publicación.
- Investigación y docencia sobre moderación de contenido: el repo incluye baselines (léxico, tf-idf, word2vec) y scripts de entrenamiento que permiten reproducir la comparativa y estudiar el equilibrio entre coste y macro-F1.
- Evaluación de sesgos y robustez en moderación en turco: al estar entrenado con tuits, sirve para medir cómo se degrada la detección en dominios distintos, como el chat de videojuegos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits), con latencia media medida en un Ryzen 7 5700X (batch 1, 300 ejecuciones, 1 hilo de CPU):

| Modelo | Macro-F1 en test | Tamano | Latencia media (1 hilo CPU) |
|---|---|---|---|
| Léxico por distancia de edición | 0.654 | 0.003 MB | 0.53 ms |
| tf-idf + regresión logística | 0.769 | 2.2 MB | 1.7 ms |
| word2vec propio + red feedforward | 0.689 | 11.8 MB | 0.3 ms |
| word2vec propio + CNN 1D | 0.728 | 11.8 MB | 0.6 ms |
| BERTurk fine-tuned, PyTorch FP32 | 0.814 | 422 MB | 81.7 ms |
| BERTurk fine-tuned, ONNX FP32 | 0.814 | 422 MB | 54.4 ms |
| BERTurk fine-tuned, ONNX INT8 dinámico | 0.815 | 106 MB | 27.9 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante servida, que corre en CPU; el modelo ONNX INT8 ocupa 106 MB en disco y requiere del orden de unos cientos de MB de RAM en ejecución.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podría ejecutar la variante FP32 sin problema, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria libre para la variante FP32; la INT8 es aún más ligera.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato servido), PyTorch con safetensors, y joblib para las variantes tf-idf y léxicas. La aplicación de referencia se arranca con `python app.py` y descarga solo los ficheros que sirve (~135 MB).
- Latencia y throughput: 27,9 ms de media por petición en un solo hilo de CPU con la variante INT8 (batch 1); 54,4 ms con ONNX FP32 y 81,7 ms con PyTorch FP32. No se publican cifras de throughput con batch mayor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro-F1 (OffensEval-TR 2020) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| swe015-chat-moderation (BERTurk INT8) | Clasificador BERT fine-tuned | no disponible (base BERTurk cased) | no disponible | 0.815 | CC-BY 2.0 | Hugging Face, 0 descargas |
| swe015 tf-idf + regresión logística | Clasificador lineal | no aplica | no aplica | 0.769 | CC-BY 2.0 (mismo repo) | Incluido en el repo |
| swe015 word2vec + CNN | CNN sobre embeddings propios | no disponible | no aplica | 0.728 | CC-BY 2.0 (mismo repo) | Incluido en el repo |
| dbmdz/bert-base-turkish-cased | Modelo base BERT | tamano base BERT | 512 tokens (BERT estándar) | no aplica (no es clasificador) | MIT | Hugging Face |

La comparativa con otros clasificadores de ofensivas en turco publicados de forma independiente no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con tuits, no con chat de videojuegos: los insultos velados o el lenguaje propio de chat suelen pasar desapercibidos, según advierte el propio autor.
- Solo turco; no cubre otros idiomas ni código mezclado.
- Riesgo de falsos positivos y falsos negativos: el macro-F1 de 0.815 implica que una parte no trivial de mensajes ofensivos no se detecta y que algunos mensajes limpios se marcarán como ofensivos.
- Sesgos potenciales: al derivar de un corpus de tuits anotados, puede heredar sesgos de anotación y de dominio (registro informal, temas concretos).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea con confianza alta en dominios distintos al de entrenamiento.
- Licencia CC-BY 2.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución al corpus original de Çöltekin (LREC 2020) y del modelo base BERTurk (MIT).
- Para producción en moderación real se recomienda combinarlo con revisión humana y recalibrar el umbral con datos del dominio objetivo.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zweinleo/swe015-chat-moderation
- Código, scripts de entrenamiento y aplicación: https://github.com/ardakocadoru/swe015-chat-moderation
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de referencia: offenseval-tr-2020 (corpus de Çağrı Çöltekin, *A Corpus of Turkish Offensive Language on Social Media*, LREC 2020, CC-BY 2.0)
