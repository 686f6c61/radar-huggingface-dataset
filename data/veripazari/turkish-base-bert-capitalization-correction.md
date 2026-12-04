# veripazari/turkish-base-bert-capitalization-correction

## Resumen

El modelo `turkish-base-bert-capitalization-correction` es un modelo de clasificación de tokens (token classification) basado en BERT, especializado en restaurar la capitalización correcta en textos en turco que han sido normalizados a minúsculas. Lo desarrolla originalmente el grupo de investigación ytu-ce-cosmos de la Universidad Técnica de Yildiz, y esta versión concreta es un archivo del repositorio original publicado por VeriPazarı para preservar la documentación y los metadatos.

El modelo resuelve un problema muy específico del procesamiento del lenguaje natural en turco: los textos procedentes de ASR (reconocimiento automático del habla), OCR o de pipelines de normalización suelen perder las mayúsculas y la puntuación. Este modelo se encarga únicamente de la capitalización, etiquetando cada token como minúscula, capitalizado (`one`) o todo en mayúsculas (`cap`). Se usa junto al modelo hermano de corrección de puntuación del mismo autor para reconstruir texto legible de extremo a extremo.

Arquitectónicamente es un transformer BERT base con 110 millones de parámetros, derivado de `ytu-ce-cosmos/turkish-base-bert-uncased` mediante fine-tuning para la tarea de etiquetado. Su relevancia es práctica: es una pieza pequeña, ligera y de licencia MIT que permite mejorar la calidad de salida de sistemas de transcripción y OCR en turco sin necesidad de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), fine-tuning para token classification |
| Parametros totales | 110.029.059 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitación estándar de BERT base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y TF; cuantización no documentada) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, TensorFlow (tf) |

## Arquitectura y entrenamiento

El modelo es un BERT base adaptado mediante fine-tuning supervisado para etiquetado de tokens (token classification). Parte del checkpoint `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT base entrenado específicamente para turco, y se ajusta para predecir tres etiquetas por token: minúscula, capitalizada (`one`) y mayúscula completa (`cap`). La salida se procesa con la pipeline `ner` de Transformers y se recompone con lógica de subpalabras (prefijo `##`) en el código de ejemplo.

El trabajo se enmarca en la línea de investigación del grupo ytu-ce-cosmos sobre modelos BERT turcos de tamaño pequeño y mediano (arXiv:2307.14134) y en el artículo "Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction" (ASYU 2024, IEEE), que aborda conjuntamente la corrección de puntuación y capitalización en turco. El entrenamiento se apoyó en Cloud TPUs de Google (TFRC). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de clasificación de este tipo).

## Capacidades

- Clasificación de tokens para restaurar capitalización en turco: distingue entre minúscula, inicial mayúscula y palabra completamente en mayúsculas.
- Reconstrucción de texto normalizado: pensado para operar sobre texto previamente pasado a minúsculas (con conversión de `I` a `ı`).
- Integración con el modelo de puntuación del mismo autor para un pipeline end-to-end de restauración de texto.
- Manejo de subpalabras (WordPiece) y reconstrucción de tokens fragmentados.
- Uso como componente en pipelines de posprocesado de ASR y OCR.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Posprocesado de transcripciones ASR en turco: tras convertir el audio a texto en minúsculas, el modelo restaura las mayúsculas en nombres propios e inicios de frase, mejorando la legibilidad de subtítulos y actas.
- Limpieza de texto extraído por OCR: documentos escaneados en turco suelen perder mayúsculas; este modelo las recupera token a token antes de indexar o mostrar el texto.
- Normalización de corpus para NLP: textos de redes sociales o foros escritos en minúsculas se pueden capitalizar de forma consistente antes de tareas posteriores de análisis.
- Pipeline combinado con corrección de puntuación: junto al modelo `turkish-base-bert-punctuation-correction`, reconstruye frases completas con mayúsculas y signos, tal como muestra el ejemplo de la model card.
- Preparación de datos para entrenamiento: capitalizar grandes volúmenes de texto turco normalizado para que sirvan como datos de calidad en el preentrenamiento de otros modelos.
- Mejora de interfaces de dictado y asistentes de voz: aplicar el modelo como capa final para que el texto dictado en turco aparezca con formato correcto.
- Enriquecimiento de metadatos y titulares: capitalizar títulos, nombres de entidades y encabezados generados automáticamente en sistemas de gestión de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall o F1 para la tarea de capitalización, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para los 110 millones de parámetros; menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo es tan pequeño que la GPU no es un cuello de botella.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: pipeline `ner` de Transformers, PyTorch o TensorFlow; exportación a ONNX para servir en producción; no se documenta soporte nativo en vLLM, llama.cpp u Ollama (son orientados a modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-base-bert-capitalization-correction | 110 M | no disponible (BERT base) | Capitalización (token classification) | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-punctuation-correction | no disponible | no disponible (BERT base) | Puntuación (token classification) | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-uncased | no disponible | no disponible (BERT base) | Modelo base de lenguaje | MIT | Hugging Face |
| BERT multilingual base | 178 M | 512 | Modelo base multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con modelos de corrección de capitalización en turco es limitada porque no se han publicado resultados de benchmarks en la información disponible. El modelo de puntuación del mismo autor es el complemento natural, no un competidor directo.

## Limitaciones y advertencias

- Solo soporta turco; no está entrenado para otros idiomas.
- Es un modelo de clasificación de tokens, no generativo: no puede producir texto nuevo ni razonar.
- Depende de un preprocesado específico (pasar a minúsculas, convertir `I` a `ı`, eliminar ciertos caracteres); usarlo fuera de ese pipeline puede degradar los resultados.
- Riesgo de errores en nombres propios poco frecuentes, acrónimos y entidades extranjeras.
- Posible sesgo hacia las convenciones de capitalización presentes en los datos de entrenamiento, no documentadas.
- La longitud de contexto no está documentada; como BERT base, se espera una ventana limitada (habitualmente 512 tokens), lo que obliga a trocear textos largos.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución al autor original (ytu-ce-cosmos).
- Esta copia concreta tiene 0 descargas y 0 likes, y está archivada por un tercero (VeriPazarı); para producción conviene verificar el repositorio original.
- No se documentan métricas de calidad ni evaluación independiente.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/veripazari/turkish-base-bert-capitalization-correction
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-capitalization-correction
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Modelo de puntuación complementario: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-punctuation-correction
- Paper ASYU 2024: Saoud et al., "Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction" (IEEE)
- Paper arXiv:2307.14134: Kesgin et al., "Developing and Evaluating Tiny to Medium-Sized Turkish BERT Models", https://arxiv.org/abs/2307.14134
- Plataforma del archivo: https://veripazari.com.tr
- Google TensorFlow Research Cloud: https://sites.research.google/trc/about/
