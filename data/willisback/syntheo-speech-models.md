# WillisBack/syntheo-speech-models

## Resumen

`syntheo-speech-models` es un repositorio de pesos ONNX cuantizados a int8 que empaqueta dos modelos de NVIDIA para reconocimiento de voz en streaming y diarización de hablantes, orientados a transcripción local en el dispositivo dentro de la aplicación Syntheo Desktop. No es un modelo nuevo: el autor, WillisBack, ha exportado y cuantizado los pesos originales de `nvidia/nemotron-3.5-asr-streaming-0.6b` y `nvidia/Nemotron-3-Diarization` sin reentrenar ni modificar su comportamiento.

El paquete combina un encoder de 624,6 M de parámetros y un decoder conjunta de 24,4 M para el reconocimiento automático del habla (ASR), más un modelo de diarización de 99,9 M de parámetros, sumando 748,9 M en total, de los cuales el 86 % está en int8. El objetivo es ejecutar ambos modelos con ONNX Runtime sobre CPU, incluyendo procesadores sin instrucciones VNNI, mediante cuantización de rango reducido (`reduce_range`, valores en [-64, 64]).

Es relevante ahora porque demuestra un patrón práctico de despliegue de ASR y diarización en local con requisitos de memoria moderados (aproximadamente 1,0 GB para ASR y 1,4 GB para dos flujos con diarización) y factores de tiempo real inferiores a 1 en CPU de escritorio y portátil. El repositorio ocupa 2,1 GB y su idioma declarado es el francés (`fr`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; encoder + decoder conjunta (ASR en streaming) y modelo independiente de diarización, exportados a ONNX |
| Parametros totales | 748,9 M (encoder 624,6 M; decoder 24,4 M; diarización 99,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 con rango reducido ([-64, 64]); per channel en MatMul y Gemm para ASR; per tensor en MatMul y Gemm para diarización; resto de pesos en float32 |
| Idiomas soportados | Frances (`fr`) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | ONNX (int8 y float32 mixto) |
| Repositorio | 2,1 GB |
| Modelos base | `nvidia/nemotron-3.5-asr-streaming-0.6b` (rev. `ea30d66debe3740a08b573244286791d423d6b3e`), `nvidia/Nemotron-3-Diarization` (rev. `52a432672732425e4c19765b9fec9b5810e6f4ba`) |
| Origen de la exportacion ONNX | `altunenes/parakeet-rs` (rev. `26684938ff242cb4f7a65fad712476c6015a4477`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye los pesos de NVIDIA cuantizados a int8. La parte de ASR se compone de un encoder (`nemotron/encoder.onnx` con sus datos externos `encoder.onnx.data`) y una decoder conjunta (`nemotron/decoder_joint.onnx`), junto con `tokenizer.model` y `config.json` sin cambios. La parte de diarización es un único grafo `diar/nemotron3_diar_v3.onnx`. Solo se cuantizan los pesos de productos matriciales (MatMul y Gemm); convoluciones, embeddings y normalizaciones permanecen en float32, lo que explica que el 14 % de los parámetros siga en precisión completa.

La cuantización usa rango reducido para garantizar compatibilidad con CPU sin VNNI, como el Intel Core i7-10510U. El proceso es reproducible byte a byte mediante los scripts `quantize.py` y `verify.py` del repositorio de Syntheo, que descargan cada fuente en la revisión fijada en `apps/speech/models/models.json`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento como RLHF o DPO, ya que corresponden a los modelos originales de NVIDIA y no se detallan en esta model card.

## Capacidades

- Reconocimiento automático del habla en streaming, con encoder y decoder conjunta exportados a ONNX.
- Diarización de hablantes (identificación de quién habla en cada segmento) mediante un modelo dedicado.
- Ejecución local con ONNX Runtime sobre CPU, sin GPU.
- Funcionamiento en CPU sin VNNI gracias a la cuantización de rango reducido.
- Procesamiento de dos flujos simultáneos (micrófono y audio del sistema) con o sin diarización, según el perfil medido por Syntheo.
- Perfilado automático del equipo: Syntheo mide cada ordenador (unos 30 segundos por perfil) y mantiene la transcripción local solo si los resultados finales llegan en menos de 2 segundos tras la espera de fin de turno, en el percentil 95 y sin deriva.
- Idioma declarado: francés. No se documentan otras capacidades multilingües.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Transcripción en directo de reuniones y videollamadas: el paquete procesa dos flujos (micrófono y audio del sistema) y puede etiquetar hablantes con el modelo de diarización, con un factor de tiempo real de 0,19 en un Ryzen 9 9950X limitado a 4 núcleos.
- Subtitulado y actas locales en francés: al ejecutarse íntegramente en CPU con ONNX Runtime, permite transcribir sin enviar audio a la nube, algo útil en entornos con requisitos de privacidad.
- Aplicaciones de escritorio con requisitos modestos: con unos 1,0 GB de memoria para ASR y 1,4 GB para dos flujos con diarización, cabe en portátiles de 8 GB de RAM como el i7-10510U citado.
- Sistemas de captura de notas en portátil con batería: en modo rendimiento y batería el factor de tiempo real es 0,233 para ASR y 0,365 para diarización, suficiente para transcripción en tiempo real de un flujo.
- Análisis posterior de grabaciones: el factor de tiempo real de 0,086 en ASR sobre 4 núcleos permite transcribir audio almacenado mucho más rápido que en tiempo real.
- Integración en pipelines de audio con selección adaptativa de perfil: Syntheo decide entre dos flujos con diarización, dos flujos sin diarización o solo micrófono según el rendimiento medido, patrón reutilizable en otras aplicaciones.
- Detección de turnos de palabra en francés: la diarización permite separar intervenciones en grabaciones de reuniones o entrevistas antes de aplicar cualquier postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, WER, DER) en la información disponible. La model card sí incluye mediciones de factor de tiempo real (tiempo de proceso dividido por duración del audio; menor es más rápido) con ONNX Runtime en CPU:

| Equipo | ASR, 1 flujo | Diarización, 1 flujo | 2 flujos con diarización | Perfil que conserva Syntheo |
|---|---|---|---|---|
| AMD Ryzen 9 9950X, limitado a 4 núcleos | 0,086 | 0,049 | 0,19 | Micrófono y audio del sistema, con hablantes |
| Intel Core i7-10510U (2019), corriente, rendimiento | 0,227 | 0,353 | 1,139 | Micrófono y audio del sistema, sin hablantes |
| Intel Core i7-10510U (2019), batería, rendimiento | 0,233 | 0,365 | 1,166 | Micrófono y audio del sistema, sin hablantes |
| Intel Core i7-10510U (2019), batería, ahorro de energía | 0,686 | 1,046 | 2,552 | Solo micrófono, sin hablantes |

El valor de 0,19 para dos flujos con diarización en el Ryzen 9 9950X se midió sin el límite de 4 núcleos. En el i7-10510U (4 núcleos, 8 hilos, 7,6 GB de RAM, AVX2 sin VNNI), dos flujos con diarización superan el tiempo real (factor mayor que 1), por lo que Syntheo reduce a dos flujos sin diarización o solo micrófono en ahorro de energía.

## Requisitos de hardware

- VRAM: no aplica; los pesos están pensados para ejecutarse en CPU con ONNX Runtime.
- Memoria RAM: aproximadamente 1,0 GB para reconocimiento de voz y 1,4 GB para dos flujos con diarización.
- CPU: compatible con AVX2; la cuantización de rango reducido permite funcionar sin VNNI. En el Ryzen 9 9950X (4 núcleos) el rendimiento es holgado; en el i7-10510U de 2019 hay que limitar el perfil.
- GPU: no se documenta uso de GPU ni requisitos de VRAM para CUDA, ROCm o Metal.
- Despliegue: ONNX Runtime; el paquete se distribuye como parte de Syntheo Desktop. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: factor de tiempo real entre 0,049 y 1,046 según tarea y equipo (ver tabla de rendimiento). Syntheo exige resultados finales en menos de 2 segundos tras la espera de fin de turno en el percentil 95 para mantener la transcripción local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WillisBack/syntheo-speech-models` (int8 ONNX) | 748,9 M en total (ASR + diarización) | No disponible | RTC de 0,086 a 1,046 en CPU según equipo | OpenMDW-1.1 | Hugging Face, ONNX |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (base) | 0,6 B (aprox.) | No disponible | No disponible en esta ficha | No disponible | Hugging Face, pesos originales |
| `nvidia/Nemotron-3-Diarization` (base) | No disponible | No disponible | No disponible en esta ficha | No disponible | Hugging Face, pesos originales |

La comparativa se limita a los modelos base, ya que no se dispone de datos de otros modelos de ASR o diarización en la información proporcionada. La diferencia principal frente a los originales es el formato (ONNX int8 frente a los pesos sin cuantizar) y la orientación a ejecución en CPU, no la calidad del modelo.

## Limitaciones y advertencias

- El modelo solo declara soporte para francés; no hay evidencia de funcionamiento correcto en castellano ni en otros idiomas.
- La cuantización int8 con rango reducido puede degradar ligeramente la precisión frente a los pesos float32 originales; no se publican métricas de WER ni DER para cuantificar la pérdida.
- El rendimiento depende fuertemente de la CPU: en equipos sin VNNI y con dos flujos, la diarización no alcanza el tiempo real (factor 1,139 en el i7-10510U), lo que obliga a desactivar funciones.
- No hay información sobre sesgos, riesgo de alucinación, calidad en audio ruidoso o solapamiento de hablantes.
- La licencia es OpenMDW-1.1, con la etiqueta `license: other`; los pesos y la licencia son de NVIDIA, por lo que las condiciones de uso comercial deben verificarse en el enlace de licencia del repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de adopción ni mantenimiento continuado.
- No se documentan límites de longitud de contexto ni de duración de audio.
- La reproducción de la cuantización depende de los scripts del repositorio de Syntheo y de revisiones fijadas de los modelos base; un cambio en esas revisiones rompería la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WillisBack/syntheo-speech-models
- Licencia OpenMDW-1.1: https://huggingface.co/WillisBack/syntheo-speech-models/blob/main/LICENSE.OpenMDW-1.1
- Syntheo Desktop (GitHub): https://github.com/WillIsback/Syntheo
- Modelo base ASR: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo base de diarización: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Exportación ONNX de origen: https://huggingface.co/altunenes/parakeet-rs
