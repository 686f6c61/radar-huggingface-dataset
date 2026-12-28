# XiaoYunKSJ/cohere-transcribe-2.0-nano-ONNX-263MB

## Resumen

Cohere Transcribe 2.0 Nano ONNX 263 MB es una cuantización adicional del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario XiaoYunKSJ. El modelo original lo desarrolla Cohere Labs y esta build intermedia la mantiene onnx-community; esta versión concreta es una recompresión no oficial que no cuenta con el respaldo de Cohere. El objetivo es reducir el tamaño en disco manteniendo la calidad de transcripción y las marcas temporales por palabra.

La build pesa 263 MB frente a los 372 MB de la versión `q4f16` publicada por onnx-community, un 29 % menos, y se distribuye en formato ONNX para su uso con Transformers.js 4.4 en navegador o en Node.js, incluido WebGPU. El modelo soporta 14 idiomas, entre ellos el español, y el pipeline es `automatic-speech-recognition` con marcas temporales de palabra.

Su relevancia práctica radica en que permite ejecutar ASR multilingüe directamente en el cliente (Edge, Chrome, WebView o backend Node) con un único archivo de 263 MB, sin depender de una API externa. La cuantización es a 4 bits con bloque de 32 en las capas que el `q4f16` original dejaba en media precisión (convoluciones puntuales y cabeza CTC) y reutiliza pesos entre el embedding y el head de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR con cabeza CTC (cohere_asr_v2, segun etiquetas del repositorio) |
| Parametros totales | No disponible (no se indica recuento; el peso empaquetado es de 263 MB en cuantizacion de 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; la ventana se expresa en segundos de audio, no se publica el limite) |
| Tipos de cuantizacion | 4 bits con bloque de 32 sobre convoluciones puntuales y cabeza CTC; resto en `q4f16` (compatible con `dtype: 'q4f16'` en Transformers.js) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria transformers.js); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un ASR identificado en las etiquetas como `cohere_asr_v2`, con salida CTC y soporte de marcas temporales por palabra. Esta build parte de onnx-community/cohere-transcribe-2.0-nano-ONNX (`q4f16`, 372 MB), que a su vez es una conversión del modelo original en precisión completa de Cohere. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO, algo poco habitual en modelos ASR.

Los cambios técnicos respecto al `q4f16` intermedio son tres: (1) las convoluciones puntuales pasan a 4 bits con bloque de 32; (2) la cabeza CTC también pasa a 4 bits; y (3) el embedding comparte pesos con el head de salida. El script `make.py` del repositorio genera esta build a partir de los archivos publicados y del modelo en precisión completa. No hay innovaciones de decodificación especulativa ni attention lineal documentadas para esta build.

## Capacidades

- Transcripcion automatica de voz (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Salida de marcas temporales por palabra (`word-timestamps`), con un desplazamiento mediana de 0,015 s segun las mediciones del autor.
- Ejecucion en navegador via Transformers.js 4.4, con backend WebGPU.
- Ejecucion en Node.js mediante Transformers.js (mismo pipeline `automatic-speech-recognition`).
- No se documentan capacidades de vision, audio de entrada distinta de la senal de voz, tool calling, function calling, agentes o modo de razonamiento prolongado.
- No se han publicado datos de diarizacion de hablantes ni deteccion de idioma automatica.

## Casos de uso

- Transcripcion en el navegador de reuniones o notas de voz: el archivo ONNX de 263 MB se carga una vez en la pagina y procesa el audio localmente con WebGPU, sin enviar el contenido a un servidor. Apropiado por tamano contenido y soporte de marcas temporales para navegar el transcript.
- Subtitulado de videos de corta y media duracion en aplicaciones web: las marcas temporales por palabra permiten generar SRT/VTT con sincronizacion razonable (error mediano de 0,015 s) sin depender de un servicio externo.
- Asistentes de voz en extensiones de navegador o PWA: al ejecutarse en el cliente reduce la latencia de red y evita costes por minuto de audio.
- Dictado multilingue en aplicaciones de productividad: con 14 idiomas, se usa en editores o formularios que reciben voz en contextos internacionales (por ejemplo, espanol, ingles y chino en la misma aplicacion).
- Procesado por lotes en backend Node.js: se puede integrar en un servicio TypeScript/JavaScript usando Transformers.js, con el mismo pipeline que en cliente, simplificando el despliegue en entornos sin stack Python.
- Prototipado e investigacion de ASR sin GPU dedicada: el tamano de 263 MB permite iterar en portatiles y contenedores pequenos, y la licencia Apache 2.0 facilita la experimentacion interna.

## Benchmarks y rendimiento

Se han publicado mediciones del propio autor sobre 144 grabaciones en Microsoft Edge con WebGPU en un Mac: 72 frases de LibriSpeech, 60 sinteticas con tiempos de palabra conocidos y 12 en chino. Las demas lenguas solo se probaron con cinco frases sinteticas cada una.

| Metrica | `q4f16` publicado (372 MB) | Esta build (263 MB) |
|---|---|---|
| Tamano | 372 MB | 263 MB |
| Palabras erroneas, ingles leido (LibriSpeech) | 2,87 % | 2,77 % |
| Palabras erroneas, ingles sintetico | 0,14 % | 0,14 % |
| Caracteres erroneos, chino | 0 % | 0 % |
| Inicio de palabra desviado (mediana) | 0,015 s | 0,015 s |

Los numeros son del propio autor y no se han replicado de forma independiente. No hay comparaciones frente a whisper, ce, etc. en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El empaquetado de 263 MB sugiere un pico de memoria inferior a 1 GB en inferencia, pero no se documenta.
- GPU recomendadas: el autor ha probado en WebGPU sobre un Mac (Apple Silicon, GPU integrada) con Microsoft Edge. No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: si, por tamano es apto para GPUs integradas en Apple Silicon y para GPUs de portatiles con WebGPU. No hay lista publicada de modelos validados.
- Opciones de despliegue: Transformers.js 4.4 en navegador (WebGPU) y en Node.js; al ser ONNX puede usarse tambien en `onnxruntime-web` o `onnxruntime-node` de forma manual, aunque el autor solo documenta Transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM, no para este ASR).
- Latencia y throughput: no disponible. Solo se publican metricas de calidad y precision temporal.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Marcas temporales | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (263 MB) | 263 MB ONNX | 14 | Si | Apache 2.0 | Recompresion 4 bits de la ONNX `q4f16` |
| onnx-community/cohere-transcribe-2.0-nano-ONNX (`q4f16`) | 372 MB | 14 | Si | Apache 2.0 | Referencia oficial de conversion |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | 14 | Si | Apache 2.0 | Modelo base en precision original |
| Whisper (variantes pequeñas) | No disponible en esta informacion | No disponible | Parcial | MIT/Apache | No comparado en la informacion disponible |

No se han publicado comparaciones con otros motores ASR en la informacion disponible; la unica comparativa es frente a la build `q4f16` de la que deriva.

## Limitaciones y advertencias

- Build no oficial: no la ha producido ni avalado Cohere; el propio autor lo indica en la model card. Para produccion, la mitigacion razonable es validar contra el `q4f16` publicado o el modelo en precision completa.
- Las metricas solo cubren ingles (LibriSpeech y sintetico) y chino; el resto de idiomas se probo con cinco frases sinteticas cada uno, lo que no permite estimar el WER por idioma.
- No se ha medido la degradacion en condiciones reales: ruido ambiente, acentos, multiples hablantes o audio telefonicamente codificado.
- La cuantizacion de convoluciones puntuales y la cabeza CTC a 4 bits puede afectar a casos limite no representados en las 144 grabaciones evaluadas.
- Riesgo de alucinacion inherente a los modelos ASR en segmentos con musica o silencio largo; no se documenta en la model card.
- Sesgos por idioma y variedad: no se ofrece ni evalua por dialectos ni acentos regionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de mantener avisos de licencia y atribucion. Al ser una derivacion, los avisos de Cohere y de onnx-community deben conservarse.
- No se documentan limites de duracion de audio por segmento; conviene validar en la aplicacion el troceado de audios largos.
- El modelo no incluye diarizacion ni deteccion de idioma; no sirve por si solo para separar hablantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XiaoYunKSJ/cohere-transcribe-2.0-nano-ONNX-263MB
- ONNX intermedio de referencia (`q4f16`, 372 MB): https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- Modelo base de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Script de construccion `make.py`: no disponible como URL directa en la informacion; se menciona en la model card y estaria en el repositorio del autor.
