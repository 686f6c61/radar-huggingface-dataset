# wasi-master/omniasr-ctc-300m-waxal-dag-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-dag-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-dag, publicada por wasi-master para su uso con la librería sherpa-onnx. El modelo original, desarrollado por waxal-benchmarking, es un sistema CTC de aproximadamente 300 millones de parámetros orientado a la transcripción de audio en formato de onda cruda (raw waveform) a logits CTC, y esta versión lo empaqueta en formato ONNX cuantizado a int8 para inferencia en dispositivos con recursos limitados.

La relevancia de esta ficha radica en su orientación práctica: no se trata de un modelo nuevo entrenado desde cero, sino de una conversión de despliegue pensada para integrarse en la aplicación WM Keyboard, en su función Offline Omnilingual. El modelo base está documentado en el paper arXiv:2606.02375, que describe el entrenamiento y los objetivos del sistema original.

La información disponible sobre esta exportación es muy limitada: el repositorio tiene 0 descargas y 0 likes, fue creado el 29 de noviembre de 2026 y ocupa 0,4 GB. No se detallan idiomas soportados, composición del dataset ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre audio en forma de onda cruda; detalles internos del backbone no disponibles |
| Parametros totales | aproximadamente 300 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización aplicada en la exportación a ONNX) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (exportación sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con salida CTC que recibe directamente la forma de onda del audio y produce logits CTC, sin un frontend separado de extracción de características acústicas en el pipeline de exportación. El nombre indica un tamaño de aproximadamente 300 millones de parámetros. No se dispone de información sobre la arquitectura interna del backbone (tipo de transformer, capas, dimensión oculta) en la documentación proporcionada.

Todo el entrenamiento fue realizado por waxal-benchmarking, según indica la model card de esta exportación, y se documenta en el paper arXiv:2606.02375. No se detallan en la información disponible el número de tokens de audio, la composición del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. La model card original advierte explícitamente sobre los usos para los que el modelo está y no está pensado, pero ese contenido no se reproduce aquí.

La innovación técnica de esta publicación concreta es la exportación al formato sherpa-onnx con cuantización int8, que reduce el tamaño del repositorio a 0,4 GB y permite inferencia offline en entornos con recursos limitados, como la aplicación de teclado WM Keyboard.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio en formato de onda cruda.
- Salida CTC, adecuada para decodificación con algoritmos CTC estándar en sherpa-onnx.
- Inferencia offline: el formato ONNX cuantizado a int8 permite ejecución local sin conexión.
- Integración con sherpa-onnx como librería de despliegue.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio más allá del ASR ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción offline en teclados móviles: el modelo se integra en WM Keyboard (función Offline Omnilingual) para dictado por voz sin enviar audio a servidores externos, gracias a su formato ONNX int8 y su tamaño reducido.
- Dictado en aplicaciones de escritorio: mediante sherpa-onnx se puede incorporar ASR local en herramientas de productividad que requieran privacidad del audio.
- Subtitulado en tiempo real en dispositivos de borde: el tamaño de 300M parámetros y la cuantización int8 permiten ejecución en CPU de dispositivos con recursos moderados.
- Transcripción de reuniones y notas de voz: procesamiento local de grabaciones para generar texto sin depender de servicios en la nube.
- Sistemas de accesibilidad: entrada por voz para usuarios con dificultades motoras en aplicaciones que usen sherpa-onnx como motor de reconocimiento.
- Investigación en ASR de bajo recurso: el modelo base procede de waxal-benchmarking y el paper asociado puede servir como referencia para experimentos de reconocimiento en lenguas con pocos datos, aunque esta exportación concreta no documenta los idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de 300M parámetros cuantizado a int8, el peso de los parámetros ronda los 0,3 GB, pero no se especifica el consumo real de memoria en ejecución.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato sherpa-onnx está orientado a inferencia en CPU y dispositivos de borde, pero no se detallan requisitos.
- Opciones de despliegue: sherpa-onnx (formato nativo de esta exportación); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo ASR CTC en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card original advierte explícitamente sobre los usos para los que el modelo está y no está pensado; esa información no se detalla en la documentación de esta exportación.
- No se documentan los idiomas soportados, lo que impide garantizar su cobertura para una lengua concreta.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, sin datos de tasas de error publicadas en esta ficha.
- Sesgos conocidos: no disponibles.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base y del paper asociado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso en producción ni validación comunitaria.
- La cuantización int8 puede degradar la precisión respecto al modelo base en fp32 o fp16; no se han publicado métricas comparativas.
- Es una exportación de despliegue, no un modelo entrenado por el autor de la publicación; los fallos de calidad deben atribuirse al modelo base o al proceso de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-dag-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-dag
- Paper: https://arxiv.org/abs/2606.02375
