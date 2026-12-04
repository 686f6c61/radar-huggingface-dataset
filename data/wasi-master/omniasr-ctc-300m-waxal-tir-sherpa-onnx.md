# wasi-master/omniasr-ctc-300m-waxal-tir-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-tir-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-tir, adaptado al formato nativo de sherpa-onnx para su uso en aplicaciones de inferencia local sin dependencias de Python pesadas. El autor de la exportación es wasi-master, que lo prepara para el teclado offline "WM Keyboard's Offline Omnilingual". El modelo original fue entrenado por waxal-benchmarking y se describe en el paper arXiv 2606.02375.

Se trata de un modelo CTC de aproximadamente 300 millones de parámetros que recibe la forma de onda en bruto (raw waveform) como entrada y emite logits CTC como salida. La exportación se ha cuantizado a int8 para reducir el peso del repositorio (0,4 GB) y facilitar su despliegue en entornos con recursos limitados. La librería asociada es sherpa-onnx y la licencia es CC-BY-4.0.

La relevancia de esta ficha radica en que se trata de una variante de despliegue de un modelo ASR multilingüe, empaquetada para su integración en aplicaciones de teclado y dictado offline. No obstante, la información pública disponible es muy limitada: la model card original no detalla composición del dataset, idiomas exactos ni resultados de benchmarks, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre encoder tipo transformer; detalles exactos no disponibles |
| Parametros totales | Aproximadamente 300M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (cuantización aplicada en la exportación a ONNX) |
| Idiomas soportados | No disponible (el nombre "tir" sugiere tigriña, pero no se confirma en la información) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportado para sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo sigue un esquema CTC: la red recibe la señal de audio en forma de onda en bruto y produce directamente logits CTC, sin un decodificador autorregresivo separado. Esta arquitectura es habitual en ASR ligero porque permite decodificación no autoregresiva y facilita la exportación a ONNX y la ejecución en tiempo real. El tamaño de 300M parámetros lo sitúa en la gama media de los modelos ASR, adecuado para dispositivos de consumo.

Todos los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO, idiomas de entrenamiento) corresponden al modelo base waxal-benchmarking/omniasr-ctc-300m-waxal-tir y no se recogen en la información disponible. Esta exportación concreta no reentrena el modelo, sino que lo convierte al formato sherpa-onnx y lo cuantiza a int8. La model card remite al paper arXiv 2606.02375 para conocer el alcance y las limitaciones del modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de forma de onda en bruto.
- Decodificación CTC no autorregresiva, adecuada para transcripción en streaming o por lotes.
- Ejecución local mediante sherpa-onnx, sin necesidad de un stack de Python completo.
- Cuantización int8 para reducir requisitos de memoria y tamaño en disco.
- Capacidades multilingües: no confirmadas en la información disponible; el sufijo "tir" podría indicar tigriña, pero no se verifica.
- No se documentan tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.

## Casos de uso

- Dictado por voz en teclados móviles offline: el modelo está empaquetado específicamente para "WM Keyboard's Offline Omnilingual", por lo que su uso natural es la transcripción de voz a texto en el propio dispositivo sin conexión.
- Transcripción de reuniones y notas de voz en local: al ejecutarse con sherpa-onnx y pesos int8, puede integrarse en aplicaciones de escritorio que transcriben audio sin enviar datos a la nube.
- Subtitulado automático de vídeo en tiempo casi real: la decodificación CTC no autorregresiva permite procesar audio en streaming con baja latencia en CPU.
- Asistentes de voz embebidos: su tamaño de 300M parámetros y su formato ONNX lo hacen apto para dispositivos con recursos limitados donde no cabe un modelo ASR de mayor tamaño.
- Pipelines de accesibilidad: conversión de voz a texto para personas con dificultades motoras en aplicaciones de escritorio o móvil.
- Preprocesado de audio en sistemas de análisis: transcripción previa de grabaciones para su posterior indexación o búsqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a int8 y tener 300M parámetros, el peso de los pesos ronda los 0,3 GB; la memoria total dependerá del runtime y del tamaño de los buffers de audio.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060 o superiores, aunque no se documenta soporte GPU específico.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: sherpa-onnx (formato nativo de esta exportación); otros runtimes ONNX no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-tir-sherpa-onnx | ~300M | No disponible | CC-BY-4.0 | ONNX (int8) | Exportación para sherpa-onnx |
| waxal-benchmarking/omniasr-ctc-300m-waxal-tir | ~300M | No disponible | No disponible | No disponible | Modelo base original |
| Whisper small | ~244M | 30 s de audio | MIT | Safetensors, GGUF, ONNX | ASR multilingüe ampliamente documentado |
| Whisper base | ~74M | 30 s de audio | MIT | Safetensors, GGUF, ONNX | Versión más ligera de la familia Whisper |

La comparación con Whisper es orientativa por tamaño y tarea; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La información pública es muy escasa: no se detallan idiomas, dataset de entrenamiento ni métricas de error (WER).
- El sufijo "tir" sugiere un ámbito lingüístico concreto (posiblemente tigriña), pero no se confirma; el rendimiento fuera de ese ámbito es desconocido.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- La cuantización int8 puede degradar ligeramente la precisión respecto al modelo original en safetensors.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar la licencia del modelo base, que no se especifica en la información disponible.
- No se documentan sesgos conocidos; al no conocerse la composición del dataset, no es posible evaluarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-tir-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-tir
- Paper: https://arxiv.org/abs/2606.02375
