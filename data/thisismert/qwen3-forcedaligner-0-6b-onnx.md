# thisismert/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Qwen3-ForcedAligner 0.6B es un modelo de alineamiento forzado (forced alignment) desarrollado originalmente por el equipo Qwen de Alibaba. Su funcion no es transcribir audio, sino recibir un audio y su transcripcion ya conocida y devolver las marcas temporales de inicio y fin de cada palabra. Esto lo hace especialmente util para generar subtitulos palabra a palabra, sincronizar karaoke, o indexar transcripciones en un reproductor.

La version aqui descrita es una exportacion ONNX cuantizada, publicada por el usuario thisismert, que reduce el peso del modelo de aproximadamente 1.048 MB a 582 MB manteniendo la tabla de embeddings de tokens en 8 bits con una escala por fila. El resultado se ejecuta en el navegador mediante Transformers.js v4, sin necesidad de backend, lo que habilita casos de uso de privacidad y despliegue estatico.

El modelo base tiene 0,6 mil millones de parametros y esta bajo licencia Apache 2.0. La relevancia actual radica en que permite alineamiento de palabras de alta calidad en cliente, con una ventana de audio limitada por el propio modelo (no especificada en la informacion disponible) y soporte multilingue observado en pruebas con frances, aleman, espanol, italiano, portugues y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Qwen3-ASR), exportado a ONNX |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (4 bits) con embeddings de tokens en 8 bits (escala por fila) |
| Idiomas soportados | no disponible oficialmente; probado en frances, aleman, espanol, italiano, portugues y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ForcedAligner-0.6B emplea una arquitectura transformer orientada a alineamiento forzado sobre representaciones de audio. La entrada de audio se procesa como caracteristicas Whisper de 128 bins, recortadas a los frames propios del audio. El prompt de entrada sigue el esquema de Qwen: token de inicio de audio, un token de relleno por cada token de audio, token de fin de audio, y a continuacion cada palabra seguida de dos etiquetas think que actuan como marcadores de inicio y fin.

La innovacion principal de esta version ONNX es la compresion de la tabla de embeddings de tokens (152.064 x 1.024), que en la exportacion original ocupaba 623 MB de los 1.048 MB totales en float32. Aqui se almacena como enteros de 8 bits con una escala por fila y se desquantiza inmediatamente despues del lookup mediante operadores ONNX estandar (Gather, Cast, Mul). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Alineamiento forzado de palabras: devuelve inicio y fin de cada palabra de una transcripcion sobre su audio correspondiente.
- Generacion de marcas temporales a nivel de palabra, con resolucion de 80 ms por token de timestamp.
- Procesamiento de audio en formato de caracteristicas Whisper de 128 bins.
- Ejecucion en navegador mediante Transformers.js v4, sin backend.
- Soporte multilingue observado en pruebas con seis idiomas (frances, aleman, espanol, italiano, portugues y ruso).
- No realiza transcripcion automatica: requiere la transcripcion como entrada.
- No se documenta soporte de tool calling, agentes ni vision.

## Casos de uso

- Subtitulos palabra a palabra en el navegador: el modelo recibe el audio y la transcripcion y devuelve los tiempos de cada palabra, permitiendo resaltar la palabra activa en un reproductor sin enviar datos a un servidor.
- Karaoke y sincronizacion de letras: al conocer inicio y fin de cada palabra, se puede animar el texto al ritmo exacto de la cancion o del discurso.
- Indexacion de transcripciones: con marcas temporales por palabra se puede construir un indice de busqueda que salte al instante exacto de una palabra en un audio largo.
- Edicion de video asistida: los editores pueden cortar o ajustar clips basandose en los tiempos de palabra para alinear cortes con el habla.
- Accesibilidad: generacion de subtitulos sincronizados en tiempo real en aplicaciones web para personas con discapacidad auditiva, con procesamiento local.
- Analisis linguistico: estudio de ritmo, pausas y duracion de palabras en corpus orales multilingues, con marcas temporales precisas a 80 ms.
- Verificacion de transcripciones: detectar desalineaciones entre la transcripcion y el audio para control de calidad en pipelines de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una prueba de equivalencia: sobre 16 grabaciones en frances, aleman, espanol, italiano, portugues y ruso (634 palabras), los 1.268 inicios y fines de palabra coincidieron identicamente con los del archivo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB para el archivo ONNX q4; en la practica, la inferencia en navegador depende de la memoria del dispositivo.
- GPU recomendadas: no se especifican; al ser un modelo pequeno, cabe en GPUs de consumo y en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso CPU, dado el tamano reducido.
- Opciones de despliegue: Transformers.js v4 en navegador (dtype "q4"); ONNX Runtime en servidor; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thisismert/Qwen3-ForcedAligner-0.6B-ONNX | 0,6B | no disponible | ONNX q4 | Apache 2.0 | Hugging Face |
| valoomba/Qwen3-ForcedAligner-0.6B-ONNX | 0,6B | no disponible | ONNX (embedding float32) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B | 0,6B | no disponible | pesos originales | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere la transcripcion como entrada; no transcribe audio por si mismo.
- La resolucion temporal es de 80 ms por token de timestamp, lo que limita la precision en palabras muy cortas o solapadas.
- No se dispone de informacion oficial sobre los idiomas soportados; las pruebas solo cubren seis idiomas.
- Riesgo de alucinacion o desalineacion si la transcripcion no coincide con el audio (palabras omitidas, anadidas o mal escritas).
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio.
- El modelo es una exportacion de terceros; la calidad depende del proceso de cuantizacion y del export original.
- No se documentan limitaciones de longitud de audio; conviene validar en produccion con audios largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thisismert/Qwen3-ForcedAligner-0.6B-ONNX
- Export ONNX de referencia: https://huggingface.co/valoomba/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
