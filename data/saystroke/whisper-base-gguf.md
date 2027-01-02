# Saystroke/whisper-base-gguf

## Resumen

Saystroke/whisper-base-gguf es una distribucion en formato GGUF de openai/whisper-base, el modelo de reconocimiento automatico del habla (ASR) de 73 millones de parametros publicado por OpenAI. La conversión a GGUF procede del repositorio handy-computer/whisper-base-gguf y Saystroke la redistribuye sin cambios, empaquetada en cuantizacion Q8_0 con un tamano en disco de 85,0 MB, para su uso con el runtime transcribe.cpp.

El modelo resuelve la transcripcion de audio a texto (y la traduccion de audio a ingles) de forma local y offline, con deteccion automatica de idioma y generacion de marcas temporales. Su relevancia practica reside en el reducido coste de despliegue: cabe en cualquier equipo sin GPU dedicada y cubre 99 codigos de idioma bajo licencia Apache 2.0. La arquitectura subyacente es el encoder-decoder transformer de Whisper, con una ventana de audio de 30 segundos por pasada. Este repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 72.610.400 (73 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (Whisper base); no disponible en tokens |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado: whisper-base-Q8_0.gguf) |
| Idiomas soportados | 99 codigos de idioma, entre ellos es, ca, gl, eu, en, fr, de, it, pt, zh, ar, hi, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint openai/whisper-base, que emplea la arquitectura encoder-decoder de Whisper: un encoder convolucional y transformer que procesa espectrogramas mel de audio y un decoder autorregresivo de tokens de texto. La variante base tiene 73 M de parametros y procesa audio en ventanas de 30 segundos. El repositorio no aporta informacion sobre el corpus de entrenamiento original, el numero de tokens de audio ni el proceso de ajuste; estos datos pertenecen a la documentacion de OpenAI y no se detallan aqui. La cuantizacion a Q8_0 reduce el peso a 85,0 MB en disco y se ejecuta con transcribe.cpp, sin que el autor haya realizado un entrenamiento adicional ni ajuste fino. La conversion procede de handy-computer/whisper-base-gguf y se redistribuye sin cambios.

## Capacidades

- Transcripcion de audio a texto en 99 codigos de idioma.
- Deteccion automatica del idioma de entrada.
- Traduccion de audio a texto en ingles.
- Generacion de marcas temporales (timestamps) en la transcripcion.
- Inferencia completamente local, sin conexion a red.
- Integracion directa en la aplicacion Saystroke (seleccionar el modelo, descargar y transcribir al detener la grabacion).
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o generacion de audio.

## Casos de uso

- Transcripcion de reuniones en local: el modelo convierte grabaciones de voz en texto sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Dictado y notas de voz en aplicaciones de escritorio: su huella de 85,0 MB permite distribuirlo dentro de una aplicacion ligera que transcribe al finalizar la grabacion.
- Subtitulado basico con marcas temporales: la salida con timestamps sirve para generar subtitulos aproximados de clips cortos.
- Traduccion de audio a ingles: la funcion de traduccion de Whisper permite obtener texto en ingles a partir de audio en otros idiomas.
- Procesamiento por lotes de audio corto en servidores sin GPU: al no requerir acelerador dedicado, puede ejecutarse en contenedores o equipos modestos para transcribir volumenes moderados de clips de hasta 30 segundos por pasada.
- Prototipado y evaluacion de pipelines ASR: sirve como linea base rapida para comparar cuantizaciones, idiomas y tasas de error antes de pasar a variantes mayores de Whisper.

## Benchmarks y rendimiento

Los resultados de la tabla proceden de mediciones upstream citadas por el autor (repositorio handy-computer/whisper-base-gguf); Saystroke indica que no las ha reproducido de forma independiente.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 5,12 % |

No se han publicado otros resultados de benchmarks (multilingues, traduccion u otros conjuntos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero GGUF ocupa 85,0 MB en disco y el autor indica que hay que reservar memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponibles; el modelo esta pensado para inferencia local con transcribe.cpp y no requiere GPU dedicada.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo e incluso en CPU, dado el tamano de 73 M de parametros en Q8_0.
- Opciones de despliegue: runtime transcribe.cpp y la aplicacion Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-base-gguf | 73 M | 30 s por segmento | Apache 2.0 | GGUF Q8_0 | Hugging Face (0 descargas) |
| openai/whisper-base | 73 M | 30 s por segmento | Apache 2.0 | PyTorch / safetensors | Hugging Face |
| handy-computer/whisper-base-gguf | 73 M | 30 s por segmento | Apache 2.0 | GGUF | Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | Apache 2.0 | PyTorch / safetensors | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad.
- Precision limitada por tamano: 73 M de parametros implican una calidad inferior a las variantes medium y large; el unico WER publicado (5,12 % en LibriSpeech test-clean) corresponde a ingles limpio.
- Ventana de audio: Whisper procesa segmentos de 30 segundos, por lo que audios largos requieren troceado y reensamblado.
- Cobertura de idiomas: aunque se declaran 99 codigos, el rendimiento varia mucho entre idiomas y no se publican metricas por idioma.
- Licencia: Apache 2.0 para el modelo; el autor aclara que la licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke.
- Verificacion: Saystroke no ha reproducido las mediciones de calidad; el fichero se redistribuye sin cambios desde la conversion de Handy. SHA-256 del fichero: 81c069428bc8a24551a8169cf31cf09bcfd9d4cf50389ae281323c9aa9648c81.
- Adopcion: el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-base-gguf
- Fichero GGUF: https://huggingface.co/Saystroke/whisper-base-gguf/resolve/main/whisper-base-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-base-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/whisper-base-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/openai/whisper-base
- Conversion de referencia: https://huggingface.co/handy-computer/whisper-base-gguf/blob/e0f69524f648720eca44c024d1d0dbb7027d1fa0/README.md
- Catalogo de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
