# suatkocar/ivrit-ai-whisper-large-v3-turbo-GGUF

## Resumen

Este repositorio contiene una conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) ivrit-ai/whisper-large-v3-turbo, especializado en transcripcion de hebreo. Lo desarrolla ivrit.ai a partir de Whisper large v3 turbo de OpenAI, y la cuantizacion y el empaquetado en GGUF corre a cargo de suatkocar dentro del proyecto Talkzz. El objetivo es permitir la transcripcion de hebreo en local, sin conexion a internet, sobre hardware de consumo como un Mac.

Se trata de una cuantizacion a 4 bits de los pesos originales, sin ningun entrenamiento adicional. El archivo resultante ocupa 486 MB frente a los casi 1620 millones de parametros del modelo turbo original, lo que lo hace viable en equipos con poca memoria. La relevancia actual reside en que facilita despliegues offline de dictado y transcripcion en hebreo mediante la libreria transcribe.cpp, un nicho donde las alternativas cuantizadas de Whisper son escasas.

La ficha refleja los datos publicados en el Hub y en la model card del autor; muchos detalles de entrenamiento y benchmarks no estan disponibles en esa informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3 turbo), variante de decodificacion turbo |
| Parametros totales | 808.904.208 (segun metadatos del Hub del modelo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana estandar de Whisper de 30 s de audio) |
| Tipos de cuantizacion | Q4_K (4 bits para las matrices grandes) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico ivrit-whisper-large-v3-turbo-Q4_K.gguf, 486 MB) |

## Arquitectura y entrenamiento

El modelo es una conversion mediante cuantizacion de ivrit-ai/whisper-large-v3-turbo al formato GGUF de transcribe.cpp. Segun la model card, los numeros de model.safetensors (commit f33172a8) se escribieron en GGUF y las matrices grandes se redondearon a 4 bits, sin ningun entrenamiento posterior. La herramienta de conversion esta publicada en el repositorio Talkzz-models del autor.

La arquitectura subyacente corresponde a Whisper large v3 turbo, una variante de OpenAI de su familia Whisper (encoder-decoder transformer) con decodificacion turbo, del que ivrit.ai ofrecio un ajuste posterior para hebreo. La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Reconocimiento automatico del habla en hebreo, con salida de transcripcion de texto.
- Ejecucion local y offline mediante transcribe.cpp.
- Entrada de audio WAV, 16 kHz, mono.
- Funciona en equipos de consumo sin acceso a internet ni GPU dedicada necesariamente.
- Orientado a dictado y transcripcion de grabaciones.
- No se publican capacidades de vision, audio-vision, tool calling, agentes ni razonamiento multi-paso; no disponibles en la informacion proporcionada.

## Casos de uso

- Dictado offline en aplicaciones de escritorio: Talkzz ya lo utiliza para dictar hebreo; la conversion a GGUF permite integrarlo en apps que no quieren depender de la nube y que corren en Mac.
- Transcripcion de reuniones confidenciales: al ejecutarse en local con un archivo de 486 MB, permite transcribir audio en hebreo sin enviar datos a servidores externos, adecuado para entornos con requisitos de privacidad.
- Subtitulado de grabaciones en hebreo: procesar ficheros WAV de 16 kHz monocanal mediante transcribe-cli para generar transcripciones en pipelines de postproduccion.
- Investigacion en NLP en hebreo: usar la cuantizacion como punto de partida de bajo coste para experimentos con Whisper large v3 turbo sin necesidad de GPU.
- Prototipado de asistentes de voz en hebreo: integrar el GGUF en scripts de linea de comandos (transcribe-cli -m modelo.gguf audio.wav) para validar flujos de ASR antes de invertir en infraestructura.
- Despliegue en dispositivos con recursos limitados: la cuantizacion Q4_K permite correr el modelo en portatiles sin acelerador grafico dedicado gracias al bajo peso del archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo base ivrit-ai/whisper-large-v3-turbo para datos de calidad, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo GGUF pesa 486 MB, por lo que la inferencia a 4 bits deberia caber en unos pocos GB de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica que el modelo esta pensado para ejecutarse en un Mac sin internet.
- Cabida en GPU de consumo: el bajo tamano del archivo sugiere que es viable en hardware de consumo, pero no se documentan GPUs concretas.
- Opciones de despliegue: transcribe.cpp version 0.6.0 mediante el comando transcribe-cli; no se mencionan vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se indica entrada de audio WAV a 16 kHz mono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suatkocar/ivrit-ai-whisper-large-v3-turbo-GGUF (Q4_K) | 808.904.208 (metadatos Hub) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face, transcribe.cpp |
| ivrit-ai/whisper-large-v3-turbo (modelo base) | no disponible en la informacion | no disponible | remitido a su pagina | Apache 2.0 | safetensors en Hugging Face |
| Whisper large v3 turbo de OpenAI | no disponible en la informacion | ventana estandar de 30 s | no disponible aqui | MIT (segun la model card del hijo) | Hugging Face / OpenAI |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Es una cuantizacion a 4 bits: puede perder precision frente al modelo base en float16/bf16, aunque la model card no cuantifica esa perdida.
- Solo cubre hebreo; no se declaran otros idiomas.
- No se han publicado benchmarks del modelo cuantizado, por lo que el rendimiento real es desconocido a partir de la informacion disponible.
- Riesgo de alucinacion tipico de los modelos ASR, no cuantificado en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la model card pide mantener los creditos a ivrit.ai, OpenAI y la conversion de Talkzz.
- Requiere transcribe.cpp 0.6.0 y audio WAV a 16 kHz mono; otras entradas no estan documentadas.
- Descargas y likes en el momento de la consulta: 0, lo que indica que el artefacto es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/suatkocar/ivrit-ai-whisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Repositorio de conversion (Talkzz-models): https://github.com/suatkocar/Talkzz-models/tree/main/make
- Incidencias del archivo: https://github.com/suatkocar/Talkzz-models/issues
- Libreria transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Talkzz: https://talkzz.app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
