# suatkocar/koyal-te-120m-1.0-GGUF

## Resumen

Koyal Telugu 120M 1.0 (GGUF) es una conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-te-120m-1.0, desarrollado por Adalat AI y distribuido por el usuario suatkocar para su uso con la libreria transcribe.cpp. El modelo transcribe voz en telugu a texto y esta pensado para ejecutarse en local, incluso sin conexion a internet, en equipos de escritorio como un Mac.

La conversion no implica ningun entrenamiento adicional: los pesos originales en formato .nemo (commit 1f301af8) se reescribieron a GGUF y las matrices grandes se redondearon a 8 bits (Q8_0), produciendo un unico archivo de 149 MB. El decodificador CTC secundario del modelo original se ha omitido en esta version.

Su relevancia radica en que ofrece ASR en telugu con un modelo de 120 millones de parametros, cuantizado y ejecutable con transcribe.cpp 0.6.0, una combinacion poco habitual para una lengua india de bajos recursos. El modelo procede de MahaDhwani, un Conformer de AI4Bharat entrenado sobre 279.000 horas de voz en 22 lenguas indias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (heredada de MahaDhwani, via Koyal) |
| Parametros totales | 119.807.110 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | telugu (te) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (un solo archivo, 149 MB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Conformer, segun indica la model card al referirse a MahaDhwani ("MahaDhwani, a Conformer that AI4Bharat trained on 279,000 hours of speech in 22 Indian languages"). MahaDhwani fue entrenado por AI4Bharat sobre 279.000 horas de voz en 22 lenguas indias bajo licencia MIT; Adalat AI partio de ese modelo para producir Koyal Telugu 120M 1.0, del cual la model card no detalla datos adicionales de entrenamiento, composicion del dataset ni si hubo ajuste fino con RLHF o DPO.

La version GGUF es exclusivamente una reescritura de pesos: el conversor (publicado en el repositorio Talkzz-models) toma los numeros del archivo koyal-te-120m-1.0.nemo (commit 1f301af8), los serializa en GGUF y redondea a 8 bits las matrices grandes. No se ha realizado ningun entrenamiento posterior y se ha eliminado el segundo decodificador (CTC) del modelo original.

## Capacidades

- Reconocimiento automatico del habla en telugu: convierte audio en texto.
- Entrada de audio en WAV, 16 kHz, un solo canal, segun las instrucciones de uso de transcribe-cli.
- Ejecucion local y sin conexion a internet (el formato GGUF permite correr el modelo en un Mac sin red).
- Dictado de voz: Talkzz lo utiliza para dictado, segun la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente ASR.
- Capacidades multilingues: no; solo telugu (te).

## Casos de uso

- Dictado en escritorio: el modelo transcribe grabaciones WAV de 16 kHz y un canal mediante transcribe-cli, lo que permite integrarlo en aplicaciones de dictado como hace Talkzz.
- Aplicaciones sin conexion: al ser un unico archivo GGUF de 149 MB ejecutable en local, es adecuado para herramientas de transcripcion en entornos sin internet, como equipos de campo o portatiles.
- Subtitulado y actas de reuniones en telugu: el modelo convierte audio monofonico a texto para generar subtitulos o transcripciones de reuniones y entrevistas.
- Atencion al cliente en telugu: puede transcribir llamadas o mensajes de voz para alimentar sistemas de registro y analisis de conversaciones.
- Investigacion en ASR de bajos recursos: sirve como linea base ligera (120M parametros) para experimentos de reconocimiento de voz en telugu sin requerir GPU de gran memoria.
- Integracion en pipelines de transcripcion por lotes: la interfaz transcribe-cli permite procesar archivos WAV en scripts automatizados.
- Prototipado en Mac: el formato GGUF y el tamano reducido facilitan pruebas de ASR en equipos Apple sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 149 MB en disco; la memoria en ejecucion sera del mismo orden para los pesos, mas el estado del decodificador y los buffers de audio (no se especifican cifras exactas).
- GPU recomendadas: no disponible; no se indican GPU concretas.
- Cabe en GPU de consumo: si, por el tamano del archivo (149 MB) es compatible con cualquier GPU de consumo e incluso con CPU, aunque no se publican requisitos oficiales.
- Opciones de despliegue: transcribe.cpp 0.6.0 con transcribe-cli; requiere una pequena adicion al motor publicada en el repositorio Talkzz-models (carpeta engine). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. La model card solo menciona la relacion con el modelo base adalat-ai/koyal-te-120m-1.0 y con MahaDhwani (AI4Bharat).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suatkocar/koyal-te-120m-1.0-GGUF | 119.807.110 | no disponible | no disponible | CC BY 4.0 | GGUF en Hugging Face |
| adalat-ai/koyal-te-120m-1.0 | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | enlace citado en la model card |
| AI4Bharat MahaDhwani_pretrained_conformer | no disponible | no disponible | no disponible | MIT | Hugging Face (enlace citado) |

## Limitaciones y advertencias

- Solo soporta telugu; no es multilingue.
- La entrada debe ser WAV a 16 kHz y un solo canal, segun la model card.
- Es una cuantizacion Q8_0: el redondeo a 8 bits puede introducir perdida de precision frente al modelo .nemo original.
- El decodificador CTC secundario del modelo original se ha omitido en esta version.
- Requiere transcribe.cpp 0.6.0 y una modificacion adicional del motor publicada por el autor de la conversion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia CC BY 4.0: se permite uso comercial, pero exige atribucion y conservar los nombres de Koyal Telugu 120M 1.0 (Adalat AI), MahaDhwani (AI4Bharat) y la mencion a la conversion para Talkzz.
- Las preguntas sobre el modelo en si deben dirigirse a su autor original (Adalat AI), no al conversor.

## Enlaces

- Hugging Face: https://huggingface.co/suatkocar/koyal-te-120m-1.0-GGUF
- Modelo base: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
- MahaDhwani (AI4Bharat): https://huggingface.co/ai4bharat/MahaDhwani_pretrained_conformer
- Repositorio de conversion y motor: https://github.com/suatkocar/Talkzz-models
- Script de conversion: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Adicion al motor: https://github.com/suatkocar/Talkzz-models/tree/main/engine
- Incidencias: https://github.com/suatkocar/Talkzz-models/issues
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion Talkzz: https://talkzz.app
