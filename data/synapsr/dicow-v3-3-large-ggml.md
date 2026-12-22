# Synapsr/dicow-v3.3-large-ggml

## Resumen

DiCoW v3.3 large es un modelo de reconocimiento automatico del habla (ASR) orientado a hablante objetivo, desarrollado por BUT Speech@FIT (Universidad Tecnica de Brno). Se basa en Whisper large-v3 y anade capas FDDT (transformaciones dependientes de la diarizacion a nivel de trama) que permiten transcribir a un unico hablante dentro de una grabacion con multiples voces, guiado por una mascara de diarizacion con cuatro estados (silencio, objetivo, no objetivo y solapamiento). La innovacion clave es que la diarizacion no se aplica como postproceso, sino que condiciona la decodificacion del propio modelo acustico.

Este repositorio concreto, publicado por Synapsr, no es el modelo original sino una conversion a formato GGML para whisper.cpp, con cuantizaciones Q8_0 y Q5_0, pensada para ejecutar el modelo en un Mac con Metal a traves del proyecto Sondine. La cabeza CTC del modelo original se elimina (82,8 M de parametros) porque la decodificacion de DiCoW no la utiliza, y las 66 tensores de las capas FDDT se mantienen en F32 para preservar la precision. Los pesos no se reentrenan ni se ajustan.

Su relevancia practica es directa: permite ASR de hablante objetivo en equipos de consumo sin GPU dedicada, algo que hasta ahora requeria infraestructura de servidor o modelos propietarios de diarizacion y transcripcion combinados. El modelo soporta ingles y frances, con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 con capas FDDT (Diarization-Conditioned Whisper) |
| Parametros totales | No disponible (derivado de whisper-large-v3; se eliminan 82,8 M de la cabeza CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 30 s (estandar de Whisper) |
| Tipos de cuantizacion | Q8_0 y Q5_0 (capas FDDT en F32) |
| Idiomas soportados | Ingles, frances, multilingue |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder con ventanas de audio de 30 segundos. DiCoW introduce capas FDDT que condicionan las representaciones acusticas con una mascara de diarizacion por trama (STNO: silencio, objetivo, no objetivo, solapamiento), de modo que el decodificador genera texto solo del hablante seleccionado. El modelo original fue entrenado por BUT Speech@FIT; este repositorio solo realiza la conversion de safetensors a GGML y la cuantizacion posterior con `whisper-quantize` sobre whisper.cpp v1.8.3 parcheado.

La conversion elimina la cabeza CTC (82,8 M de parametros) y conserva en F32 los 66 tensores de las capas FDDT, cuantizando el resto a Q8_0 o Q5_0. No hay reentrenamiento ni fine-tuning. Los archivos requieren el parche `whisper-cpp-dicow.patch` de Sondine, que anade soporte para las capas FDDT y para la mascara de diarizacion en cada ventana de 30 s; no cargan en whisper.cpp estandar.

## Capacidades

- Reconocimiento automatico del habla de hablante objetivo en grabaciones con multiples interlocutores.
- Transcripcion condicionada por diarizacion (mascara STNO por trama).
- Soporte de ingles y frances, con etiqueta multilingue.
- Decodificacion greedy con reintento a mayor temperatura cuando una ventana entra en bucle (444 tokens sin fin o ratio gzip superior a 2,4).
- Ejecucion en whisper.cpp con Metal en Apple Silicon.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente: es un modelo puramente de ASR.

## Casos de uso

- Transcripcion de reuniones multiparticipante: el modelo transcribe solo al hablante seleccionado usando la mascara de diarizacion, lo que evita mezclar voces en actas y notas. Adecuado por su condicionamiento FDDT a nivel de trama.
- Generacion de subtitulos por hablante en video: combinado con un diarizador como Nemotron-3-Diarization 99M, produce subtitulos atribuidos a cada persona en contenido en ingles o frances.
- Actas y minutas automaticas en entornos corporativos: al separar hablantes antes de la transcripcion, facilita la atribucion de intervenciones en reuniones de 3 a 4 personas, como en el conjunto SUMM-RE.
- Analisis de llamadas de atencion al cliente: permite aislar la voz del agente o del cliente para auditoria de calidad y cumplimiento, sin transcribir la otra parte.
- Investigacion en diarizacion y ASR: el modelo sirve como referencia para evaluar tcpWER y cpWER en conjuntos como SUMM-RE, con resultados reproducibles mediante `reproduce.sh`.
- Despliegue local en macOS: al estar en GGML y ejecutarse con whisper.cpp y Metal, permite transcripcion de hablante objetivo en un Apple M2 de 16 GB sin GPU dedicada.
- Prototipado de pipelines de transcripcion selectiva: util cuando solo interesa el texto de un participante concreto en grabaciones largas, reduciendo el volumen de salida.

## Benchmarks y rendimiento

Resultados medidos en los 8 meetings de test de SUMM-RE (frances, 2 h 38 min, 31.704 palabras de referencia, 3 a 4 hablantes), con Nemotron-3-Diarization 99M como diarizador, en un Apple M2 de 16 GB y decodificacion greedy:

| Pesos | tcpWER (collar 5 s) | cpWER | WER |
|---|---:|---:|---:|
| Q8_0 | 17,29 % | 17,10 % | 20,99 % |
| Q5_0 | 17,55 % | 17,35 % | 21,27 % |

En uno de los meetings (`047a_EDRH`), los pesos F16 en whisper.cpp igualan el tcpWER del modelo original en PyTorch (10,51 % en ambos casos). No se han publicado en la informacion disponible comparativas con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM/RAM estimada: Q8_0 ocupa 1.657.893.107 bytes (aproximadamente 1,66 GB); Q5_0 ocupa 1.082.495.027 bytes (aproximadamente 1,08 GB). El repo completo pesa 2,7 GB.
- GPU recomendadas: no se especifican; el caso medido es un Apple M2 de 16 GB con Metal.
- Cabe en GPU de consumo: si, por el tamano de los archivos (1,1 a 1,7 GB), aunque no hay datos publicados de ejecucion en RTX 4090 u otras.
- Opciones de despliegue: whisper.cpp v1.8.3 con el parche `whisper-cpp-dicow.patch` de Sondine; no funciona en whisper.cpp estandar. No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiCoW v3.3 large (GGML, este repo) | No disponible (base whisper-large-v3) | Ventanas de 30 s | ASR de hablante objetivo con FDDT | CC-BY-4.0 | GGML para whisper.cpp parcheado |
| BUT-FIT/DiCoW_v3_3_large | No disponible | Ventanas de 30 s | ASR de hablante objetivo con FDDT | CC-BY-4.0 | safetensors, PyTorch |
| openai/whisper-large-v3 | 1.550 M (aproximado, no confirmado en la informacion) | Ventanas de 30 s | ASR multilingue sin condicionamiento de hablante | MIT (segun el modelo base citado) | safetensors, GGML, multiples runtimes |

La diferencia principal frente a whisper-large-v3 es el condicionamiento por diarizacion; frente al modelo original de BUT-FIT, este repositorio solo cambia el formato y la cuantizacion, con una perdida de calidad medida de 0,26 puntos de tcpWER entre Q8_0 y Q5_0 en SUMM-RE.

## Limitaciones y advertencias

- Los archivos no cargan en whisper.cpp estandar: requieren el parche de Sondine y la mascara de diarizacion en cada ventana de 30 s.
- La calidad depende del diarizador externo; los resultados citados usan Nemotron-3-Diarization 99M.
- Solo se documentan ingles y frances; el resto de idiomas de Whisper no esta garantizado.
- La cuantizacion Q5_0 degrada ligeramente el rendimiento frente a Q8_0 (0,26 puntos de tcpWER en SUMM-RE).
- Riesgo de bucles de decodificacion en ventanas largas, mitigado con reintento a mayor temperatura segun la implementacion de Sondine.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a BUT-FIT y cita de sus articulos.
- El modelo es un derivado de openai/whisper-large-v3; conviene revisar las condiciones del modelo base.
- No hay datos publicados de latencia, throughput ni comportamiento en GPU NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Synapsr/dicow-v3.3-large-ggml
- Modelo base: https://huggingface.co/BUT-FIT/DiCoW_v3_3_large
- Revision del modelo base: https://huggingface.co/BUT-FIT/DiCoW_v3_3_large/tree/e4198692189ff6058eaa1e7b63401911e0d78974
- Proyecto Sondine: https://github.com/Synapsr/sondine
- Parche de whisper.cpp: https://github.com/Synapsr/sondine/blob/44c668757872cf4ec348429eb41a5f40142b76fc/native/dicow-worker/whisper-cpp-dicow.patch
- Script de reproduccion: https://github.com/Synapsr/sondine/blob/44c668757872cf4ec348429eb41a5f40142b76fc/native/dicow-worker/weights/reproduce.sh
- Script de conversion: https://github.com/Synapsr/sondine/blob/44c668757872cf4ec348429eb41a5f40142b76fc/native/dicow-worker/weights/convert-dicow-to-ggml.py
- Resultados de benchmark: https://github.com/Synapsr/sondine/blob/72110172e21db6bb883907a430712bc58d9a0302/bench/results/dicow-native-2026-12-20.md
- BUT Speech@FIT: https://github.com/BUTSpeechFIT
- Dataset SUMM-RE: https://huggingface.co/datasets/linagora/SUMM-RE
- whisper-large-v3: https://huggingface.co/openai/whisper-large-v3
- Paper SE-DiCoW: arXiv:2601.19194
- Paper DiCoW (Computer Speech & Language): doi 10.1016/j.csl.2025.101841
- Paper Target Speaker ASR with Whisper (ICASSP 2025): doi 10.1109/ICASSP49660.2025.10887683
