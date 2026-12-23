# slyfs/rubert-tiny2-ru-mixed-emotions

## Resumen

`rubert-tiny2-ru-mixed-emotions` es un modelo de clasificación de emociones multietiqueta en ruso, desarrollado por el usuario `slyfs` mediante ajuste fino completo de `cointegrated/rubert-tiny2`, un transformer BERT de 29,2 millones de parámetros. El modelo asigna a cada texto una o varias de cinco etiquetas (joy, sadness, surprise, fear, anger), con la clase "neutral" representada por un vector de salidas todo a cero.

El ajuste se realizó sobre **Mixed-RU-Emotions**, un corpus propio de 103.156 textos que fusiona CEDR, AIST, SemEval-2025, ruGoEmotions y ejemplos traducidos de conjuntos de emociones y MELD. El modelo resuelve un problema práctico: la detección simultánea de emociones en texto ruso de redes sociales, donde los mensajes suelen expresar más de una emoción a la vez y los datasets disponibles están fragmentados por dominio y plataforma.

Su relevancia radica en el tamaño reducido (repo de 0,1 GB, 29,2 M de parámetros), que permite inferencia en CPU o GPU de gama baja con baja latencia, y en la publicación de umbrales por emoción calibrados en validación. La licencia CC-BY-4.0 facilita el uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base `cointegrated/rubert-tiny2` |
| Parámetros totales | 29.195.333 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch/ONNX no documentada por el autor) |
| Idiomas soportados | ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-label) |
| Etiquetas | joy, sadness, surprise, fear, anger (neutral = todas a cero) |
| Dataset de entrenamiento | slyfs/mixed-ru-emotions (103.156 textos) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un BERT encoder de 29,2 M de parámetros heredado de `cointegrated/rubert-tiny2`, ajustado en modo completo (todos los pesos actualizados) durante 8 épocas con learning rate 5e-5, batch size 64, `max_length` de 128 tokens y precisión bf16. La función de pérdida es binary cross-entropy (BCE) con `label_smoothing` de 0,1 y sin ponderación de clases (`class_weight: none`), lo que es coherente con un esquema multietiqueta independiente por emoción.

El dataset Mixed-RU-Emotions combina cinco fuentes con una división estratificada 70/10/20 (72.208 de entrenamiento, 10.316 de validación, 20.632 de test). La composición está fuertemente desbalanceada por origen: AIST aporta aproximadamente el 58 % (60.197 filas), ruGoEmotions el 38 % (39.103), CEDR solo el 9 % (9.410), SemEval-2025 el 5 % (5.077) y los conjuntos traducidos de emociones/MELD el 2,6 % (2.683). Los ejemplos de `fear` procedentes de emotion/MELD se tradujeron con `Helsinki-NLP/opus-mt-en-ru`. Un análisis t-SNE del autor muestra que los clústeres de CEDR (LJ/Lenta/Twitter) se separan de los de AIST (Telegram/VK), lo que indica un desplazamiento de dominio relevante dentro del propio corpus.

## Capacidades

- Clasificación multietiqueta de emociones en ruso: devuelve probabilidades independientes para joy, sadness, surprise, fear y anger.
- Detección de neutralidad implícita: si ninguna etiqueta supera su umbral, el texto se considera neutral (vector de salidas todo a cero).
- Umbrales por emoción calibrados en validación: joy 0,4; sadness 0,35; surprise 0,5; fear 0,45; anger 0,5.
- Procesamiento de textos cortos de redes sociales (hasta 128 tokens), típicos de Twitter, Telegram, VK y comentarios.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro.
- Capacidad multilingüe limitada: solo ruso.

## Casos de uso

- **Moderación de comunidades en ruso**: clasificar mensajes de Telegram o VK en tiempo real para detectar anger o fear y priorizar revisiones humanas. El tamaño de 29,2 M de parámetros permite desplegarlo en CPU con latencia baja por lote.
- **Análisis de sentimiento y emociones en redes sociales**: monitorizar campañas o marcas en Twitter/X y medios rusos, agregando las cinco emociones por periodo. La ventana de 128 tokens encaja con publicaciones cortas.
- **Enrutamiento de tickets de soporte**: etiquetar automáticamente quejas de clientes con sadness o anger para dirigirlas a colas de atención prioritaria, usando los umbrales calibrados por emoción.
- **Investigación en psicología computacional**: analizar corpus de conversaciones (AIST, CEDR) para estudiar la coocurrencia de emociones; el modelo predice combinaciones multietiqueta, aunque con la limitación de que solo el 0,49 % del entrenamiento tiene más de una etiqueta activa.
- **Filtrado previo en pipelines de moderación de contenido**: primera etapa rápida que descarta textos neutros (35,4 % del dataset) antes de pasar los candidatos a un modelo mayor o a revisión humana.
- **Sistemas de alerta temprana en foros**: detectar picos de fear o anger en conversaciones públicas para activar protocolos de escalado, aprovechando la inferencia en GPU consumer o CPU.
- **Anotación asistida de datasets**: preetiquetar textos rusos con las cinco emociones para acelerar el etiquetado humano en proyectos de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test de Mixed-RU-Emotions (20.632 ejemplos):

| Métrica | Valor |
|---|---|
| Macro F1 | 0,7789 |
| Micro F1 | 0,7860 |
| Weighted F1 | 0,7857 |
| Subset accuracy | 0,7954 |
| Hamming loss | 0,0546 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: inferior a 1 GB en FP32 (29,2 M de parámetros ≈ 117 MB de pesos más activaciones para batch pequeño); en bf16, aproximadamente 60 MB de pesos.
- **GPU recomendadas**: cualquier GPU con más de 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problemas, pero también en CPU.
- **Consumer GPU**: cabe holgadamente en cualquier GPU consumer, incluso integradas; el cuello de botella será el throughput, no la memoria.
- **Opciones de despliegue**: `transformers` con pipeline de text-classification; compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub); exportable a ONNX o torchscript para inferencia en CPU.
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por lote en CPU moderna y considerablemente menor en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slyfs/rubert-tiny2-ru-mixed-emotions | 29,2 M | 128 | Emociones multietiqueta (5 clases), ruso | CC-BY-4.0 | Hugging Face |
| cointegrated/rubert-tiny2 (base) | 29,2 M | 2048 (modelo base) | Embeddings/encoder ruso | MIT (según el modelo base) | Hugging Face |
| Modelos basados en ruBERT-large o ruRoBERTa para emociones | no disponible en la información | no disponible | Clasificación de emociones en ruso | variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- **Desbalance de fuentes**: AIST domina el 58 % del dataset y CEDR solo el 9 %; el rendimiento puede degradarse en dominios tipo LJ/Lenta/Twitter frente a Telegram/VK, según el análisis t-SNE del autor.
- **Distribución de clases desplazada respecto a CEDR**: anger 12,8 % frente a 5,5 % en CEDR, surprise 13,4 % frente a 8,1 %, fear 5,6 % frente a 7,9 %, neutral 35,4 % frente a 40,2 %, joy 18,5 % frente a 20,9 %, sadness 14,3 % frente a 18,9 %. Esto puede sesgar las predicciones hacia anger y surprise.
- **Multietiqueta escasa en entrenamiento**: solo el 0,49 % del train (502 ejemplos; 1,5 % en CEDR) tiene más de una etiqueta activa, por lo que el modelo puede predecir menos combinaciones multietiqueta de las que aparecen en textos reales.
- **Ruido de traducción**: los ejemplos de `fear` provenientes de emotion/MELD se tradujeron automáticamente con `Helsinki-NLP/opus-mt-en-ru` (2.362 + 321 ejemplos tras filtrado), con posibles distorsiones semánticas.
- **Contexto corto**: 128 tokens; textos más largos se truncan, lo que puede perder señales emocionales al final del documento.
- **Solo ruso**: no está entrenado para otros idiomas; el rendimiento en texto mixto ruso-inglés no está documentado.
- **Riesgo de alucinación**: no aplica como generador, pero sí existe riesgo de falsos positivos y negativos en las etiquetas; los umbrales calibrados mitigan parcialmente este efecto.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución; es necesario citar al autor y el dataset Mixed-RU-Emotions.
- **Uso en producción**: el modelo tiene 0 descargas y 1 like en el Hub en el momento de la ficha; no hay evidencia de validación externa ni de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slyfs/rubert-tiny2-ru-mixed-emotions
- Dataset Mixed-RU-Emotions: https://huggingface.co/datasets/slyfs/mixed-ru-emotions
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Modelo de traducción usado: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
