# Soothsayer-CK/parakeet-ultra

## Resumen

Parakeet Ultra es un modelo de reconocimiento automático del habla (ASR) desarrollado por Moondream y redistribuido por Soothsayer-CK en el repositorio `Soothsayer-CK/parakeet-ultra`. La model card del autor indica que cubre 25 idiomas europeos con una precisión superior a Parakeet v3. El modelo base es `moondream/parakeet-ultra` y esta copia existe para que el proyecto Soothsayer Saga pueda descargarlo desde este repositorio.

El repositorio redistribuye el modelo en dos formatos: un GGUF de 0,74 GB (`parakeet-ultra-Q8_0.gguf`, producido por handy-computer sin modificaciones) y una exportación ONNX para CPU sin AVX2, con pesos redondeados a 7 bits por canal (algunas capas en float de 16 bits) y el preprocesado de audio integrado para aceptar audio de 16 kHz. Los metadatos del Hub indican 627.265.543 parámetros y un tamaño total de repositorio de 1,7 GB.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de ASR multilingüe en formato ONNX/GGUF apta para despliegue en CPU; por otro, advierte de que se trata de una copia no oficial, por lo que la información técnica del modelo original (arquitectura, datos de entrenamiento, benchmarks) no está disponible en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 627.265.543 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; ONNX con pesos redondeados a 7 bits por canal y algunas capas en float de 16 bits |
| Idiomas soportados | 25 idiomas europeos (segun la model card; la lista concreta no esta disponible) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura interna del modelo (tipo de red, atencion, encoder/decoder/joiner). La presencia de ficheros `encoder.int8.onnx`, `decoder.onnx` y `joiner.onnx` es coherente con un diseno de tipo transducer (encoder-decoder con joiner), pero esto es una inferencia a partir de los nombres de fichero y no un dato confirmado en la informacion disponible.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones tecnicas. La unica informacion tecnica relevante es la del proceso de exportacion realizado por el redistribuidor: el ONNX se exporto desde el mismo modelo con pesos redondeados a 7 bits por canal, algunas capas en float de 16 bits y el preprocesado de audio integrado para aceptar audio de 16 kHz, con el objetivo de funcionar en CPU sin AVX2.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`).
- Cobertura de 25 idiomas europeos segun la model card del autor.
- Precisión declarada superior a Parakeet v3 (afirmacion del autor, sin cifras).
- Acepta audio de 16 kHz directamente en la exportacion ONNX, que incorpora el preprocesado de audio.
- Ejecucion en CPU sin AVX2 mediante la version ONNX cuantizada.
- No se indica soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte audio de 16 kHz en texto, y la exportacion ONNX con preprocesado integrado simplifica el pipeline al no requerir un front-end de audio adicional.
- Subtitulado y transcripcion de contenido audiovisual: al cubrir 25 idiomas europeos, puede emplearse para generar subtitulos en varios idiomas a partir de una misma pista de audio.
- Despliegue en servidores sin GPU: la version ONNX de 0,88 GB para el encoder y 47,2 MB para el decoder permite inferencia en CPU sin AVX2, adecuada para entornos con hardware antiguo o restringido.
- Integracion en aplicaciones de escritorio o locales: el GGUF Q8_0 de 0,74 GB es manejable en equipos con poca memoria y puede cargarse con runtimes compatibles con GGUF.
- Procesamiento por lotes de archivos de audio: la huella de memoria reducida (repo de 1,7 GB) facilita ejecutar transcripciones masivas en un solo nodo.
- Sistemas de accesibilidad: dictado por voz o transcripcion en tiempo real en aplicaciones asistivas, aprovechando la ejecucion en CPU para evitar dependencias de GPU.
- Pipelines de analisis de voz en investigacion: extraccion de transcripciones multilingues para estudios linguisticos o de calidad de ASR, con la licencia CC-BY-4.0 permitiendo uso academico y comercial con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica afirmacion de rendimiento es la de la model card del autor, que indica que es "mas preciso que Parakeet v3", sin cifras ni conjuntos de evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q8_0 ocupa 0,74 GB en disco; la version ONNX suma 0,88 GB (encoder int8), 47,2 MB (decoder) y 25,3 MB (joiner), aproximadamente 0,95 GB. La memoria en ejecucion sera del orden de 1-2 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. El modelo esta empaquetado para CPU (ONNX sin AVX2) y GGUF, sin requisitos de GPU indicados.
- Cabe en GPU consumer: no disponible; no se especifican requisitos de GPU.
- Opciones de despliegue: runtimes compatibles con GGUF (por ejemplo llama.cpp u Ollama, aunque no se confirma compatibilidad explicita) y ONNX Runtime para la version ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Parakeet Ultra (esta copia) | 627.265.543 | no disponible | 25 idiomas europeos | CC-BY-4.0 | GGUF, ONNX | Redistribucion no oficial de `moondream/parakeet-ultra` |
| Parakeet v3 | no disponible | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion citada por el autor; esta copia afirma ser mas precisa |
| Whisper (familia) | no disponible | no disponible | no disponible | no disponible | no disponible | Alternativa ASR ampliamente usada; datos no verificados en esta busqueda |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Copia no oficial: la model card indica explicitamente que el modelo es de Moondream y que Moondream no respalda esta copia. Para uso en produccion conviene verificar el repositorio original `moondream/parakeet-ultra`.
- Sin datos de arquitectura ni entrenamiento: no se puede evaluar el origen de los datos, posibles sesgos ni el rendimiento real.
- Riesgo de alucinacion en ASR: como cualquier modelo de transcripcion, puede producir palabras o frases no presentes en el audio, especialmente con ruido o acentos no cubiertos; no hay evaluaciones publicadas en esta informacion.
- Cobertura de idiomas sin listar: se afirma cobertura de 25 idiomas europeos, pero no se detalla cuales ni su calidad por idioma.
- Sin benchmarks: la afirmacion de superioridad frente a Parakeet v3 no esta respaldada por cifras en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar la atribucion a Moondream y el aviso de licencia.
- Dependencia de la exportacion: el ONNX usa pesos redondeados a 7 bits por canal, lo que puede degradar la precision respecto al modelo original; no se cuantifica esa perdida.
- Formato de audio: la version ONNX asume audio de 16 kHz; habra que remuestrear otras frecuencias de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/parakeet-ultra
- Modelo original: https://huggingface.co/moondream/parakeet-ultra
