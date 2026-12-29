# neuphonic/neucodec

## Resumen

NeuCodec es un códec neuronal de audio orientado a voz desarrollado por Neuphonic, disenado para comprimir y reconstruir senal de habla en representaciones discretas de baja tasa de bits. Su relevancia principal radica en que esas representaciones son directamente consumibles por modelos de lenguaje aplicados a audio (speech language models), lo que permite plantear pipelines de audio-to-audio sin pasar por espectrogramas continuos. Con aproximadamente 630 millones de parametros en sus pesos completos, ocupa un punto intermedio entre codecs ligeros de tiempo real y modelos generativos de gran tamano.

El modelo se distribuye en formato safetensors y bajo licencia Apache 2.0, aunque el repositorio esta restringido (gated) y exige aceptar las condiciones en Hugging Face antes de la descarga. El pipeline declarado en el Hub es audio-to-audio. El repositorio asociado pesa unos 4,8 GB, coherente con pesos en precision alta y ficheros auxiliares.

El entrenamiento combina varios corpus publicos: Emilia (amphion/Emilia-Dataset), Multilingual LibriSpeech, VCTK, FLEURS, Common Voice 13 y LibriTTS-R. Esa mezcla cubre habla limpia de estudio, habla leida y habla multilingue con acentos y ruido, lo que refuerza la robustez del codificador frente a variabilidad acustica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio (codificador/decodificador de habla con cuantizacion de representaciones); detalles internos no disponibles |
| Parametros totales | 629.937.706 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado con datos multilingues: Emilia, FLEURS, Common Voice 13 y Multilingual LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

NeuCodec es un codec neuronal de habla: un codificador transforma la forma de onda en representaciones latentes cuantizadas de forma discreta y un decodificador las reconstruye de vuelta a audio. El pipeline declarado en el Hub es audio-to-audio, y las etiquetas del repositorio lo vinculan explicitamente a modelos de lenguaje de habla, lo que sugiere que las unidades discretas producidas estan pensadas para tokenizar audio con tasas de compresion agresivas y ser modeladas por un LM generativo. No se dispone de detalle publico sobre el numero exacto de capas, tipo de cuantizador (vectorial residual o de codigo escaso) ni tasa de bits objetivo.

El entrenamiento utiliza una combinacion de seis datasets de habla: amphion/Emilia-Dataset (habla en varias lenguas y estilos), facebook/multilingual_librispeech (habla leida multilingue), CSTR-Edinburgh/vctk (voces de estudio con acentos britanicos), google/fleurs (multilingue amplio), mozilla-foundation/common_voice_13_0 (habla espontanea y ruidosa) y mythicinfinity/libritts_r (habla leida en ingles). No se ha publicado informacion sobre si el modelo se entreno con perdidas adversariales (GAN) o discriminadores multiperiodo, ni sobre ajuste posterior con RLHF, DPO u otros metodos de alineacion, por tratarse de un modelo de compresion de audio y no de texto.

## Capacidades

- Codificacion y reconstruccion de habla en un pipeline audio-to-audio.
- Produccion de representaciones discretas de baja tasa de bits aptas para ser consumidas por modelos de lenguaje de habla.
- Reconstruccion de voz con calidad de codificacion neuronal, pensada para conservar inteligibilidad y timbre en tasas de compresion altas.
- Multilingueidad implícita por la composicion del dataset (ingles, multilingue de FLEURS, Common Voice y Multilingual LibriSpeech), aunque no se declara una lista cerrada de idiomas.
- No se documentan capacidad de generacion de texto, razonamiento, tool calling, agentes, vision ni audio generativo a partir de texto: es un componente de codificacion, no un modelo de lenguaje completo.
- No se documenta modo de inferencia con etiquetas think ni modo de razonamiento explicito.

## Casos de uso

- Tokenizacion de audio para speech language models: NeuCodec convierte forma de onda en unidades discretas que un LM puede predecir autoregresivamente, sustituyendo a espectrogramas continuos; encaja porque el repositorio se etiqueta explicitamente como speech-language-models.
- Compresion de voz para transmision y archivo: al operar sobre audio-to-audio y estar pensado para tasas de bits bajas, sirve para almacenar grandes volumenes de habla (por ejemplo, corpus de call center) reduciendo almacenamiento y manteniendo inteligibilidad tras la decodificacion.
- Pipelines de mejora o resintesis de voz: un codificador + decodificador neuronal permite reconstruir audio degradado o estilizarlo en una sola etapa end-to-end, útil en postproduccion de voz.
- Deteccion y clasificacion sobre tokens discretos: los tokens discretos pueden alimentar clasificadores o modelos de recuperacion (deteccion de palabras clave, identificacion de idioma o genero, segmentacion de hablante) sin ingenieria de caracteristicas acusticas clasicas.
- Prototipado de agentes de voz: en boca de un sistema conversacional, el codec actua como capa de entrada/salida para LM de habla; la disponibilidad de un checkpoint abierto bajo Apache 2.0 facilita montar demos locales sin depender de APIs.
- Investigacion en representation learning de habla: al haberse entrenado con seis corpus heterogeneos (lectura, espontanea, multilingue, ruido), es un buen punto de partida para estudiar unidades discretas y su portabilidad entre dominios.
- Evaluacion comparativa de codecs: por tamano (630M) y licencia permisiva, se puede usar como referencia frente a codecs de menor trascendencia acustica en experimentos de re-sintesis y metricas tipo MOS o MCD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 629,9 millones de parametros, en fp16 se situaria en torno a 1,3 GB solo de pesos, mas buffers de activacion; en fp32 serian unos 2,5 GB. Estas cifras son estimaciones a partir del tamano de pesos, no datos oficiales.
- GPU recomendadas: por el tamano, cabria en GPUs de consumo como RTX 3060/4060 Ti (12-16 GB) y con holgura en RTX 4090 o GPUs de datacenter (A100, H100); no se dispone de requisitos oficialmente publicados.
- Cabe en GPU de consumo: previsiblemente si, incluidas tarjetas de 8 GB si la inferencia se hace en fp16 y con bloques cortos de audio.
- Opciones de despliegue: al distribuirse en PyTorch safetensors, lo natural es cargarlo con la libreria `neucodec` del autor o con PyTorch directo; no se documenta soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, que no son herramientas pensadas para codecs de audio.
- Latencia y throughput estimados: no disponibles; dependen del tamano de bloque y de la longitud del audio, y no hay cifras publicadas.

## Comparativa con modelos similares

No se ha facilitado informacion sobre modelos comparables en la informacion disponible. Como referencia generica de categoria, los codecs neuronales de voz habituales (EnCodec, SoundStream, DAC, Mimi, SpeechTokenizer) se mueven entre decenas y pocos cientos de millones de parametros, pero no se dispone de datos de este modelo para contrastar parametros, contexto, rendimiento ni licencia con ellos.

## Limitaciones y advertencias

- Es un codec de audio, no un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento, y las expectativas de uso deben limitarse a compresion y reconstruccion de voz.
- Acceso restringido (gated): es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos, lo que afecta a la automatizacion de pipelines de CI.
- Riesgo de artefactos acusticos: todo codec neuronal introduce perdida de detalle (sibilancias, ruido de fondo, tono metalico) en funcion de la tasa de bits; no se documenta la tasa de bits ni la calidad objetiva.
- Sesgos de datos: los corpus incluyen habla leida de estudio (VCTK, LibriTTS) y habla espontanea ruidosa (Common Voice), con distribucion desequilibrada de idiomas y acentos; el rendimiento podria degradarse en variedades lingueisticas poco representadas.
- No hay lista oficial de idiomas soportados, por lo que el uso en un idioma concreto debe validarse empiricamente.
- Idoneidad en produccion: al no haber benchmarks publicados ni mediciones de latencia, no se puede garantizar el cumplimiento de requisitos de tiempo real sin una evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento por si existieran restricciones adicionales de uso de voz.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/neuphonic/neucodec)
- [Paper en arXiv 2509.09550](https://arxiv.org/abs/2509.09550)
- [Datasets de entrenamiento mencionados en la model card](https://huggingface.co/datasets/amphion/Emilia-Dataset)
- [Multilingual LibriSpeech](https://huggingface.co/datasets/facebook/multilingual_librispeech)
- [VCTK](https://huggingface.co/datasets/CSTR-Edinburgh/vctk)
- [FLEURS](https://huggingface.co/datasets/google/fleurs)
- [Common Voice 13](https://huggingface.co/datasets/mozilla-foundation/common_voice_13_0)
- [LibriTTS-R](https://huggingface.co/datasets/mythicinfinity/libritts_r)
