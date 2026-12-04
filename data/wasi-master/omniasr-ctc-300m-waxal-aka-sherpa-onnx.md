# wasi-master/omniasr-ctc-300m-waxal-aka-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-aka-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla `waxal-benchmarking/omniasr-ctc-300m-waxal-aka`, adaptada al formato que consume la librería sherpa-onnx. El autor de la conversión es wasi-master, mientras que el entrenamiento original corresponde a waxal-benchmarking. El resultado es un paquete de 0,4 GB que recibe forma de onda de audio en bruto y devuelve logits CTC, cuantizado a int8 para su uso en la función Offline Omnilingual del teclado WM Keyboard.

El modelo pertenece a la familia Omnilingual ASR y emplea una arquitectura CTC de aproximadamente 300 millones de parámetros, lo que lo sitúa en la gama ligera-media para tareas de transcripción. Su interés práctico radica en que permite ejecutar reconocimiento de voz completamente offline en dispositivos de consumo, sin depender de servicios en la nube, gracias a la combinación de cuantización int8 y al runtime de sherpa-onnx.

La ficha original advierte de que el modelo tiene un alcance delimitado y remite a la model card del modelo base para conocer sus usos previstos y sus restricciones. La licencia es CC-BY-4.0, lo que facilita la reutilización con atribución. No se han publicado resultados de benchmarks ni detalles de composición del dataset en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (familia Omnilingual ASR) |
| Parametros totales | aproximadamente 300 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (exportación cuantizada para sherpa-onnx) |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Omnilingual ASR en su variante CTC: la entrada es la forma de onda de audio en bruto y la salida son logits CTC, sin necesidad de un extractor de características externo. Esta elección simplifica el pipeline de inferencia y encaja con el exportador de sherpa-onnx, que espera exactamente ese contrato de entrada y salida. El tamaño de 300 millones de parámetros lo mantiene manejable en CPU y en GPU de gama media tras la cuantización.

El entrenamiento original fue realizado íntegramente por waxal-benchmarking y se documenta en el paper arXiv:2606.02375. La información disponible no detalla el número de tokens de audio, la composición del corpus, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO, algo poco habitual en modelos CTC de ASR. La conversión publicada por wasi-master se limita a la exportación y cuantización int8, fijada al commit `a7d08b21580ec955ca99c6f989da4924094e3e04` del modelo base.

## Capacidades

- Reconocimiento automático del habla en modo offline: transcripción de audio a texto con salida CTC.
- Entrada de forma de onda en bruto, sin necesidad de preprocesado de features tipo mel.
- Ejecución mediante sherpa-onnx, lo que permite despliegue en dispositivos sin conexión.
- Cuantización int8 orientada a reducir huella de memoria y latencia en hardware modesto.
- Integración prevista en la función Offline Omnilingual del teclado WM Keyboard.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplica a un modelo CTC de ASR.

## Casos de uso

- Dictado por voz en el teclado WM Keyboard: el modelo se integra como motor Offline Omnilingual para transcribir la voz del usuario sin enviar audio a servidores externos, lo que preserva la privacidad y elimina la dependencia de red.
- Transcripción de reuniones en local: al ejecutarse con sherpa-onnx sobre CPU, puede procesar grabaciones en un portátil sin GPU dedicada, generando actas o subtítulos posteriores.
- Subtitulado de vídeo offline: la salida CTC permite alinear texto con audio en herramientas de edición que no requieren conexión, útil en entornos con restricciones de red.
- Asistentes de voz embebidos: en dispositivos tipo Raspberry Pi o mini-PC, la cuantización int8 y el runtime ligero permiten construir interfaces de voz siempre disponibles.
- Accesibilidad para personas con movilidad reducida: control de aplicaciones por voz en local, con latencia baja y sin coste por petición.
- Procesamiento por lotes de archivos de audio: pipelines que transcriben grandes volúmenes de grabaciones en servidores sin GPU, aprovechando el formato ONNX y la ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,4 GB, por lo que la inferencia en int8 requiere del orden de 0,5 GB de memoria, aunque la cifra exacta no está confirmada en la documentación.
- GPU recomendadas: no disponibles; por tamaño, cabría esperar funcionamiento en RTX 3060, RTX 4090, A100 o H100, pero no hay datos publicados.
- GPU de consumo: sí, previsiblemente en cualquier GPU con más de 1 GB de memoria libre; también en CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal), con posibilidad de usar ONNX Runtime subyacente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-aka-sherpa-onnx | ~300M | no disponible | cc-by-4.0 | sherpa-onnx / ONNX | Cuantizado int8, offline |
| whisper-small | 244M | 30 s de audio | MIT | múltiples (PyTorch, ONNX, whisper.cpp) | Referencia ASR multilingüe |
| whisper-base | 74M | 30 s de audio | MIT | múltiples | Versión más ligera |
| wav2vec2-base | 95M | no aplica (frames) | MIT/Apache | PyTorch, ONNX | CTC clásico, requiere extractor de features |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad de runtime.

## Limitaciones y advertencias

- La model card original advierte de que el modelo tiene un alcance delimitado; conviene consultar la card del modelo base antes de usarlo en producción.
- No se documentan los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar autoría y conservar el aviso de licencia.
- Al ser una exportación de terceros, la responsabilidad sobre el entrenamiento y sus limitaciones recae en waxal-benchmarking, no en wasi-master.
- El formato ONNX para sherpa-onnx limita su uso a ese ecosistema; no es directamente cargable en frameworks como PyTorch o Transformers sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-aka-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-aka
- Paper: https://arxiv.org/abs/2606.02375
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
