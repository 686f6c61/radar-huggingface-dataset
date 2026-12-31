# rahuladya/focused-hearing-v4

## Resumen

Focused Hearing V4 es un modelo experimental de extraccion de voz objetivo (target speaker extraction) desarrollado por el usuario rahuladya. Su funcion es aislar la voz de una persona concreta dentro de una grabacion mezclada, tomando como referencia un fragmento corto de 2 a 4 segundos de esa misma persona hablando en solitario. El modelo devuelve un WAV mono de 16 kHz con la voz objetivo separada, sin necesidad de que la referencia y la mezcla compartan contenido linguistico.

La version V4 se presenta como una iteracion centrada en mejorar la separacion en escenarios de multitud simulada, a costa de perder algo de calidad en mezclas limpias de dos hablantes respecto a V1. El paquete de inferencia es un unico archivo PyTorch (v4.pt) que empaqueta un separador V2 congelado, un separador V4, un detector de escena y una puerta de confianza opcional, con seleccion automatica del separador segun la escena detectada. Se ejecuta en CPU y esta orientado a un uso experimental, no a produccion.

El modelo se entrena sobre LibriSpeech y un pequeno conjunto multilingue de eQOURSE. El repositorio ocupa 0.0 GB y no se le asigna una licencia especifica para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete PyTorch con separador V2 congelado, separador V4, detector de escena y puerta de confianza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la referencia se recorta a los primeros 4 segundos; las mezclas de evaluacion oscilan entre 3 segundos y mezclas Libri2Mix) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en v4.pt) |
| Idiomas soportados | ingles (entrenamiento con algunas muestras en hindi y punyabi; evaluacion solo en ingles) |
| Licencia | no disponible para los pesos; codigo acompanante bajo Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El paquete de inferencia contiene un separador V2 congelado, un separador V4, un detector de escena y una puerta de confianza opcional. El detector de escena identifica cuando la grabacion corresponde a una multitud y, en ese caso, mezcla el separador V4 con el flujo base. La salida se escribe como WAV de 16 bits a 16 kHz mono, tras remuestrear y recortar la referencia a 4 segundos.

El entrenamiento original de 130.000 pasos uso LibriSpeech train-clean-100. V1 tomo los pesos seleccionados del paso 124.366. V4 partio del modelo de recuperacion V2 en el paso 8.000 y su checkpoint elegido es el paso 500 de 5.338; el ultimo checkpoint superaba el limite de fuga de fondo cuando el hablante objetivo estaba ausente. El pool de entrenamiento de V4 incluyo 5.645 fragmentos en ingles, hindi y punyabi de 255 hablantes, con predominio claro del ingles (solo 7 fragmentos en hindi y 12 en punyabi). La evaluacion se realizo unicamente con voz en ingles. No se documenta uso de RLHF o DPO.

## Capacidades

- Extraccion de voz objetivo a partir de una referencia de 2 a 4 segundos de un solo hablante.
- Separacion de voz en mezclas de dos hablantes y en escenarios de multitud simulada con reverberacion y ruido ambiental.
- Funcionamiento sin coincidencia linguistica entre la referencia y la conversacion objetivo.
- Seleccion automatica de separador segun la escena detectada (dos hablantes frente a multitud).
- Opcion de puerta de confianza (`--mute`) para suprimir secciones de baja confianza.
- Inferencia local en CPU con salida WAV mono de 16 kHz.
- No realiza identificacion de personas a partir de video ni transcripcion del habla.

## Casos de uso

- Aislamiento de un participante en grabaciones de reunion: se usa una referencia de 2 a 4 segundos del hablante de interes para extraer su voz del audio mezclado, util para actas o analisis posteriores.
- Limpieza de entrevistas y podcasts con dos voces: la referencia del entrevistado permite separar su pista de la del entrevistador en mezclas limpias, donde el modelo rinde mejor (11,18 dB de mejora SI-SDR en Libri2Mix).
- Procesamiento previo para reconocimiento de voz en entornos ruidosos: se aislaria la pista del hablante objetivo antes de pasarla a un ASR, aprovechando la mejora en escenas de multitud (3,85 dB en multitudes simuladas).
- Investigacion en separacion de fuentes y evaluacion comparativa: el repositorio incluye scripts, ficheros de resultados y checksums que permiten reproducir la comparacion con V1 sobre Libri2Mix y multitudes simuladas.
- Prototipos de audicion asistida en laboratorio: el modelo sirve como banco de pruebas para estudiar la extraccion de un hablante en grabaciones con ruido de cafeteria, oficina, restaurante o trafico, siempre con audio autorizado.
- Generacion de datos para experimentos de reentrenamiento: las salidas aisladas pueden alimentar pipelines internos de evaluacion de modelos de voz, dado que la inferencia corre en CPU y no requiere GPU.

## Benchmarks y rendimiento

| Prueba | V1 | V4 | Cambio |
|---|---:|---:|---:|
| Libri2Mix clean test (6.000 objetivos) | 11,60 dB | 11,18 dB | −0,42 dB |
| Multitudes simuladas (256 casos) | 2,78 dB | 3,85 dB | +1,08 dB |

La metrica es la mejora media de SI-SDR (higher is better). En Libri2Mix, excluyendo 71 casos que reutilizaban la grabacion objetivo para la referencia, las ganancias fueron 11,58 dB para V1 y 11,16 dB para V4. En multitudes simuladas V4 gano en 214 de 256 casos; los dos conjuntos de 128 mezclas de 3 segundos contenian de 3 a 10 voces, reverberacion simulada y ruido de cafeteria, oficina, restaurante o trafico. El objetivo de 10 dB en multitudes sigue sin alcanzarse.

## Requisitos de hardware

- No se especifican parametros ni requisitos de VRAM; el modelo se ejecuta en CPU segun la model card.
- No se indican GPU recomendadas ni si cabe en GPU de consumo.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; la inferencia se realiza con el script `extract.py` incluido.
- Latencia y throughput no disponibles.
- El repositorio ocupa 0.0 GB, lo que sugiere un paquete ligero, pero el tamano de los pesos no se detalla.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto/referencia | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Focused Hearing V4 | Extraccion de voz objetivo con detector de escena | Referencia de 2–4 s, recorte a 4 s | 11,18 dB en Libri2Mix; 3,85 dB en multitudes | Pesos sin licencia especifica; codigo Apache 2.0 | Hugging Face, experimental |
| Focused Hearing V1 | Extraccion de voz objetivo | Referencia de 2–4 s | 11,60 dB en Libri2Mix; 2,78 dB en multitudes | no disponible | Hugging Face |
| SpeakerBeam | Extraccion de voz objetivo (referencia citada en evaluacion) | no disponible | no disponible en esta informacion | no disponible | GitHub |
| LibriMix | Marco de evaluacion de separacion | no disponible | no disponible en esta informacion | no disponible | GitHub |

## Limitaciones y advertencias

- No se ha publicado una licencia para los pesos; el codigo acompanante es Apache 2.0. El uso comercial de los pesos no esta autorizado de forma explicita.
- El modelo es experimental y su rendimiento en el mundo real (gafas, reuniones, multitudes en directo) no esta demostrado.
- La extraccion puede fallar ante ruido, voces similares y silencios, provocando perdida de habla o fugas de fondo.
- El ultimo checkpoint de entrenamiento superaba el limite de fuga de fondo cuando el objetivo estaba ausente.
- El entrenamiento esta dominado por ingles; el rendimiento en hindi, punyabi u otros idiomas no esta verificado.
- No identifica personas a partir de video ni transcribe el habla.
- La bandera `--mute` puede eliminar habla deseada, ya que suprime secciones de baja confianza.
- Los resultados se obtuvieron con una reconstruccion local cuya suma de verificacion diferida del archivo de entrenamiento; conviene validar en el entorno propio.
- Utilizar solo grabaciones para las que se disponga de permiso de procesamiento.

## Enlaces

- Hugging Face: https://huggingface.co/rahuladya/focused-hearing-v4
- Version V1: https://huggingface.co/rahuladya/focused-hearing-audio
- Repositorio Focused Hearing: https://github.com/anish-grover/focused-hearing
- LibriSpeech: https://www.openslr.org/12/
- Mini LibriSpeech: https://www.openslr.org/31/
- Dataset eQOURSE multilingual speech: https://huggingface.co/datasets/eQOURSE/multilingual-speech
- DEMAND: https://zenodo.org/records/1227121
- LibriMix: https://github.com/JorisCos/LibriMix
- SpeakerBeam: https://github.com/BUTSpeechFIT/speakerbeam
- Documentacion de uv: https://docs.astral.sh/uv/
- Licencia CC BY 4.0 de los ejemplos: https://creativecommons.org/licenses/by/4.0/
