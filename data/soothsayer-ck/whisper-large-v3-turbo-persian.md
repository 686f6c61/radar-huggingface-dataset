# Soothsayer-CK/whisper-large-v3-turbo-persian

## Resumen

Soothsayer-CK/whisper-large-v3-turbo-persian es una redistribución en formatos ONNX y GGML del modelo de reconocimiento automático del habla (ASR) givia/whisper-large-v3-turbo-persian, orientado a transcripción de audio en persa. No es un modelo entrenado desde cero por Soothsayer-CK: el autor declara explícitamente que el trabajo original corresponde a givia y que esta copia se mantiene únicamente para su consumo desde el proyecto Soothsayer Saga.

La relevancia práctica de este repositorio está en el empaquetado: ofrece un binario GGML de 1,62 GB listo para motores basados en ggml/whisper.cpp y una exportación ONNX cuantizada a int8 (7 bits por canal, con algunas capas en float16) pensada para CPU sin AVX2, con el preprocesado de audio integrado para aceptar directamente audio a 16 kHz. El repo ocupa 2,8 GB en total e incluye sumas de verificación SHA256.

Al ser una derivación de Whisper large-v3 turbo, hereda la arquitectura encoder-decoder transformer del modelo original, aunque la model card de esta copia no documenta parámetros, contexto ni datos de entrenamiento. La licencia es CC-BY-4.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3 turbo, según el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGML (binario de 1,62 GB); ONNX int8 con redondeo a 7 bits por canal y algunas capas en float16 |
| Idiomas soportados | Persa (según la model card); no se detalla lista completa |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (`ggml-whisper-large-v3-turbo-persian-givia.bin`), ONNX (`encoder.int8.onnx`, `decoder.int8.onnx` con ficheros `.data` asociados) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3 turbo en su variante ajustada al persa por givia. Whisper emplea una arquitectura encoder-decoder de tipo transformer con entrada de audio log-mel y decodificación autoregresiva de tokens de texto; la variante turbo de large-v3 reduce el número de capas del decoder respecto a large-v3 estándar. La model card de esta copia no aporta detalles sobre el número de parámetros, la composición del dataset de ajuste ni si hubo etapas de RLHF o DPO.

La contribución técnica de este repositorio es la conversión y cuantización: el fichero GGML es el de givia renombrado, y la versión ONNX se exportó desde el mismo modelo con los pesos redondeados a 7 bits por canal (algunas capas conservadas en float16) y con la preparación de audio incorporada, de modo que la entrada es audio a 16 kHz. El decoder ONNX ocupa 0,6 MB más 0,29 GB de datos, y el encoder 1,9 MB más 0,87 GB de datos. Se incluye un fichero `SHA256SUMS` con las sumas de verificación de cada fichero.

## Capacidades

- Reconocimiento automático del habla en persa para grabaciones de audio.
- Entrada de audio a 16 kHz con preprocesado integrado en la exportación ONNX.
- Ejecución en CPU sin AVX2 gracias a la cuantización int8/7 bits de la versión ONNX.
- Ejecución mediante motores compatibles con GGML (whisper.cpp y similares) usando el binario de 1,62 GB.
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte multilingüe más allá del persa indicado en la model card.

## Casos de uso

- Transcripción de grabaciones en persa en entornos sin GPU: la exportación ONNX int8 está pensada para CPU sin AVX2, por lo que puede desplegarse en servidores modestos o equipos de escritorio para procesar ficheros de audio por lotes.
- Integración en pipelines de whisper.cpp: el binario GGML de 1,62 GB permite usar motores ggml ya existentes para transcripción local sin depender de frameworks de Python.
- Archivado y búsqueda de audio histórico en persa: transcripción de grabaciones para indexar contenido y hacerlo recuperable por texto.
- Subtitulado de vídeo en persa: generación de transcripciones con marcas temporales si el motor empleado las soporta, a partir de audio extraído a 16 kHz.
- Procesamiento por lotes en servidores de bajo coste: la cuantización int8 reduce el consumo de memoria y permite ejecutar varias instancias en CPU.
- Uso dentro del proyecto Soothsayer Saga: el repositorio existe para que ese proyecto descargue el modelo desde una ubicación fija con sumas de verificación comprobables.
- Prototipado de asistentes de voz en persa: integración del encoder/decoder ONNX en aplicaciones locales que necesiten transcripción sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el binario GGML ocupa 1,62 GB en disco; la exportación ONNX suma aproximadamente 1,16 GB de datos (encoder 0,87 GB, decoder 0,29 GB). La memoria en ejecución será del orden de esos tamaños más overhead del runtime, aunque no se publican cifras medidas.
- GPU recomendadas: no disponible; el empaquetado está orientado a CPU (ONNX sin AVX2) y a motores GGML.
- Cabe en GPU de consumo: no disponible; no se documenta requisito de VRAM para GPU.
- Opciones de despliegue: whisper.cpp u otros motores GGML para el binario `.bin`; ONNX Runtime para los ficheros `encoder.int8.onnx` y `decoder.int8.onnx`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Soothsayer-CK/whisper-large-v3-turbo-persian | no disponible | no disponible | Persa | CC-BY-4.0 | GGML, ONNX |
| givia/whisper-large-v3-turbo-persian (modelo base) | no disponible | no disponible | Persa | CC-BY-4.0 | no disponible |
| Whisper large-v3 turbo original (OpenAI) | no disponible en la informacion | no disponible | Multilingüe | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a señalar que este repositorio es una recopia cuantizada del modelo de givia; no se dispone de datos de rendimiento ni de especificaciones numéricas para comparar con alternativas.

## Limitaciones y advertencias

- Es una copia no oficial: la model card indica que givia no respalda esta redistribución, por lo que las actualizaciones del modelo base no se reflejan automáticamente.
- La cuantización a 7 bits por canal en ONNX puede degradar la precisión de transcripción respecto al modelo original; no se publican métricas de esa pérdida.
- Solo se documenta persa; no hay lista de idiomas ni evaluación multilingüe.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio ruidoso o con acentos.
- La licencia CC-BY-4.0 exige atribución; al ser una obra derivada, conviene conservar la atribución a givia y el aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No hay información sobre el proceso de entrenamiento ni sobre el dataset, lo que dificulta evaluar riesgos de sesgo lingüístico.

## Enlaces

- https://huggingface.co/Soothsayer-CK/whisper-large-v3-turbo-persian
- https://huggingface.co/givia/whisper-large-v3-turbo-persian
