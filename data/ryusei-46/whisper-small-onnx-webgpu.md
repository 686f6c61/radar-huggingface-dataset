# ryusei-46/whisper-small-ONNX-WebGPU

## Resumen

whisper-small-ONNX-WebGPU es una copia sin modificaciones de los pesos ONNX del modelo de reconocimiento automatico del habla Whisper small de OpenAI, preparados para su uso con transformers.js en el navegador. El autor, ryusei-46, lo publica como fuente de descarga fijada (pinned) para la funcion de transcripcion de una herramienta web de doblaje de video (Media Tools). No se trata de un modelo nuevo ni de un fine-tuning: los pesos, tokenizador y configuracion son identicos byte a byte a los de onnx-community/whisper-small en el commit 36050c46d777d46dc4b5f43f6d90574fc38f8732.

El interes practico del repositorio es la combinacion concreta de precisiones que incluye: encoder en fp32 y decoder fusionado cuantizado a q4, lo que reduce el peso del decoder a unos 233 MB mientras mantiene el encoder a plena precision. Esto permite ejecutar ASR en el navegador mediante WebGPU con transformers.js, sin backend de servidor. El repo ocupa 0,6 GB en total y solo contiene las precisiones fp32 (encoder) y q4 (decoder), no las variantes fp16 o q8 del repositorio original.

Whisper small es un transformer encoder-decoder de 244 millones de parametros entrenado por OpenAI para transcripcion y traduccion de voz, con una ventana de audio de 30 segundos procesada en un unico paso. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (Whisper small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por inferencia |
| Tipos de cuantizacion | Encoder fp32; decoder fusionado q4 (INT4) |
| Idiomas soportados | Multilingue (Whisper small); lista concreta no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small de OpenAI: un transformer encoder-decoder con atencion estandar, preprocesado de audio a espectrograma mel de 80 canales y ventana fija de 30 segundos. El encoder procesa el espectrograma y el decoder genera tokens de texto de forma autorregresiva. El modelo incluye tokens especiales para deteccion de idioma, transcripcion, traduccion y marcas de tiempo.

Este repositorio no aporta entrenamiento propio: es una conversion a ONNX realizada por onnx-community a partir de openai/whisper-small, de la que ryusei-46 copia unicamente el encoder fp32, el decoder fusionado q4 y los ficheros de configuracion y tokenizador. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF) corresponden al modelo original de OpenAI y no se detallan en la informacion proporcionada. La innovacion tecnica relevante aqui es el empaquetado para transformers.js con WebGPU: el decoder fusionado combina los pasos de decodificacion con y sin cache en un solo grafo ONNX, y la cuantizacion q4 del decoder reduce el coste de memoria en el navegador.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) sobre audio mono a 16 kHz.
- Traduccion de voz a texto en ingles (task "translate").
- Marcas de tiempo a nivel de segmento mediante return_timestamps.
- Deteccion de idioma disponible en el modelo, aunque en el ejemplo de uso el autor indica que sin pasar el parametro language se asume ingles.
- Ejecucion en navegador con transformers.js y WebGPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No tiene vision ni audio generativo; la entrada es audio y la salida es texto.

## Casos de uso

- Doblaje de video en el navegador: es el caso para el que se publico el repositorio; la transcripcion alimenta el pipeline de doblaje de Media Tools sin enviar el audio a un servidor.
- Subtitulado automatico de contenido audiovisual: con return_timestamps se obtienen segmentos con marcas temporales que se pueden exportar a SRT o WebVTT.
- Herramientas de accesibilidad web: transcripcion en vivo de audio para personas con discapacidad auditiva, ejecutada en el cliente y sin coste de backend.
- Notas de reunion en aplicaciones web: transcripcion de grabaciones cortas (hasta 30 segundos por pasada) en una app de productividad que ya use JavaScript.
- Prototipado rapido de ASR: validar un flujo de reconocimiento de voz en una demo web antes de invertir en infraestructura GPU de servidor.
- Transcripcion de podcasts o entrevistas por fragmentos: dividir el audio en ventanas de 30 segundos y procesarlas secuencialmente en el navegador o en Node.js.
- Traduccion de voz a texto en ingles para contenido en otros idiomas, usando la tarea translate del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER, latencia ni throughput, y al ser una copia de pesos de whisper-small, el rendimiento de calidad coincide con el del modelo original, cuyos resultados no se detallan aqui.

## Requisitos de hardware

- VRAM estimada: el encoder fp32 ocupa unos 353 MB y el decoder q4 unos 233 MB; en total, menos de 1 GB de memoria para los pesos.
- En navegador, el consumo depende de la implementacion WebGPU y de la memoria de la GPU del dispositivo; no hay cifras publicadas.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas recientes o dedicadas de gama media); en servidor, GPU consumer como RTX 3060 o superiores son mas que suficientes por el tamano del modelo.
- Cabe en GPU consumer sin problema; tambien podria ejecutarse en CPU, aunque el repositorio esta pensado para WebGPU.
- Opciones de despliegue: transformers.js (principal), y al ser ONNX estandar, potencialmente ONNX Runtime; no se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ryusei-46/whisper-small-ONNX-WebGPU | 244 M | 30 s de audio | Apache 2.0 | ONNX (fp32 + q4) | Copia para transformers.js/WebGPU |
| onnx-community/whisper-small | 244 M | 30 s de audio | Apache 2.0 | ONNX (varias precisiones) | Repositorio original de la conversion |
| openai/whisper-small | 244 M | 30 s de audio | Apache 2.0 | PyTorch (safetensors/bin) | Modelo original de OpenAI |
| openai/whisper-base | 74 M | 30 s de audio | Apache 2.0 | PyTorch | Alternativa mas ligera y menos precisa |

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: es una copia de pesos; cualquier mejora o limitacion de calidad es la de whisper-small original.
- Solo incluye encoder fp32 y decoder q4; no hay variantes fp16 o q8 en este repositorio, lo que limita la eleccion de precision.
- La ventana de audio es de 30 segundos; audios mas largos requieren segmentacion manual.
- En el ejemplo de uso, si no se pasa language, el modelo asume ingles; la deteccion automatica de idioma no esta activada por defecto en ese flujo.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o musica.
- Sesgos de idioma y acento heredados del entrenamiento original de OpenAI; no se documentan evaluaciones por idioma en este repositorio.
- Depende de WebGPU en el navegador, lo que excluye navegadores o dispositivos sin soporte.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo original y de la conversion de onnx-community.
- El repositorio tiene muy pocas descargas y ningun like; no hay garantia de mantenimiento ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/whisper-small-ONNX-WebGPU
- Modelo original: https://huggingface.co/openai/whisper-small
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/whisper-small
- transformers.js: https://github.com/huggingface/transformers.js
- Herramienta del autor (doblaje de video): https://media.tools.ryusei.io/video/dubbing
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
