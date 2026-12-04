# Rohit252003/cadence-fast-onnx

## Resumen

Cadence-Fast ONNX INT8 es una exportación cuantizada del modelo de restauración de puntuación Cadence-Fast, desarrollado originalmente por AI4Bharat. El modelo resuelve una tarea concreta de procesamiento de lenguaje natural: insertar signos de puntuación (punto, coma, interrogación y el signo danda del devanagari, entre otros) en texto que carece de ellos, algo habitual en transcripciones de voz y en entradas de teclado en bruto. Esta versión concreta la publica el usuario Rohit252003 como artefacto ONNX de 269 MB para uso offline dentro de la aplicación de dictado ShrutLekh.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje generativo, sino de un clasificador de tokens (token-classification) que emite una etiqueta por token de entrada. Al estar exportado a ONNX con cuantización dinámica INT8, puede ejecutarse sin PyTorch y con un consumo de memoria reducido, lo que lo hace adecuado para aplicaciones de escritorio o móviles que necesitan puntuar texto en tiempo real sin conexión.

El modelo base Cadence-Fast está construido sobre la arquitectura de Google Gemma 3, según indica la propia model card, y está orientado a inglés y a las lenguas de la India. Esta exportación conserva la licencia MIT del original, aunque el uso de Gemma queda sujeto además a los términos de uso de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 (modelo de puntuación con atención bidireccional sobre secuencia completa) |
| Parametros totales | no disponible (repo de 0,3 GB; fichero ONNX de 269.681.184 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (exportación con longitud de secuencia dinámica, una frase sin padding por inferencia) |
| Tipos de cuantizacion | INT8 dinámica (QuantType.QInt8 de onnxruntime) |
| Idiomas soportados | hi (hindi), en (inglés); el modelo base cubre inglés y 22 lenguas de la India |
| Licencia | MIT (sujeta además a los términos de uso de Gemma) |
| Formato de pesos | ONNX (cadence-fast.int8.onnx); tokenizador no incluido, debe tomarse de ai4bharat/Cadence-Fast |

## Arquitectura y entrenamiento

El modelo base Cadence-Fast es un modelo de restauración de puntuación construido sobre Gemma 3, según declara la model card. La tarea se formula como clasificación de tokens: para cada token de entrada se predice una de 31 etiquetas (la 0 corresponde a "sin puntuación", la 1 a punto, la 2 a coma, la 3 a interrogación, la 11 al danda devanagari, y así hasta 31). La exportación emplea el fichero de modelado original `modeling_gemma3_punctuation.py` con `trust_remote_code` y `attn_implementation="eager"`.

El proceso de exportación se realizó con transformers 4.57.1 mediante `torch.onnx.export` (opset 17, exportador legacy) sobre un wrapper que invoca el modelo solo con `input_ids` y pasa `attention_mask={"full_attention": None, "sliding_attention": None}`, de modo que la atención cubre todos los tokens de la frase (comportamiento bidireccional). La secuencia es de longitud dinámica y no se aplica padding. Posteriormente se aplicó `onnxruntime.quantization.quantize_dynamic` con `QuantType.QInt8`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación práctica de esta versión es la eliminación de la máscara de atención en la interfaz ONNX: al procesar una única frase sin padding, el modelo atiende a todos los tokens y simplifica la firma de entrada a un solo tensor `input_ids` de tipo int64 con forma `[1, tokens]`.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y danda devanagari en texto sin puntuar, token a token.
- Clasificación de tokens con 31 etiquetas posibles según el `id2label` original.
- Procesamiento de frases individuales sin padding, con longitud de secuencia dinámica.
- Soporte de hindi e inglés; el modelo base amplía la cobertura a 22 lenguas de la India.
- Inferencia offline sin dependencia de PyTorch, gracias al formato ONNX.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un generador.

## Casos de uso

- Dictado por voz en hindi e inglés: la aplicación ShrutLekh usa esta exportación para añadir puntuación a las transcripciones ASR, que suelen carecer de ella; el modelo es adecuado por su tamaño reducido y su funcionamiento offline.
- Puntuación de subtítulos automáticos: tras un sistema de reconocimiento de voz, el modelo inserta comas y puntos en los segmentos generados antes de publicarlos.
- Preprocesado de texto para TTS: un texto sin puntuar produce prosodia pobre; este modelo permite segmentar frases y añadir pausas antes de la síntesis.
- Normalización de entradas de teclado o chat en bruto: mensajes escritos sin mayúsculas ni puntuación pueden puntuarse para mejorar su legibilidad o su procesamiento posterior.
- Limpieza de corpus para entrenamiento: textos extraídos de fuentes sin puntuación pueden normalizarse de forma masiva con inferencia ONNX por lotes de frases.
- Aplicaciones de accesibilidad: usuarios que dictan texto largo pueden obtener texto puntuado en local, sin enviar datos a la nube, gracias a la ejecución offline del artefacto ONNX.
- Integración en pipelines de edición o corrección: como paso previo a un modelo generativo, la puntuación restaurada mejora la calidad de las entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en frases de muestra en hindi, la salida del modelo INT8 coincidió con la del modelo original.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX pesa 269.681.184 bytes (aproximadamente 257 MiB); la inferencia INT8 requiere del orden de 0,3-0,5 GB de memoria, aunque no se dispone de una medición publicada.
- GPU recomendadas: no disponible; al ser un modelo pequeño, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente, y también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con cuantización dinámica INT8 ya aplicada; no se distribuyen pesos en otros formatos como GGUF, safetensors o vLLM.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| Cadence-Fast ONNX INT8 (esta ficha) | no disponible (269 MB en INT8) | no disponible | hi, en (base: 22 lenguas de la India) | ONNX INT8 | MIT + términos de Gemma |
| ai4bharat/Cadence-Fast (original) | no disponible | no disponible | en + 22 lenguas de la India | safetensors/PyTorch | MIT + términos de Gemma |
| Alternativas de restauración de puntuación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Es un clasificador de tokens, no un modelo generativo: no produce texto libre ni responde a instrucciones.
- Procesa una sola frase sin padding por inferencia; no se ha validado el comportamiento con lotes o secuencias con padding.
- El tokenizador no está incluido en el repositorio: debe tomarse `tokenizer.json` del repositorio original en la revisión indicada, lo que añade un paso de configuración y un riesgo de desalineación si cambia la revisión.
- Cobertura lingüística limitada a hindi e inglés en esta ficha; el resto de lenguas del modelo base no están verificadas en esta exportación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede insertar puntuación incorrecta en frases ambiguas o con errores de ASR.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Gemma 3 hereda las características y limitaciones de los datos de entrenamiento del modelo base.
- Restricciones de licencia: aunque la licencia es MIT, el uso está sujeto además a los términos de uso de Gemma de Google, incluida su política de usos prohibidos; conviene revisarlos antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su calidad.
- No se publican mediciones de latencia, throughput ni evaluaciones sistemáticas de precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rohit252003/cadence-fast-onnx
- Modelo base: https://huggingface.co/ai4bharat/Cadence-Fast
- Aplicación ShrutLekh: https://github.com/RohitBit-25/Shrutlek
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
