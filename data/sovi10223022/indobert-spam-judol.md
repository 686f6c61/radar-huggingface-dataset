# sovi10223022/indobert-spam-judol

## Resumen

IndoBERT-spam-judol es un modelo de clasificación de texto derivado de la familia IndoBERT (BERT para indonesio), publicado por el usuario sovi10223022 en Hugging Face. El nombre sugiere un ajuste fino orientado a la detección de spam, probablemente en indonesio y posiblemente con contenido relacionado con apuestas en línea ("judol" es un término coloquial indonesio para "judi online", juego en línea). El modelo cuenta con 124.442.882 parámetros, un tamaño coherente con la arquitectura BERT-base, y se distribuye en formato safetensors con un repositorio de 0,5 GB.

El modelo se publica sin model card, sin licencia declarada, sin idiomas especificados y sin pipeline definido, por lo que la información disponible es mínima y toda la descripción técnica se infiere de la arquitectura y del nombre. Se trata de un encoder BERT orientado a clasificación binaria o multiclase de textos, no de un modelo generativo.

Su relevancia es limitada y de nicho: puede ser útil como punto de partida para tareas de moderación de contenido o filtrado de spam en indonesio, pero su falta de documentación, de licencia explícita y de benchmarks publicados lo hacen inadecuado para producción sin una evaluación previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), familia IndoBERT |
| Parametros totales | 124.442.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT-base suelen usar 512 tokens, dato no confirmado para este modelo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (por el nombre, presumiblemente indonesio; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo encoder BERT, coherente con el recuento de 124,4 millones de parámetros que corresponde a la configuración BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El nombre "indobert" indica que parte de un checkpoint IndoBERT preentrenado y que se ha ajustado fino para una tarea de clasificación, presumiblemente detección de spam o de contenido de apuestas en línea, dado el sufijo "judol".

No se dispone de información sobre el dataset de ajuste fino, el número de ejemplos, el número de tokens de entrenamiento, la composición de los datos, ni sobre si se aplicaron técnicas de regularización, aumento de datos o balanceo de clases. Tampoco hay datos sobre el proceso de preentrenamiento del checkpoint base más allá de lo que corresponde a IndoBERT de forma genérica. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta a un texto de entrada (probablemente spam / no spam o categorías relacionadas con apuestas en línea).
- Detección de spam y contenido no deseado en indonesio, a partir de la inferencia del nombre.
- Procesamiento de secuencias cortas o medias, propio de un encoder BERT.
- No es un modelo generativo: no produce texto libre, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de agentes.

## Casos de uso

- Moderación de comentarios en foros y redes: clasificar mensajes de usuarios como spam o contenido promocional de apuestas, usando el modelo como filtro previo a la revisión humana.
- Filtrado de correo y mensajes no deseados en indonesio: integrar el clasificador en un pipeline de preprocesado que descarte mensajes sospechosos antes de pasarlos a un modelo mayor.
- Detección de promoción de juego en línea en comunidades: etiquetar publicaciones que promocionan plataformas de apuestas para su retirada automática o revisión.
- Enriquecimiento de datasets de moderación: usar el modelo para etiquetar grandes volúmenes de texto y construir conjuntos de entrenamiento para clasificadores propios.
- Investigación sobre spam en indonesio: servir como baseline para comparar con otros clasificadores en estudios académicos o internos.
- Filtro de segundo nivel en un sistema antispam: combinar la salida del modelo con reglas heurísticas o listas de bloqueo para reducir falsos positivos.
- Clasificación por lotes en pipelines de datos: procesar grandes volúmenes de texto con un encoder pequeño (0,5 GB) que se ejecuta con requisitos de hardware modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los pesos, más el overhead del runtime; en la práctica, menos de 2 GB en total.
- VRAM estimada en FP16: alrededor de 0,25 GB para los pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090, T4 o A100 son más que suficientes. También puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo con 4 GB o más, e incluso en iGPU y CPU para inferencia por lotes.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o FastAPI con transformers. No hay pesos GGUF publicados para llama.cpp u Ollama, aunque podrían generarse convirtiendo el checkpoint.
- Latencia y throughput: no disponibles; al ser un BERT-base, se espera un throughput alto en GPU (miles de textos por segundo en lote) y decenas de milisegundos por texto en CPU, pero son estimaciones no verificadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-spam-judol | 124,4 M | no disponible | Clasificación de spam | no disponible | Hugging Face |
| IndoBERT base (indolem/indobert-base-uncased) | ~124 M | 512 tokens | Modelo base preentrenado | normalmente MIT/Apache-2.0 (verificar) | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 tokens | Modelo base multilingüe | Apache-2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |

La comparativa se limita a modelos base de la misma familia o categoría, ya que no se dispone de benchmarks ni de otros clasificadores de spam en indonesio documentados en la información proporcionada. El modelo aquí descrito es un ajuste fino de un BERT-base y, por tanto, su rendimiento depende enteramente de la calidad de su dataset de ajuste, que no se documenta.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, métricas ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia antes de cualquier uso en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas y falsos positivos/negativos sin métricas publicadas que los cuantifiquen.
- Idiomas no declarados: aunque el nombre sugiere indonesio, no está confirmado; el modelo podría degradarse en otros idiomas o en variantes dialectales.
- Longitud de contexto no confirmada: como BERT-base, es probable que trunca a 512 tokens, lo que limita el análisis de documentos largos.
- Sin benchmarks: no hay evidencia pública de su calidad frente a alternativas; se recomienda evaluarlo con un conjunto de validación propio antes de usarlo.
- Riesgo de sobreajuste al dominio específico ("judol"): el modelo podría clasificar erróneamente textos legítimos que mencionen términos relacionados con apuestas.
- Repositorio con 0 descargas y 1 like: indica ausencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-08) en los metadatos: conviene tratar los datos con cautela y verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sovi10223022/indobert-spam-judol
- IndoBERT (modelo base de referencia): https://huggingface.co/indolem/indobert-base-uncased
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
