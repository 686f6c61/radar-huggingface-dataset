# OpenVoiceOS-Model-Exports/yuriyvnv-parakeet-tdt-0.6b-pt-onnx

## Resumen

`yuriyvnv-parakeet-tdt-0.6b-pt-onnx` es un modelo de reconocimiento automático del habla (ASR) para portugués, exportado a ONNX por OpenVoiceOS-Model-Exports a partir de `yuriyvnv/parakeet-tdt-0.6b-portuguese`. Deriva de la familia Parakeet TDT de NVIDIA (arquitectura NeMo Conformer con decodificación TDT, token-and-duration transducer) en su variante de 0,6 mil millones de parámetros, adaptada al portugués.

El modelo está pensado para integrarse en el asistente de voz OpenVoiceOS mediante el plugin `ovos-stt-plugin-onnx-asr` y la librería `onnx-asr`, lo que permite transcripción local en CPU sin depender de GPU ni de servicios en la nube. Se distribuye en dos variantes de pesos: fp32 (2,5 GB) e int8 (0,9 GB), esta última con mejor precisión medida y menor tiempo de inferencia, lo que la convierte en la opción práctica para despliegues en dispositivos de recursos limitados.

Su relevancia actual radica en que ofrece un ASR portugués de calidad competitiva (WER del 6,5 % en FLEURS `pt_br` con int8) ejecutable íntegramente en CPU y con licencia CC-BY-4.0, un caso poco común en modelos de voz de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificacion TDT (token-and-duration transducer) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | fp32 e int8 (encoder con pesos per-channel en capas MatMul; resto en fp32) |
| Idiomas soportados | portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx` y ficheros `_data`; variantes `.int8.onnx`) |
| Tamano del repositorio | 3,4 GB |
| Libreria | onnx-asr |
| Pipeline | automatic-speech-recognition |
| Modelo base | yuriyvnv/parakeet-tdt-0.6b-portuguese |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo Conformer con decodificación TDT (token-and-duration transducer), un esquema de salida que predice conjuntamente el token y su duración, lo que permite emitir varios tokens por paso y reduce la latencia frente a un CTC o un transducer clásico. Esta exportación concreta no ha sido reentrenada: es una conversión a ONNX del modelo `yuriyvnv/parakeet-tdt-0.6b-portuguese`, que a su vez parte de la familia Parakeet TDT de NVIDIA adaptada al portugués.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La innovación técnica destacable de esta exportación es la cuantización int8 selectiva: el encoder usa pesos per-channel en las capas MatMul mientras el resto de capas permanece en fp32, lo que según la model card mejora tanto la precisión (WER 6,5 % frente a 7,0 % en fp32) como el tiempo de inferencia (55 s frente a 179 s para 33,5 minutos de audio en 4 núcleos de CPU).

## Capacidades

- Reconocimiento automático del habla en portugués (variante `pt_br` evaluada).
- Transcripción de audio en formato WAV mediante la API `recognize()` de `onnx-asr`.
- Inferencia en CPU sin GPU, con variantes fp32 e int8 seleccionables mediante el parámetro `quantization`.
- Integración directa con el plugin de STT de OpenVoiceOS (`ovos-stt-plugin-onnx-asr`).
- Procesamiento por lotes de audio largo: la model card reporta tiempos para 33,5 minutos de audio.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo exclusivamente ASR.
- Soporte multilingüe: no; solo portugués.

## Casos de uso

- Asistente de voz local en OpenVoiceOS: el modelo se carga con `onnx_asr.load_model()` y el plugin `ovos-stt-plugin-onnx-asr` para transcribir las órdenes del usuario en portugués sin salida a la nube, aprovechando la variante int8 de 0,9 GB para ejecutarse en Raspberry Pi o mini-PC.
- Transcripción de reuniones y notas de voz en portugués: con 55 s de cómputo en 4 núcleos para 33,5 minutos de audio (int8), es viable transcribir grabaciones largas en segundo plano en un servidor modesto.
- Subtitulado y archivado de contenido audiovisual en portugués brasileño: el modelo procesa audio por lotes y puede integrarse en un pipeline de post-procesado que añada mayúsculas y puntuación (la evaluación se hizo sin ellas).
- Atención al cliente con voz en portugués: transcripción de llamadas para análisis de calidad o generación de transcripciones indexables, ejecutándose en CPU junto a otros servicios del mismo servidor.
- Aplicaciones de accesibilidad: dictado por voz en portugués en aplicaciones de escritorio o web autoalojadas, con la variante fp32 si se prioriza fidelidad sobre velocidad.
- Investigación en ASR para portugués: el modelo sirve como línea base reproducible en ONNX con métricas publicadas (WER 6,5-7,0 % en FLEURS `pt_br`) para comparar con otros sistemas.
- Despliegue en dispositivos embebidos: la variante int8 de 0,9 GB cabe en dispositivos con poca memoria y permite reconocimiento offline en kioscos o electrodomésticos conectados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre los primeros 150 clips de test de FLEURS `pt_br`, sin mayúsculas ni puntuación, en 4 núcleos de CPU:

| Pesos | Tamano | WER | CER | Tiempo para 33,5 min de audio |
|---|---:|---:|---:|---:|
| fp32 | 2,5 GB | 7,0 % | 4,1 % | 179 s |
| int8 | 0,9 GB | 6,5 % | 3,8 % | 55 s |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR) ni métricas de latencia por clip individual.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU (los benchmarks se midieron en 4 núcleos de CPU).
- Memoria RAM: aproximadamente 2,5 GB para la variante fp32 y 0,9 GB para la variante int8 en disco; el consumo en memoria durante la inferencia no está especificado.
- GPU recomendadas: no aplica; no se documenta soporte ni aceleración por GPU en la información disponible.
- Cabe en hardware consumer y embebido: la variante int8 (0,9 GB) es apta para Raspberry Pi y mini-PC; la fp32 requiere más memoria.
- Opciones de despliegue: librería `onnx-asr` (Python) y plugin `ovos-stt-plugin-onnx-asr` para OpenVoiceOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: 55 s (int8) y 179 s (fp32) para 33,5 minutos de audio en 4 núcleos de CPU, es decir, aproximadamente 36x y 11x tiempo real respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuriyvnv-parakeet-tdt-0.6b-pt-onnx (este) | 0,6 B | no disponible | WER 6,5 % (int8) / 7,0 % (fp32) en FLEURS pt_br | CC-BY-4.0 | Hugging Face, ONNX |
| yuriyvnv/parakeet-tdt-0.6b-portuguese (modelo base) | 0,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en portugues (p. ej. Whisper) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos que permitan una comparativa cuantitativa rigurosa; la única comparación directa posible es con el modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- Solo soporta portugués; no es multilingüe.
- La evaluación se realizó sin mayúsculas ni puntuación; el modelo no genera puntuación ni capitalización de forma fiable.
- Las métricas provienen de los primeros 150 clips de FLEURS `pt_br`, una muestra limitada; el rendimiento en dominios acústicos distintos (ruido, acentos, audio telefónico) no está documentado.
- Riesgo de errores de transcripción en nombres propios, siglas y términos técnicos, habitual en modelos ASR de este tamaño; no se documentan sesgos específicos.
- La cuantización int8 solo afecta al encoder en capas MatMul; el resto permanece en fp32, por lo que el ahorro de memoria es parcial respecto a una cuantización completa.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar la autoría y conservar el aviso de licencia.
- Al ser una exportación de terceros (OpenVoiceOS-Model-Exports), la responsabilidad sobre la calidad del modelo original recae en `yuriyvnv/parakeet-tdt-0.6b-portuguese`, cuyos datos de entrenamiento no están disponibles en esta ficha.
- No se documenta soporte de streaming ni de reconocimiento en tiempo real con retorno parcial; la API mostrada es de transcripción de fichero completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/yuriyvnv-parakeet-tdt-0.6b-pt-onnx
- Modelo base: https://huggingface.co/yuriyvnv/parakeet-tdt-0.6b-portuguese
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS STT: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
