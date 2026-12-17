# ngcsontrh/HachimiMT-60-QT-ONNX

## Resumen

HachimiMT-60-QT-ONNX es la exportación a formato ONNX del modelo de traducción automática ngocdang83/HachimiMT-60-QT, publicada por el usuario ngcsontrh. Se trata de un modelo seq2seq de arquitectura Marian (transformer encoder-decoder) especializado en traducción de chino a vietnamita (zh-vi), empaquetado para su ejecución con ONNX Runtime en CPU sin necesidad de PyTorch.

El repositorio ofrece dos variantes: una versión FP32 de referencia (~467 MB) y una versión INT8 con cuantización dinámica (~240 MB) que reduce el tamaño aproximadamente un 49% manteniendo una calidad cercana a la original. Cada variante incluye grafos separados de encoder, decoder y decoder con caché KV (decoder_with_past), lo que permite decodificación incremental eficiente.

Su relevancia radica en que permite desplegar traducción zh-vi completamente offline en entornos sin GPU, con una huella de memoria reducida y sin dependencias de marcos de deep learning pesados, lo que facilita su integración en aplicaciones de escritorio, servidores ligeros o dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QUInt8 en MatMul/Gemm, E/S y KV-cache en float32) y FP32 |
| Idiomas soportados | chino (zh) y vietnamita (vi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 14, text2text-generation-with-past) |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. La exportación ONNX separa el grafo en tres componentes: encoder_model.onnx, decoder_model.onnx y decoder_with_past_model.onnx, lo que habilita el uso de caché KV durante la generación autoregresiva y reduce el coste computacional por token decodificado.

La variante INT8 aplica cuantización dinámica con tipo QUInt8 en las operaciones MatMul y Gemm, manteniendo las entradas, salidas y la caché KV en float32. Según la model card, esta variante es más rápida y aproximadamente un 49% más pequeña que la FP32 con una calidad casi idéntica. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Traducción automática de chino a vietnamita (dirección zh → vi).
- Generación seq2seq con decodificación por haz (beam search), como se muestra en el ejemplo con num_beams=4.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU ni PyTorch.
- Soporte de decodificación incremental gracias a los grafos con caché KV (decoder_with_past).
- Integración con la librería Optimum de Hugging Face (ORTModelForSeq2SeqLM).
- Tokenización basada en SentencePiece (source.spm y target.spm incluidos en el repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: el modelo puede embeberse en una aplicación local que traduzca texto chino a vietnamita sin conexión a internet, usando la variante INT8 (~240 MB) para minimizar el espacio en disco y el consumo de RAM.
- Servidores ligeros sin GPU: al ejecutarse con ONNX Runtime en CPU, es adecuado para microservicios de traducción en contenedores sin acelerador hardware, con latencia aceptable para volúmenes moderados.
- Procesamiento por lotes de documentos: se puede integrar en pipelines de traducción masiva de textos zh-vi (por ejemplo, fichas de producto o documentación) aprovechando la decodificación con caché KV para mayor throughput.
- Traducción en dispositivos de borde: la huella reducida de la variante INT8 permite desplegarlo en dispositivos con memoria limitada donde no cabría un modelo FP32 completo.
- Integración en flujos de comercio electrónico: traducción automática de descripciones y reseñas de productos entre chino y vietnamita para plataformas transfronterizas.
- Referencia para cuantización y exportación ONNX: el repositorio sirve como ejemplo reproducible de exportación de un modelo Marian a ONNX con variantes FP32 e INT8, útil para equipos que quieran replicar el proceso con otros modelos seq2seq.
- Traducción de subtítulos o contenido breve: con max_new_tokens configurable y beam search, es aplicable a la traducción de frases y diálogos cortos en tiempo casi real en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo está pensado para ejecución en CPU con ONNX Runtime; en caso de ejecutarse en GPU, el consumo sería reducido dado el tamaño del modelo (no se dispone de cifra concreta).
- GPU recomendadas: no disponible; el diseño del repositorio está orientado a CPU.
- Cabe en consumer GPU: sí, por tamaño (240 MB en INT8, 467 MB en FP32), aunque no se documenta soporte GPU específico.
- Opciones de despliegue: ONNX Runtime (CPU), Optimum (ORTModelForSeq2SeqLM); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card solo indica cualitativamente que la variante INT8 es más rápida que la FP32.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| HachimiMT-60-QT-ONNX | Marian (seq2seq) | no disponible | no disponible | zh, vi | CC BY 4.0 | ONNX (FP32, INT8) |
| ngocdang83/HachimiMT-60-QT | Marian (seq2seq) | no disponible | no disponible | zh, vi | CC BY 4.0 | PyTorch (modelo base) |
| Otros modelos de traduccion zh-vi | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa claramente comparable es el modelo base ngocdang83/HachimiMT-60-QT, del que esta publicación es una exportación ONNX cuantizada. No se dispone de información sobre otros modelos comparables de traducción zh-vi en la documentación proporcionada.

## Limitaciones y advertencias

- Solo cubre la dirección de traducción chino → vietnamita; no se documenta soporte para la dirección inversa ni para otros pares de idiomas.
- Al ser un modelo de traducción especializado, no tiene capacidades generales de conversación, razonamiento ni generación de código.
- Riesgo de alucinación y errores de traducción inherente a los modelos seq2seq, especialmente en textos largos, dominios técnicos o terminología especializada; no se han publicado evaluaciones de calidad (BLEU, COMET u otras).
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el dominio cubierto.
- La licencia CC BY 4.0 permite uso comercial con atribución obligatoria al autor original (ngocdang83) y al exportador; es necesario incluir la atribución adecuada y enlazar la licencia.
- La variante INT8 introduce una pérdida de precisión (aunque la model card la califica de casi idéntica); en producción conviene validar la calidad frente a la versión FP32 en el dominio de aplicación.
- No se documentan límites de longitud de contexto ni de tokens de entrada; el ejemplo usa max_new_tokens=256, pero no se especifica el máximo real del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ngcsontrh/HachimiMT-60-QT-ONNX
- Modelo base original: https://huggingface.co/ngocdang83/HachimiMT-60-QT
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Librería ONNX Runtime: https://onnxruntime.ai/
- Librería Optimum de Hugging Face: https://huggingface.co/docs/optimum
