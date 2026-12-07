# Torick63/opus-mt-en-zh-onnx-int8

## Resumen

`Torick63/opus-mt-en-zh-onnx-int8` es una conversión a ONNX con cuantización int8 del modelo de traducción `Helsinki-NLP/opus-mt-en-zh`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo resuelve la traducción automática de inglés a chino (mandarín, tanto en caracteres simplificados como tradicionales) y su principal valor añadido es el formato de despliegue: pesos ONNX cuantizados dinámicamente a int8 que ocupan aproximadamente 150 MB, lo que lo hace apto para inferencia en dispositivo (on-device) con ONNX Runtime.

La arquitectura subyacente es Marian, un transformer encoder-decoder clásico de traducción neuronal, sin mecanismos modernos de razonamiento ni tool calling. El modelo base se corresponde con la revisión `408d9bc` del repositorio original y mantiene su licencia Apache-2.0. La conversión emplea Optimum con la tarea `text2text-generation-with-past`, generando un encoder y un decoder fusionado que gestiona tanto el primer paso como los pasos con caché KV (`use_cache_branch`), de modo que los pesos del decoder se almacenan una sola vez.

Es relevante para escenarios de traducción ligera, embebida o de borde donde el tamaño y la latencia importan más que la calidad estado del arte. No es un modelo para traducción de alta fidelidad ni para pares de idiomas distintos del inglés-chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica por canal (ONNX Runtime `quantize_dynamic`, `per_channel=True`) |
| Idiomas soportados | inglés (en) y chino (zh: mandarín simplificado `>>cmn_Hans<<` y tradicional `>>cmn_Hant<<`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`), SentencePiece (`source.spm`, `target.spm`), `vocab.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de traducción neuronal de la familia Marian, la arquitectura empleada por OPUS-MT (Tiedemann y Thottingal, 2020) y entrenada en el marco del Tatoeba Translation Challenge. La conversión a ONNX se realizó con Optimum usando la tarea `text2text-generation-with-past`, que produce un encoder y un decoder fusionado con soporte de caché KV mediante la entrada `use_cache_branch`. La cuantización es dinámica int8 por canal aplicada con `quantize_dynamic` de ONNX Runtime, con la opción `EnableSubgraph` para cuantizar también las capas internas de las ramas del decoder fusionado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo base es un sistema de traducción supervisada estándar. Un detalle técnico relevante es que el modelo base fue entrenado con datos normalizados NFKC, por lo que la salida emplea puntuación ASCII (`,` `?` `!`). El token de idioma destino debe anteponerse a la entrada (`>>cmn_Hans<<` o `>>cmn_Hant<<`). Según la model card, con decodificación greedy los ficheros int8 reproducen la salida del modelo PyTorch original en 26 de 30 frases cortas de prueba (776 de 993 al añadir 963 frases de ejemplo HSK); las diferencias restantes son principalmente de redacción atribuibles a la cuantización.

## Capacidades

- Traducción automática de inglés a chino mandarín, con selección de escritura simplificada (`>>cmn_Hans<<`) o tradicional (`>>cmn_Hant<<`) mediante token de prefijo.
- Generación de texto condicionada a la tarea de traducción (seq2seq), sin capacidades generales de chat o instrucciones.
- Inferencia con caché KV gracias al decoder fusionado, lo que reduce el coste computacional en secuencias largas.
- Despliegue en dispositivo mediante ONNX Runtime, con pesos int8 de aproximadamente 150 MB.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada estrictamente al par inglés-chino.

## Casos de uso

- Traducción embebida en aplicaciones móviles o de escritorio: con unos 150 MB en int8 y ONNX Runtime, el modelo puede integrarse en apps sin conexión para traducir texto inglés a chino en local, sin depender de servicios en la nube.
- Preprocesamiento de datos multilingües en pipelines de NLP: traducción por lotes de corpus en inglés a chino antes de tareas posteriores de análisis, indexación o búsqueda, aprovechando el bajo coste de inferencia del formato int8.
- Traducción de subtítulos y contenido breve: adecuado para frases y párrafos cortos en flujos de localización de vídeo o documentación, donde la latencia baja y el tamaño reducido permiten procesar en el dispositivo de captura.
- Asistencia a la traducción en herramientas de edición: integración como motor de sugerencias en editores de texto o entornos de documentación para hablantes de inglés que redactan en chino, con la ventaja de funcionar sin red.
- Sistemas de borde con recursos limitados (Raspberry Pi, dispositivos IoT con CPU): el formato ONNX int8 permite ejecutar traducción en hardware sin GPU, algo inviable con el modelo PyTorch original en muchos de estos entornos.
- Traducción de mensajes en aplicaciones de mensajería: conversión en tiempo real de mensajes cortos inglés-chino dentro de la propia aplicación, con la limitación conocida de repeticiones ocasionales en frases muy cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comparación de fidelidad de la cuantización frente al modelo PyTorch original: coincidencia exacta en 26 de 30 frases cortas de prueba y en 776 de 993 al añadir 963 frases de ejemplo HSK, con diferencias de redacción atribuidas a la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo puede ejecutarse en CPU. El repositorio ocupa aproximadamente 0,1 GB en total.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) acelera la inferencia, pero no es necesaria; el modelo está pensado para ejecución en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de 150 MB en int8.
- Opciones de despliegue: ONNX Runtime (principal), integrable en aplicaciones mediante las APIs de Python, C++, C# o Java; también puede servirse a través de servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Torick63/opus-mt-en-zh-onnx-int8 | no disponible | no disponible | ONNX int8 (~150 MB) | Apache-2.0 | Conversión cuantizada para on-device |
| Helsinki-NLP/opus-mt-en-zh (base) | no disponible | no disponible | PyTorch/safetensors | Apache-2.0 | Modelo original sin cuantizar |
| Otros modelos OPUS-MT en-par | no disponible | no disponible | PyTorch | Apache-2.0 | Misma familia, distinto par de idiomas |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción entrenado con corpus paralelos, puede heredar sesgos de género, culturales o de dominio de dichos corpus.
- Riesgo de alucinación: en traducción automática se manifiesta como adiciones o reformulaciones; la model card advierte que, al igual que el modelo original, la decodificación greedy a veces repite una cláusula o continúa tras una frase corta (aproximadamente el 2 % de las frases cortas).
- Limitaciones de contexto e idioma: solo cubre inglés-chino; no admite otros pares de idiomas ni tareas generales. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; la conversión mantiene la misma licencia que el modelo base.
- Caveats para producción: la cuantización int8 introduce diferencias de redacción respecto al modelo original (no siempre idénticas), por lo que conviene validar la calidad en el dominio concreto de uso. La puntuación de salida es ASCII por la normalización NFKC del entrenamiento, lo que puede requerir postprocesado para adaptarse a convenciones tipográficas chinas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torick63/opus-mt-en-zh-onnx-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Paper OPUS-MT (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.wmt-1.77/
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Optimum (exportación ONNX): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
