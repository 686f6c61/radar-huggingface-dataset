# NukeTorch/whisper-large-v3-turbo

## Resumen

NukeTorch/whisper-large-v3-turbo es un paquete de distribucion del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicado por NukeTorch para su uso con el runtime NukeTorch 1.0.5 en Mac con chip Apple Silicon (M4 Max y M5 Max). No modifica los pesos originales de OpenAI: empaqueta `model.safetensors` junto a tres ficheros auxiliares (`vocab.bin`, `mel128.bin` y `decoding.json`) para que el servidor pueda abrir la carpeta con un solo comando.

El modelo resuelve transcripcion de audio a texto en ingles dentro del runtime NukeTorch, expuesto mediante una API compatible con el endpoint `/v1/audio/transcriptions`. Su relevancia es limitada: no aporta mejoras de arquitectura ni de entrenamiento respecto al original, y su utilidad depende por completo de disponer de NukeTorch y de un Mac con M4 Max o M5 Max.

Los metadatos del Hub declaran 808.878.080 parametros y un repositorio de 1,6 GB. El modelo corre siempre acompanado de un modelo de texto en NukeTorch, y su salida se limita a ingles, sin marcas de tiempo, en formatos `json` o `text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, sin cambios) |
| Parametros totales | 808.878.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (solo se distribuyen pesos safetensors) |
| Idiomas soportados | Ingles (unico idioma admitido en este bundle) |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `vocab.bin`, `mel128.bin` y `decoding.json`) |

## Arquitectura y entrenamiento

El modelo es openai/whisper-large-v3-turbo, un transformer encoder-decoder para reconocimiento automatico del habla con 808.878.080 parametros. La variante "turbo" reduce el numero de capas del decodificador respecto a large-v3 para acelerar la decodificacion a cambio de una ligera perdida de precision, manteniendo la misma arquitectura de entrada con espectrogramas de mel de 128 bandas.

NukeTorch no ha entrenado ni ajustado el modelo: el repositorio declara explicitamente que los pesos no se han modificado y que proceden de la revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9` de openai/whisper-large-v3-turbo. Los tres ficheros anadidos son tablas auxiliares para el runtime: el vocabulario de Whisper en formato de tabla unica, el filtro mel de 128 bandas y el JSON de tokens de inicio, tokens de fin y tokens suprimidos, sin marcas de tiempo. No se documentan detalles de composicion del dataset, tokens de entrenamiento, RLHF ni DPO en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en ingles mediante el endpoint `/v1/audio/transcriptions` de NukeTorch.
- Entrada de audio en formatos WAV, MP3, M4A, FLAC, AIFF y CAF.
- Salida en formatos `json` o `text`, sin marcas de tiempo.
- Ejecucion concurrente con un modelo de texto dentro del mismo servidor; las peticiones de transcripcion esperan mientras un chat esta generando (prioridad al texto).
- Benchmark integrado en NukeTorch (`./nuketorch-serve bench`) sobre LibriSpeech.
- Sin soporte documentado de traduccion, deteccion de idioma, diarizacion, marcas de tiempo ni salidas adicionales.

## Casos de uso

- Transcripcion local de notas de voz y reuniones en Mac: el modelo se integra en NukeTorch como `--hear-model` y procesa ficheros M4A o WAV mediante una peticion multipart al endpoint `/v1/audio/transcriptions`, con un consumo anadido de 1,8 GB de memoria.
- Dictado por voz en aplicaciones de escritorio para macOS: el servidor local expone la transcripcion en formato `text`, lo que permite alimentar un campo de entrada sin salida a servicios externos.
- Generacion de subtitulos en ingles sin marcas de tiempo: el modelo devuelve texto plano o JSON util para indexacion, busqueda y resumenes posteriores con un modelo de texto.
- Procesado por lotes de archivos de audio para archivo y busqueda documental: el rendimiento medido de 89,2 veces el tiempo real en un M5 Max permite transcribir horas de audio en minutos.
- Prototipado de pipelines de voz con prioridad al chat: en un asistente que combina texto y voz, NukeTorch da prioridad a las peticiones de texto, lo que encaja en escenarios donde la transcripcion es asincrona.
- Evaluacion interna sobre LibriSpeech: el benchmark incluido y el informe publicado en PDF facilitan reproducir las cifras de WER en un M4 Max o M5 Max antes de apostar por el runtime.

## Benchmarks y rendimiento

Datos medidos por NukeTorch 1.0.5 en un M5 Max de 48 GB, sobre las dos pruebas estandar de LibriSpeech (5.559 enunciados, una peticion a la vez, WER con el normalizador de texto ingles de Whisper):

| Conjunto | Enunciados | WER | Velocidad |
|---|---:|---:|---:|
| test-clean | 2.620 | 2,01 % | 93,8x tiempo real |
| test-other | 2.939 | 3,92 % | 84,9x tiempo real |
| Ambos | 5.559 | 2,97 % | 89,2x tiempo real |

Memoria anadida medida: 1,8 GB. No se ha publicado comparativa con otros modelos en la informacion disponible; no se dispone de cifras de velocidad junto al modelo de texto de 35 B, que el autor indica expresamente que no se midio.

## Requisitos de hardware

- Hardware obligatorio segun la model card: Mac con Apple Silicon M5 Max o M4 Max y macOS 27.2 o posterior.
- Memoria adicional estimada en ejecucion: 1,8 GB sobre la ya ocupada por el modelo de texto que corre en paralelo.
- No hay versiones para GPU NVIDIA, CPU x86 ni despliegue en Linux documentadas.
- Opciones de despliegue: exclusivamente NukeTorch 1.0.5 con `./nuketorch-serve http` y la descarga mediante `hf download`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 89,2x tiempo real de media (93,8x en test-clean, 84,9x en test-other) en un M5 Max de 48 GB; la latencia no se reporta.
- El modelo no se sirve solo: requiere un modelo de texto cargado en el mismo servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Runtime / hardware | Notas |
|---|---|---|---|---|---|
| NukeTorch/whisper-large-v3-turbo | 808.878.080 | Ingles | MIT | NukeTorch 1.0.5, M4 Max / M5 Max | Bundle con pesos sin cambios; WER 2,97 % en LibriSpeech |
| openai/whisper-large-v3-turbo | Mismo conjunto de pesos | Multilingue | MIT | Transformers, faster-whisper, Whisper oficial | Modelo original; soporta mas idiomas y salidas |
| openai/whisper-large-v3 | No disponible en la informacion | Multilingue | MIT | Transformers, etc. | Decodificador mas grande y mas lento que la variante turbo |
| Otros ASR comparables | No disponible en la informacion | No disponible | No disponible | No disponible | No hay datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: no se documenta soporte de otros idiomas, a diferencia del modelo original de OpenAI.
- Sin marcas de tiempo en la salida y solo formatos `json` o `text`.
- Dependencia total del runtime NukeTorch 1.0.5 y de macOS 27.2 o posterior en un chip M4 Max o M5 Max; no hay alternativa de despliegue.
- La licencia MIT cubre los pesos de Whisper, pero el uso de NukeTorch tiene sus propios terminos: gratuito para uso personal, escuelas y universidades y organizaciones con menos de 10 millones de dolares de ingresos y menos de 250 personas, en hasta 250 maquinas aisladas; el resto debe evaluar 30 dias y solicitar licencia comercial.
- NukeTorch Enterprise, con paralelismo de pipeline entre maquinas, es solo por invitacion y requiere licencia de evaluacion.
- La transcripcion tiene menor prioridad que las peticiones de texto: en cargas concurrentes la latencia puede aumentar.
- Riesgo de alucinacion y errores tipicos de ASR en audio con ruido, acentos o vocabulario tecnico; el WER medido de 3,92 % en test-other es representativo de audio dificil.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia externa sobre su uso en produccion.
- No se documentan cuantizaciones alternativas, por lo que no es posible reducir la huella de memoria de los pesos safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Informe de benchmarks: https://nuketorch.ai/reports/whisper_large_v3_turbo_M5.pdf
- Repositorio de NukeTorch: https://github.com/NukeTorch/nuketorch
- Licencia de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/blob/1.0.5/LICENSE.md
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
