# SicuWave/Tsunami_V1

## Resumen

TsunamiV1 es un modelo de clasificación de texto en coreano desarrollado por SicuWave, orientado a la detección binaria de contenido tóxico y discurso de odio. Se trata de un fine-tuning de XLM-RoBERTa con una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`), que recibe una frase y devuelve dos logits (normal frente a tóxico) que, tras softmax, permiten obtener una probabilidad de toxicidad.

El modelo resuelve un problema acotado y frecuente en plataformas coreanas: filtrar automáticamente comentarios, mensajes de chat o publicaciones que contengan insultos, lenguaje ofensivo o expresiones de odio. Con 278 millones de parámetros y una ventana de entrada máxima de 256 tokens, está pensado para integrarse en pipelines de moderación de contenido como primer filtro, no como sistema de decisión final.

Su relevancia actual radica en que cubre un nicho lingüístico (coreano) con licencia MIT, lo que facilita su adopción comercial y su integración en servicios de moderación. No obstante, sus métricas declaradas (F1 de 0,833 y recall de 0,762 sobre un subconjunto de 500 muestras) indican que debe combinarse con revisión humana u otras señales antes de tomar decisiones sancionadoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa con cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado automático si se supera) |
| Tipos de cuantizacion | no disponible (solo se menciona FP32 en CPU y FP16/autocast en GPU) |
| Idiomas soportados | coreano |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación binaria de texto (tóxico / normal) |
| Etiquetas de salida | 2 clases (logits) con `id2label` en la configuración |
| Umbral recomendado | 0,75 |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa, un transformer encoder multilingüe basado en RoBERTa, al que se le añade una cabeza lineal de clasificación para dos clases. La entrada se tokeniza a nivel de frase con un máximo de 256 tokens; las secuencias más largas se truncan. La salida son dos logits que, aplicando softmax, se interpretan como probabilidad de toxicidad (o su complemento, según la configuración de `id2label`).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de fine-tuning, ni si se emplearon técnicas de ajuste como RLHF, DPO o calibración de umbrales. La evaluación declarada se realizó sobre la partición de validación del dataset Korean UnSmile (`smilegate-ai/kor_unsmile`), binarizando las 9 categorías de odio en una única etiqueta positiva y excluyendo filas con etiquetas contradictorias o con solo designaciones personales. El subconjunto de evaluación fue de 500 muestras aleatorias (seed=42), con 366 tóxicas y 134 normales.

## Capacidades

- Clasificación binaria de frases en coreano: determina si un texto contiene lenguaje tóxico, ofensivo o de odio.
- Detección de insultos, expresiones de odio y lenguaje abusivo en frases individuales.
- Salida probabilística (softmax) que permite ajustar el umbral de decisión según la necesidad del servicio.
- Procesamiento por lotes (batch inference) con soporte de GPU y FP16 mediante `torch.autocast`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No es multimodal: no procesa visión, audio ni vídeo.
- No genera texto: es exclusivamente un modelo de clasificación.

## Casos de uso

- Moderación de comentarios en plataformas coreanas: el modelo actúa como primer filtro sobre cada comentario, marcando como tóxicos aquellos cuya probabilidad supere el umbral de 0,75, y derivando el resto a revisión humana o publicación directa. Su F1 de 0,833 en el conjunto de evaluación lo hace adecuado para reducir el volumen de contenido que llega a los moderadores.
- Filtrado previo en chats y foros: integrado en el backend de mensajería, se ejecuta sobre cada mensaje antes de su entrega, bloqueando o etiquetando los que superen el umbral. El procesamiento por lotes permite agrupar mensajes y reducir el coste computacional.
- Detección de lenguaje ofensivo en reseñas de productos: las plataformas de comercio electrónico coreanas pueden usar el modelo para marcar reseñas con insultos o expresiones de odio antes de su publicación, manteniendo la calidad del contenido visible.
- Análisis de redes sociales y monitorización de marca: el modelo permite clasificar grandes volúmenes de publicaciones y medir la proporción de contenido tóxico asociado a una marca o tema, usando el umbral ajustado según se priorice precisión o recall.
- Investigación sobre discurso de odio en coreano: el modelo sirve como línea base reproducible (licencia MIT, pesos safetensors) para comparar técnicas de detección o para construir clasificadores multi-etiqueta sobre las 9 categorías de UnSmile.
- Sistemas de seguridad infantil en plataformas educativas: como filtro complementario en foros escolares o plataformas de aprendizaje, marcando mensajes potencialmente abusivos para revisión docente, siempre con supervisión humana dado el recall del 0,762.
- Clasificación por lotes de datasets existentes: para investigadores que necesiten etiquetar corpus coreanos con una etiqueta binaria de toxicidad, el modelo ofrece una alternativa rápida en CPU (aproximadamente 19 muestras por segundo en FP32 con batch 64) o en GPU con FP16.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el subconjunto de 500 muestras de la partición de validación de Korean UnSmile (366 tóxicas, 134 normales), con umbral 0,75:

| Metrica | Valor |
|---|---|
| Accuracy | 0,776 (388/500) |
| Precision | 0,918 |
| Recall | 0,762 |
| Specificity | 0,813 |
| Balanced Accuracy | 0,788 |
| F1 | 0,833 |

Matriz de confusión (tóxico = positivo):

| | Predicho: tóxico | Predicho: normal |
|---|---|---|
| Real: tóxico | TP 279 | FN 87 |
| Real: normal | FP 25 | TN 109 |

Rendimiento de inferencia declarado (CPU, FP32, batch 64, 3 calentamientos, dos mediciones):

| Metrica | Valor |
|---|---|
| Throughput (con tokenización) | 18,6 - 19,7 muestras/s |
| Latencia por muestra | 50,7 - 53,7 ms |

No se han publicado mediciones en GPU en la información disponible. El autor advierte que, al ser la proporción de tóxicos del 73,2 %, predecir siempre "tóxico" daría una accuracy de 0,732, por lo que recomienda atender también a Balanced Accuracy y F1.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB de pesos más overhead de activaciones; en FP16 se reduce a unos 550-600 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura y procesar lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Despliegue: compatible con `transformers` (biblioteca nativa), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y puede exportarse a ONNX o cuantizarse para llama.cpp/Ollama si se convierte a GGUF, aunque el autor no documenta estas rutas.
- Latencia y throughput: en CPU, aproximadamente 19 muestras/s con batch 64 en FP32; en GPU no hay datos publicados, pero se espera un throughput muy superior con FP16 y lotes grandes.
- El modelo expone `endpoints_compatible`, lo que facilita su despliegue en Hugging Face Inference Endpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TsunamiV1 (SicuWave) | 278 M | 256 tokens | Clasificación binaria de toxicidad en coreano | MIT | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 tokens | Modelo base multilingüe (sin fine-tuning de toxicidad) | MIT | Hugging Face |
| Korean UnSmile baseline (smilegate-ai) | no disponible | no disponible | Clasificación multi-etiqueta de odio en coreano | no disponible | Hugging Face |
| KcELECTRA / Koelectra-based toxicity models | ~100-300 M | 128-512 tokens | Clasificación de toxicidad en coreano | variable | Hugging Face |

La comparativa se limita a alternativas de la misma categoría (clasificadores de toxicidad en coreano). TsunamiV1 destaca por su licencia MIT explícita y por publicar métricas detalladas con matriz de confusión, aunque su contexto de 256 tokens es más corto que el de XLM-RoBERTa base (512). No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con los modelos alternativos.

## Limitaciones y advertencias

- Recall de 0,762: aproximadamente el 24 % de las frases tóxicas no se detectan. No debe usarse como filtro único; se recomienda combinarlo con revisión humana u otras reglas.
- Evaluación sobre solo 500 muestras de un único dataset (Korean UnSmile), con una distribución muy sesgada hacia lo tóxico (73,2 %). Las métricas pueden no generalizar a otros dominios.
- Sensibilidad al dominio: el rendimiento puede degradarse en chats, videojuegos, comentarios con jerga, neologismos o insultos ofuscados, dado que el entrenamiento y la evaluación se basan en UnSmile.
- Sin contexto: el modelo procesa frases individuales, por lo que puede clasificar erróneamente ironía, citas, sarcasmo o expresiones dependientes del contexto conversacional.
- Clasificación binaria: no distingue entre los 9 subtipos de odio de UnSmile (género, origen, religión, etc.), lo que limita su uso para análisis granular.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de falsos positivos y falsos negativos que pueden derivar en sanciones injustas si se usa para moderar automáticamente.
- Restricciones de licencia: la licencia MIT del modelo es permisiva para uso comercial, pero el modelo base (XLM-RoBERTa) y el dataset (Korean UnSmile) tienen sus propias licencias y requisitos de citación que deben verificarse por separado.
- Umbral de 0,75 recomendado por el autor, pero debe recalibrarse sobre datos propios según el objetivo del servicio (minimizar falsos positivos o minimizar omisiones).
- No se documentan sesgos específicos del modelo en la información disponible; sin embargo, al entrenarse sobre un dataset de discurso de odio coreano, puede heredar los sesgos de anotación de dicho corpus.
- El modelo no está verificado por un tercero: todas las métricas declaradas tienen `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicuWave/Tsunami_V1
- Dataset Korean UnSmile: https://huggingface.co/datasets/smilegate-ai/kor_unsmile
- Licencia MIT: https://opensource.org/licenses/MIT
- Documentación de XLM-RoBERTa (modelo base): no disponible en la información proporcionada
- Paper de XLM-RoBERTa: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
