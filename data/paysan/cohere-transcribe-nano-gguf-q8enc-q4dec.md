# paysan/cohere-transcribe-nano-gguf-q8enc-q4dec

## Resumen

`paysan/cohere-transcribe-nano-gguf-q8enc-q4dec` es una conversión a GGUF de precisión mixta del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 nano, desarrollado originalmente por CohereLabs. El autor de la conversión es el usuario de Hugging Face `paysan`, que publica el archivo cuantizado para su uso con `transcribe.cpp` y con su fork optimizado `cohere-vulkan`.

El modelo resuelve la transcripción de voz a texto en local con un peso total de 456 millones de parámetros (según los metadatos del Hub) y un archivo GGUF de 486 MB. La conversión emplea cuantización mixta: el codificador se mantiene en Q8_0 (8 bits) porque se ejecuta una vez por clip y está limitado por cómputo, mientras que el decodificador se cuantiza a Q4_0 (4 bits) porque se ejecuta una vez por token de salida y está limitado por ancho de banda de memoria.

Su relevancia radica en que permite ejecutar un modelo ASR de Cohere en hardware de consumo (incluidas GPU integradas Intel Arc) con el fork `cohere-vulkan`, que según el autor es un 24 % más rápido de extremo a extremo que `transcribe.cpp` estándar con el archivo Q8_0, con una tasa de error de palabra (WER) que varía menos de 0,2 puntos. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de tipo `cohere_v2` en formato GGUF; detalles del transformer no especificados en la model card) |
| Parametros totales | 456.018.823 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (codificador) / Q4_0 (decodificador), cuantización mixta |
| Idiomas soportados | no disponible (el ejemplo de uso emplea `-l en`, pero no se lista el conjunto completo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `cohere-transcribe-nano-q8enc-q4dec.gguf`, 486 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano` más allá de identificarlo como un modelo de reconocimiento automático del habla de tipo `cohere_v2`. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta ficha es la estrategia de cuantización mixta. El decodificador se ejecuta una vez por cada token de salida y está limitado por el ancho de banda de memoria, por lo que los pesos de 4 bits lo aceleran; el codificador se ejecuta una vez por clip y está limitado por cómputo, por lo que se mantiene a 8 bits donde la precisión importa. La conversión se realizó desde la conversión F16 (no re-cuantizando desde Q8) con la herramienta `transcribe-quantize` del fork, mediante la orden `TRANSCRIBE_QUANT_DEC_TYPE=q4_0 transcribe-quantize nano-f16.gguf cohere-transcribe-nano-q8enc-q4dec.gguf q8_0`. El fork `cohere-vulkan` también permite fusionar un fine-tune DoRA en la carga mediante la opción `--adapter`.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto mediante la tarea `automatic-speech-recognition`.
- Ejecución local con `transcribe.cpp` estándar (el archivo es un GGUF `cohere_v2` estándar) y con el fork `cohere-vulkan`.
- Aceleración por Vulkan y Metal (según las etiquetas del repositorio), lo que habilita ejecución en GPU integradas y hardware de consumo.
- Selección de idioma en la CLI mediante el parámetro `-l` (el ejemplo de la model card usa `-l en`).
- Soporte de adaptadores DoRA en la carga con el fork (`--adapter`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede convertir grabaciones a texto en el propio equipo sin enviar audio a servicios en la nube, gracias a un archivo GGUF de 486 MB que cabe en hardware de consumo.
- Subtitulado de vídeo y podcast: se puede integrar en un pipeline que procese clips de audio por lotes con `transcribe-cli`, seleccionando el idioma con `-l` y aprovechando la aceleración Vulkan o Metal para reducir el tiempo por clip.
- Dictado y entrada de voz en aplicaciones de escritorio: al ser un modelo pequeño (456 millones de parámetros) y ejecutable con `transcribe.cpp`, es adecuado para integrarse en herramientas de escritorio que transcriban en tiempo real o casi real.
- Procesamiento de audio en el borde (edge computing): la combinación de cuantización mixta y soporte Vulkan permite desplegarlo en equipos con GPU integrada Intel Arc, como el Intel Arc 140V citado en la model card, sin depender de GPU dedicadas.
- Ajuste fino con adaptadores DoRA: el fork `cohere-vulkan` permite fusionar un adaptador DoRA en la carga (`--adapter`), lo que facilita especializar el modelo en dominios concretos (vocabulario técnico, acentos específicos) sin reentrenar los pesos completos.
- Evaluación y benchmarking de ASR en local: el modelo sirve como referencia reproducible para comparar cuantizaciones y backends (transcribe.cpp estándar frente a cohere-vulkan) midiendo WER y latencia en un conjunto propio de clips.

## Benchmarks y rendimiento

La model card reporta una comparativa de rendimiento entre el archivo Q8_0 con `transcribe.cpp` estándar y este archivo mixto con el fork `cohere-vulkan`, medida en un Intel Arc 140V:

| Metrica | Resultado |
|---|---|
| Aceleración extremo a extremo (Q8enc/Q4dec + cohere-vulkan frente a Q8_0 + transcribe.cpp estándar) | 24 % más rápido (IC 95 %: 21-27 %) |
| Tamano de la muestra | 17 clips, rondas intercaladas |
| Diferencia de WER | sin cambios dentro de 0,2 puntos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 486 MB, por lo que el peso en memoria es inferior a 1 GB y el consumo adicional depende del contexto y de los buffers de audio.
- GPU recomendadas: el autor cita un Intel Arc 140V como plataforma de medida; las etiquetas del repositorio indican soporte de Vulkan y Metal, lo que cubre GPU integradas Intel y GPU de Apple.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (486 MB) es apto para GPU integradas y dedicadas de gama baja; no se especifican modelos concretos de NVIDIA o AMD.
- Opciones de despliegue: `transcribe.cpp` (estándar) y el fork `cohere-vulkan`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; solo la mejora relativa del 24 % descrita en la sección de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card solo compara este archivo con la variante Q8_0 del mismo modelo ejecutada con `transcribe.cpp` estándar, y no ofrece cifras de otros modelos ASR.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-nano-gguf-q8enc-q4dec (este) | 456 M | no disponible | 24 % más rápido que Q8_0 + transcribe.cpp estándar (WER sin cambios dentro de 0,2 puntos) | Apache-2.0 | GGUF en Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Riesgo de alucinación: no se documenta; al tratarse de un modelo ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso, pero no hay datos al respecto.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto ni la lista completa de idiomas soportados; el único ejemplo de uso emplea inglés (`-l en`).
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con la atribución correspondiente a Cohere como autor del modelo original.
- Caveats para producción: la aceleración del 24 % solo se obtiene con el fork `cohere-vulkan`; con `transcribe.cpp` estándar el archivo funciona pero sin esa mejora. La medición se realizó en un único hardware (Intel Arc 140V) con 17 clips, por lo que la generalización a otras GPU no está verificada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- La model card advierte de que se trata de una conversión de formato y que todo el crédito del modelo corresponde a Cohere.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paysan/cohere-transcribe-nano-gguf-q8enc-q4dec
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Fork cohere-vulkan: https://github.com/PaysanCorrezien/cohere-vulkan
- Los resultados de búsqueda web proporcionados (definiciones de "paysan" en Wikipedia, Le Robert, Larousse, CNRTL y Accueil Paysan) no guardan relación con el modelo y no se incluyen como enlaces relevantes.
