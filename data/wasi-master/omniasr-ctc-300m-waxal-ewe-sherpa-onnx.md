# wasi-master/omniasr-ctc-300m-waxal-ewe-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-ewe-sherpa-onnx es una exportación en formato ONNX del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-ewe, un sistema CTC de aproximadamente 300 millones de parámetros especializado en ewe, una lengua nigero-congolesa hablada en Ghana, Togo y Benín. El autor de la exportación es el usuario wasi-master, mientras que el entrenamiento original corresponde a waxal-benchmarking, cuyos resultados se documentan en el paper arXiv:2606.02375. El modelo está pensado para integrarse en sherpa-onnx, el runtime de inferencia de k2-fsa que permite ejecutar modelos ASR en CPU y dispositivos móviles sin dependencias de Python.

La relevancia de esta ficha reside en su naturaleza de artefacto de despliegue: no es un modelo nuevo, sino una conversión lista para producción que acepta forma de onda cruda como entrada y emite logits CTC como salida, cuantizada a int8 para reducir el tamaño y el coste computacional. Esto lo hace apto para teclados y aplicaciones de dictado offline, como el proyecto WM Keyboard mencionado en la model card.

La información disponible es limitada: el repositorio ocupa 0,4 GB, no registra descargas ni interacciones, y la model card remite al modelo base y al paper para los detalles de entrenamiento, evaluación y limitaciones. Los datos que no aparecen en la información proporcionada se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (Omnilingual ASR) exportado a ONNX; entrada de forma de onda cruda, salida de logits CTC |
| Parametros totales | Aproximadamente 300 M (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (cuantizacion aplicada en la exportacion a ONNX) |
| Idiomas soportados | Ewe (modelo especializado en una unica lengua) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla con cabecera CTC construido sobre la familia Omnilingual ASR, según se deduce del nombre y de la descripción de la exportación ("raw waveform in, CTC logits out"). La arquitectura concreta del backbone (número de capas, dimensión de atención, mecanismo de atención) no se detalla en la información proporcionada. El entrenamiento completo fue realizado por waxal-benchmarking y se documenta en arXiv:2606.02375; la model card original describe para qué sirve y para qué no sirve el modelo, pero esos detalles no están incluidos en la información disponible. No se especifican el número de tokens de audio utilizados, la composición del corpus ni si hubo etapas de ajuste fino con RLHF o DPO, algo poco habitual en ASR.

La innovación técnica de este artefacto es la exportación y cuantización: se convierte el modelo original a ONNX con entrada de audio crudo y salida de logits CTC, y se cuantiza a int8 para su uso en sherpa-onnx. Esto permite inferencia offline en CPU y dispositivos de bajos recursos, a costa de una posible pérdida de precisión respecto al modelo en punto flotante, que no se cuantifica en la información disponible.

## Capacidades

- Reconocimiento automático del habla en ewe a partir de audio en forma de onda cruda.
- Salida a nivel de carácter o subpalabra mediante decodificación CTC (los logits CTC requieren un decodificador externo, típicamente greedy o con modelo de lenguaje en sherpa-onnx).
- Ejecución offline: el formato ONNX y el runtime sherpa-onnx permiten inferencia local sin conexión.
- Inferencia en CPU y dispositivos móviles gracias a la cuantización int8 y al tamaño reducido del repositorio (0,4 GB).
- Integración con teclados y aplicaciones de dictado, como WM Keyboard.
- No se documentan en la información disponible capacidades de traducción, identificación de idioma, diarización, puntuación automática ni tool calling.

## Casos de uso

- Dictado por voz offline en ewe: integrado en un teclado móvil como WM Keyboard, el modelo transcribe audio del micrófono en local, sin enviar datos a servidores, lo que protege la privacidad y funciona sin conectividad.
- Subtitulado de audio y vídeo en ewe: se puede procesar una pista de audio con sherpa-onnx y generar transcripciones para archivos de vídeo, útil para medios locales y archivos orales.
- Documentación de lenguas minoritarias: investigadores y lingüistas pueden transcribir grabaciones de campo en ewe de forma automática y revisar después las salidas, reduciendo el coste de la transcripción manual.
- Aplicaciones de accesibilidad: entrada de texto por voz para personas con movilidad reducida en comunidades ewe, ejecutándose en dispositivos de gama baja.
- Asistentes de voz embebidos: comandos y consultas por voz en ewe dentro de aplicaciones locales o dispositivos IoT con CPU, donde un modelo de 300 M cuantizado a int8 es viable.
- Transcripción de reuniones y llamadas: procesamiento por lotes de grabaciones en ewe con sherpa-onnx en servidores CPU, sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper arXiv:2606.02375 y a la model card del modelo base para los datos de evaluación, pero no incluye cifras de WER, MMLU ni otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX int8 de aproximadamente 300 M de parámetros, el peso de los pesos ronda los 0,3 GB, por lo que la inferencia en CPU es el escenario principal.
- GPU recomendadas: no se especifican; el runtime sherpa-onnx está orientado a CPU, aunque puede ejecutarse en GPU si se compila con soporte CUDA.
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño del modelo; cualquier GPU con al menos 1 GB de memoria libre podría alojarlo.
- Opciones de despliegue: sherpa-onnx (runtime nativo para C++, Python, Android, iOS y otros), con soporte de decodificación CTC; también es posible cargar el ONNX con ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-ewe-sherpa-onnx | ~300 M | No disponible | Ewe | CC-BY-4.0 | ONNX int8 |
| waxal-benchmarking/omniasr-ctc-300m-waxal-ewe (modelo base) | ~300 M | No disponible | Ewe | No disponible en la información | Pesos originales (no especificado) |
| Otros modelos ASR multilingües de tamano similar | No disponible | No disponible | Múltiples | No disponible | No disponible |

La comparación con alternativas de la misma categoría (por ejemplo, modelos ASR multilingües de 300 M de parámetros) no está disponible en la información proporcionada. El modelo base es la referencia directa y comparte arquitectura y entrenamiento; la diferencia principal es el formato y la cuantización.

## Limitaciones y advertencias

- Especialización monolingüe: el modelo está entrenado para ewe; no se espera un rendimiento aceptable en otras lenguas.
- Sesgos: no se documentan en la información disponible; al entrenarse con un corpus concreto, puede reflejar los sesgos demográficos y dialectales de ese corpus.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones incorrectas o palabras inventadas, especialmente con audio ruidoso o acentos no representados; no se han publicado tasas de error.
- Limitaciones de contexto: no se especifica la duración máxima de audio soportada ni el comportamiento con segmentos largos.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del paper para asegurar el cumplimiento.
- Cuantización int8: puede degradar la precisión respecto al modelo original en punto flotante; no se han publicado comparativas de WER entre ambas versiones.
- Mantenimiento: el repositorio no registra descargas ni interacciones y fue creado en 2026; no hay garantía de soporte continuado por parte del autor de la exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-ewe-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-ewe
- Paper: https://arxiv.org/abs/2606.02375
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
