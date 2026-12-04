# wasi-master/omniasr-ctc-300m-waxal-dga-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-dga-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) `waxal-benchmarking/omniasr-ctc-300m-waxal-dga`, publicada por el usuario wasi-master. El modelo original, entrenado por waxal-benchmarking, es un sistema CTC de aproximadamente 300 millones de parámetros orientado a lenguas africanas de bajos recursos, en este caso el daga (dga). Esta versión concreta no reentrena ni modifica los pesos: los exporta al formato que espera sherpa-onnx (forma de onda cruda como entrada, logits CTC como salida) y los cuantiza a int8.

La relevancia de esta ficha es acotada pero clara: permite ejecutar un modelo ASR de 300M en entornos sin GPU y con recursos limitados mediante sherpa-onnx, dentro del proyecto "WM Keyboard's Offline Omnilingual". El repositorio ocupa 0,4 GB y está publicado bajo licencia CC-BY-4.0, lo que facilita su integración en aplicaciones de dictado o teclados sin conexión.

No se dispone de información sobre la composición exacta del dataset de entrenamiento, los idiomas adicionales cubiertos ni métricas de error en esta versión cuantizada; la model card remite al paper y a la ficha del modelo base para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (Omnilingual ASR), exportado a ONNX |
| Parametros totales | aproximadamente 300M (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | daga (dga); no disponible el resto |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla con cabecera CTC y aproximadamente 300 millones de parámetros, enmarcado en la familia Omnilingual ASR. La exportación a sherpa-onnx mantiene el flujo típico de estos modelos: recibe la forma de onda cruda como entrada y devuelve logits CTC, que se decodifican sin necesidad de un módulo de atención autoregresiva ni de un decodificador externo. Esta estructura simplifica el despliegue y reduce la latencia frente a arquitecturas encoder-decoder.

Todo el entrenamiento corresponde a waxal-benchmarking, que documenta el proceso en el paper arXiv:2606.02375 y en la ficha del modelo base. Esta publicación de wasi-master no aporta información adicional sobre tokens de entrenamiento, composición del corpus, técnicas de alineación ni ajuste fino. La única transformación aplicada es la exportación a ONNX y la cuantización a int8.

## Capacidades

- Reconocimiento automático del habla en daga (dga) a partir de audio en forma de onda.
- Decodificación CTC no autoregresiva, adecuada para transcripción en streaming o por segmentos.
- Inferencia en CPU mediante sherpa-onnx, sin dependencia de GPU.
- Integración en aplicaciones offline: el modelo está pensado para el teclado "WM Keyboard's Offline Omnilingual".
- Modelo cuantizado a int8, lo que reduce el tamaño en disco (repositorio de 0,4 GB) y el consumo de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado por voz en el teclado WM Keyboard: el modelo transcribe audio del micrófono directamente en el dispositivo, sin enviar datos a la nube, gracias a su formato ONNX y a la inferencia en CPU de sherpa-onnx.
- Transcripción offline en dispositivos de gama baja: al ocupar 0,4 GB y ejecutarse en CPU, puede desplegarse en portátiles, Raspberry Pi o móviles con recursos limitados.
- Subtitulado local de grabaciones en daga: se puede procesar un fichero de audio por segmentos y generar texto con un pipeline sencillo basado en sherpa-onnx.
- Investigación lingüística sobre lenguas africanas: sirve como línea base reproducible para comparar tasas de error en daga frente a otros sistemas ASR.
- Prototipos de asistentes de voz multilingües: combinado con un modelo de traducción o de lenguaje, permite construir un pipeline de voz a texto y traducción para comunidades hablantes de daga.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones para indexarlas y permitir búsqueda por texto sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la versión ONNX int8; el modelo está pensado para ejecutarse en CPU. Como referencia, los pesos int8 de un modelo de 300M ocupan del orden de 300 MB, más overhead de activaciones.
- GPU recomendadas: no son necesarias; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de memoria libre si se usa ONNX Runtime con aceleración.
- Despliegue: sherpa-onnx (biblioteca nativa del modelo), ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo ASR CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-dga-sherpa-onnx | ~300M | no disponible | CC-BY-4.0 | ONNX int8 | Especializado en daga, offline |
| whisper-small | 244M | 30 s de audio | MIT | safetensors, GGUF, ONNX | Multilingüe, mayor cobertura de idiomas |
| whisper-base | 74M | 30 s de audio | MIT | safetensors, GGUF, ONNX | Más ligero, menor precisión en lenguas de bajos recursos |
| wav2vec2-base | 95M | no disponible | MIT/Apache-2.0 según variante | safetensors | Requiere ajuste fino para ASR |

La comparación con Whisper es la más directa por tamaño y disponibilidad, aunque Whisper no está especializado en daga y su cobertura de esa lengua es limitada. No se dispone de métricas comparativas publicadas para esta exportación concreta.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para daga; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No hay métricas de WER/CER publicadas para esta versión cuantizada a int8; la cuantización puede degradar ligeramente la precisión respecto al modelo base en fp32.
- Al ser un modelo CTC sin módulo de lenguaje, puede producir transcripciones con errores en palabras poco frecuentes o con ruido de fondo.
- Riesgo de sesgo hacia el dominio y la variedad dialectal presentes en los datos de entrenamiento de waxal-benchmarking, no documentados en esta ficha.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original y respetar los términos de la licencia.
- No se documentan limitaciones de longitud de audio ni de contexto; conviene validar el comportamiento con segmentos largos antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-dga-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-dga
- Paper: https://arxiv.org/abs/2606.02375
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
