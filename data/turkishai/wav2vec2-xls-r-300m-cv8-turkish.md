# turkishai/wav2vec2-xls-r-300m-cv8-turkish

## Resumen

`wav2vec2-xls-r-300m-cv8-turkish` es un modelo de reconocimiento automático del habla (ASR) para turco, publicado por el usuario turkishai como réplica de los pesos de `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish`. Se trata de un fine-tuning de `facebook/wav2vec2-xls-r-300m`, el modelo multilingüe auto-supervisado de 300 millones de parámetros de Meta, adaptado exclusivamente a turco mediante Common Voice 8.0.

El modelo resuelve la transcripción de audio en turco a texto y es relevante porque XLS-R es una de las bases de referencia para ASR de baja latencia y entrenamiento reducido: parte de representaciones aprendidas sobre decenas de miles de horas multilingües y solo necesita ajuste supervisado con datos etiquetados. La arquitectura es un transformer convolucional-frontend con codificador de atención (wav2vec2), el repositorio ocupa 1,8 GB y la licencia Apache 2.0 permite uso comercial.

Esta ficha describe la copia de turkishai, que conserva los pesos del modelo original y añade material divulgativo y pruebas de evaluación. Los resultados de benchmarks declarados corresponden al modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer con extractor convolucional y encodificador de atencion) |
| Parametros totales | 300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal definida por el audio de entrada; la evaluacion usa chunk_length_s 5.0) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (el repo pesa 1,8 GB); no se indica conversión a GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un encoder de 300 millones de parámetros con extractor de características convolucional y 24 capas transformer de atención completa sobre representaciones continuas de audio. El fine-tuning se realizó sobre el conjunto Common Voice 8.0 en turco, usando todos los splits `validated` salvo el de test, y con el repositorio `mpoyraz/wav2vec2-turkish` para el preprocesado y la carga de datos. Los hiperparámetros declarados incluyen learning rate 2,5e-4, 20 épocas, 500 pasos de warmup, extractor congelado, `mask_time_prob` y `mask_feature_prob` de 0,1, dropouts entre 0,05 y 0,1, batch de 8 por dispositivo y 8 pasos de acumulación de gradiente.

No se documenta uso de RLHF ni DPO, propio de un modelo de ASR. Se acompaña de un modelo de lenguaje n-gram entrenado sobre artículos de Wikipedia en turco con KenLM (repositorio `ngram-lm-wiki`) y convertido a formato binario, empleado para el rescoring de transcripciones en la evaluación. No se publican detalles sobre número de horas de audio de entrenamiento, composición de la partición final ni innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla en turco: transcripción de audio a texto con salida de cadena de caracteres.
- Evaluación con decodificación greedy o beam con modelo de lenguaje n-gram (KenLM) como apoyo.
- Procesamiento de grabaciones largas mediante segmentación en fragmentos (`chunk_length_s 5.0`, `stride_length_s 1.0` en el script de evaluación).
- No se documenta soporte de tool calling, agentes, capacidades multimodales de visión, audio generativo ni modo de razonamiento.
- No se documenta proceso de normalización de texto ni manejo específico de puntuación; la evaluación requiere el paquete `unicode_tr` para procesamiento de turco.

## Casos de uso

- Transcripción de locuciones y podcasts en turco: el modelo está entrenado sobre habla de Common Voice con buena cobertura de registros coloquiales; el WER de 10,61% en el test oficial es adecuado para transcripción de catálogo interno y subtitulado.
- Subtitulado automático en plataformas de vídeo turcas: el modelo procesa fragmentos de audio de pocos segundos en streaming mediante la segmentación por chunks, lo que permite emitir subtítulos casi en tiempo real en GPU consumer.
- Atención al cliente por voz en centros de llamadas: la transcripción de audio de las llamadas permite alimentar un sistema de análisis de sentimiento o búsqueda sobre la transcripción; el tamaño de 300M es viable en servidores modestos.
- Anotación de corpus para entrenamiento de modelos propios: usar el ASR para preetiquetar audio turco no etiquetado y revisar manualmente, aprovechando el CER de 2,67% que indica alta precisión a nivel de carácter.
- Verificación de pronunciación y análisis fonético: los logits por carácter del decoder permiten comparar transcripciones esperadas frente a obtenidas para detectar errores sistemáticos.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la baja latencia de un modelo de 300M permite transcripción en tiempo real en entornos de escritorio con GPU integrada o CPU con optimaciones de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | WER | CER |
|---|---|---|
| Common Voice 8 TR, split test | 10,61 | 2,67 |
| Robust Speech Event, dev data | 36,46 | 12,38 |
| Robust Speech Event, test data | 40,91 | no disponible |

El salto de error entre Common Voice y Robust Speech Event refleja la diferencia de dominio: el segundo incluye condiciones de ruido y grabaciones más heterogéneas. Todos los números son los declarados por el autor sin verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB para los 300M de parámetros más el estado de activación; el repositorio pesa 1,8 GB por incluir pesos y ficheros auxiliares.
- VRAM estimada en FP16 o bfloat16: aproximadamente 600-800 MB, viable en cualquier GPU consumer con al menos 2 GB libres.
- GPU recomendadas: RTX 3060, RTX 4090, A100, H100; también funciona en CPU con `transformers` y ONNX o `int8` para streaming.
- Cabe en GPU consumer: sí, en tarjetas desde una GTX 1650 o iGPU con aceleración; no se publican cifras de throughput.
- Opciones de despliegue: `transformers` (framework original), posible conversión a ONNX y `torchscript`; no se documenta GGUF, llama.cpp, vLLM ni Ollama por ser un modelo de audio.
- Latencia y throughput: no disponibles en la información proporcionada; depende del hardware y del tamaño de chunk (la evaluación usa 5 segundos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| wav2vec2-xls-r-300m-cv8-turkish (este) | 300M | no disponible | Apache 2.0 | Hugging Face |
| mpoyraz/wav2vec2-xls-r-300m-cv8-turkish | 300M | no disponible | Apache 2.0 | Hugging Face (origen de estos pesos) |
| facebook/wav2vec2-xls-r-300m | 300M | no disponible | Apache 2.0 | Hugging Face (modelo base multilingüe) |
| Whisper large-v3 (OpenAI) | 1,55B | no disponible | MIT | Hugging Face |

No hay resultados de benchmarks comparativos directos en la información disponible para el resto de modelos.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente a turco; no transcribe otros idiomas.
- Los resultados en condiciones ruidosas (Robust Speech Event, WER 40,91%) indican degradación notable fuera del dominio de Common Voice.
- Los números declarados son del autor y no han sido verificados por un tercero.
- No se documenta la cantidad de horas de audio usadas en entrenamiento ni la composición exacta de las particiones, lo que limita la reproducibilidad.
- No se especifican sesgos demográficos ni acento; el modelo puede tener peor rendimiento con dialectos turcos regionales o hablantes no nativos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de Common Voice 8.0 para el uso de los datos originales de entrenamiento, aunque la licencia del modelo no impone restricciones adicionales.
- La copia de turkishai no autoriza a atribuir a la autora del modelo original responsabilidad por la presentación divulgativa; el autor original es mpoyraz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/wav2vec2-xls-r-300m-cv8-turkish
- Modelo fuente: https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv8-turkish
- Repositorio del código de entrenamiento y evaluación: https://github.com/mpoyraz/wav2vec2-turkish
- Repositorio del modelo de lenguaje: https://github.com/mpoyraz/ngram-lm-wiki
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset Common Voice 8: https://huggingface.co/datasets/mozilla-foundation/common_voice_8_0
- Paquete de procesamiento de texto turco: https://pypi.org/project/unicode_tr/
- Tarjeta divulgativa: https://turkishai-blog.static.hf.space/kartlar/wav2vec2-xls-r-300m-cv8-turkish.html
- Artículo asociado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
